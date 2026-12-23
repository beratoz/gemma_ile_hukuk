"""TCK Hukuk Asistani - FastAPI uygulamasi.

Bu dosya yalnizca API katmanidir:
  - Sunucu acilirken modelleri ve indeksleri bir kez yukler
  - POST /api/v1/analyze/stream : analizi SSE ile akitir (pipeline.py)
  - /api/v1/...                 : hukukcu paneli uclari (panel_api.py)
  - GET  /health                : ChromaDB ve LM Studio durumunu dondurur
"""

import asyncio
from contextlib import asynccontextmanager

import chromadb
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from fastapi.responses import StreamingResponse
from openai import AsyncOpenAI
from pydantic import BaseModel, Field
from sentence_transformers import SentenceTransformer

import config
from mevzuat import MevzuatDeposu
from panel_api import yonlendirici as panel_uclari
from penalties import ceza_indeksi_olustur
from pipeline import DilModeli, halk_dili_sozlugu_yukle, sse_akisi
from retrieval import BM25Indeksi
from usul import UsulBilgisi
from veritabani import PanelVeritabani

LLM_ZAMAN_ASIMI_SANIYESI = 600


class AnalizIstegi(BaseModel):
    soru: str = Field(
        ...,
        min_length=3,
        max_length=2000,
        description="Kullanıcının halk ağzıyla yazdığı hukuki olay/soru.",
        examples=["Hırsızlık yapan birinin cezası nedir?"],
    )
    ek_bilgi: str = Field(default="", max_length=1200)
    ek_soru: str = Field(default="", max_length=240)
    ek_soru_yanitlandi: bool = False

    def analiz_metni(self) -> str:
        """Ek soru yanitlandiysa olay, ek soru ve ek bilgiyi tek metinde birlestirir."""
        if not self.ek_soru_yanitlandi:
            return self.soru

        bilgi = self.ek_bilgi.strip()
        if not bilgi:
            bilgi = "Ek bilgi verilmedi; eksik hususları varsaymadan koşullu değerlendir."

        return f"OLAY: {self.soru}\nNETLEŞTİRME SORUSU: {self.ek_soru}\nEK BİLGİ: {bilgi}"


class SaglikYaniti(BaseModel):
    status: str
    collection_doc_count: int | None
    lm_studio_reachable: bool


@asynccontextmanager
async def yasam_dongusu(app: FastAPI):
    durum = app.state

    print("Embedding modeli CPU üzerinde yükleniyor...")
    durum.embedding_modeli = SentenceTransformer(
        config.EMBEDDING_MODELI,
        device="cpu",
        local_files_only=True,
    )

    chroma = chromadb.PersistentClient(path=config.CHROMA_YOLU)
    durum.koleksiyon = chroma.get_collection(name=config.KOLEKSIYON_ADI)
    kayitlar = durum.koleksiyon.get(where={"mulga": False}, include=["documents", "metadatas"])

    durum.bm25_indeksi = BM25Indeksi(kayitlar)
    print(f"Hibrit arama hazır: {len(durum.bm25_indeksi.parcalar)} aktif parça.")

    durum.ceza_indeksi = ceza_indeksi_olustur(kayitlar)
    print(f"Ceza tablosu hazır: {len(durum.ceza_indeksi)} madde.")

    durum.halk_dili_sozlugu = halk_dili_sozlugu_yukle(config.ONTOLOJI_YOLU)
    if not durum.halk_dili_sozlugu:
        print("UYARI: Hukuk ontolojisi yüklenmedi.")

    durum.mevzuat = MevzuatDeposu.dosyalardan(config.VERI_DOSYALARI, config.MEVZUAT_DURUMU_YOLU)
    durum.usul = UsulBilgisi(durum.mevzuat, durum.ceza_indeksi)
    durum.veritabani = PanelVeritabani(config.PANEL_VERITABANI_YOLU)
    print(f"Mevzuat deposu hazır: {len(durum.mevzuat.maddeler)} kayıt.")

    durum.kaynak_sayisi = config.KAYNAK_SAYISI
    durum.analiz_kilidi = asyncio.Semaphore(1)

    istemci = AsyncOpenAI(
        base_url=config.LM_STUDIO_ADRESI,
        api_key=config.LM_STUDIO_ANAHTARI,
        timeout=LLM_ZAMAN_ASIMI_SANIYESI,
        max_retries=0,
    )
    durum.dil_modeli = DilModeli(istemci, config.MODEL_ADI)

    try:
        yield
    finally:
        await istemci.close()


app = FastAPI(
    title="TCK Hukuk Asistanı API",
    description="Yerel hibrit arama ve akan yanıt ile hukuki analiz.",
    version="2.0.0",
    lifespan=yasam_dongusu,
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173", "http://localhost:3000"],
    allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE"],
    allow_headers=["Content-Type"],
)
# Dosya bilgileri gizlidir: yabanci bir alan adi bu adrese yonlendirilse bile (DNS rebinding) yanit verilmez.
app.add_middleware(TrustedHostMiddleware, allowed_hosts=config.IZINLI_ADRESLER)
app.include_router(panel_uclari)


@app.post("/api/v1/analyze/stream")
async def analiz_akisi(istek: AnalizIstegi, http_istegi: Request):
    return StreamingResponse(
        sse_akisi(istek, http_istegi.app.state),
        media_type="text/event-stream",
        headers={"Cache-Control": "no-cache, no-transform", "X-Accel-Buffering": "no"},
    )


@app.get("/health", response_model=SaglikYaniti)
@app.get("/api/v1/health", response_model=SaglikYaniti, include_in_schema=False)
async def saglik(http_istegi: Request) -> SaglikYaniti:
    durum = http_istegi.app.state

    try:
        belge_sayisi = await asyncio.to_thread(durum.koleksiyon.count)
    except Exception:
        belge_sayisi = None

    try:
        await durum.dil_modeli.istemci.models.list()
        lm_studio_acik = True
    except Exception:
        lm_studio_acik = False

    if belge_sayisi is not None and lm_studio_acik:
        genel_durum = "ok"
    else:
        genel_durum = "degraded"

    return SaglikYaniti(
        status=genel_durum,
        collection_doc_count=belge_sayisi,
        lm_studio_reachable=lm_studio_acik,
    )
