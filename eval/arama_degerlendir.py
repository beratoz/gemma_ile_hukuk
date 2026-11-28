"""Arama olcumu: eval/vakalar.json'daki beklenen maddeler bulunuyor mu?

Kullanim (proje kokunden):
    python eval/arama_degerlendir.py          # LLM'siz: soru + halk dili sozlugu kavramlari
    python eval/arama_degerlendir.py --llm    # Asama 1'i LM Studio ile calistirir

vakalar.json'da:
  "beklenen": zorunlu madde gruplari. Her gruptan en az bir madde bulunmali.
              [["TCK 141", "TCK 142"]] -> 141 VEYA 142 yeterli
              [["TCK 125"], ["TCK 86"]] -> 125 VE 86 ikisi de bulunmali
  "ek":       olmasi iyi olan maddeler; ayri raporlanir.

Hukuki dogrulugu degil, modele dogru kaynagin gidip gitmedigini olcer.
"""

import argparse
import asyncio
import json
import os
import sys
from pathlib import Path

PROJE_KOKU = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJE_KOKU / "backend"))
os.chdir(PROJE_KOKU)
os.environ.setdefault("HF_HUB_OFFLINE", "1")
os.environ.setdefault("ANONYMIZED_TELEMETRY", "False")

import chromadb  # noqa: E402
from openai import AsyncOpenAI  # noqa: E402
from sentence_transformers import SentenceTransformer  # noqa: E402

import config  # noqa: E402
from penalties import ceza_indeksi_olustur, ceza_tablosu  # noqa: E402
from pipeline import DilModeli, halk_dili_kavramlari, halk_dili_sozlugu_yukle, kavramlari_cikar  # noqa: E402
from retrieval import BM25Indeksi, maddeleri_bul  # noqa: E402


def gruplari_kontrol_et(gruplar: list[list[str]], bulunanlar: list[str]) -> list[bool]:
    """Her grup icin: gruptaki maddelerden en az biri bulundu mu?"""
    sonuclar = []
    for grup in gruplar:
        bulundu = any(madde in bulunanlar for madde in grup)
        sonuclar.append(bulundu)
    return sonuclar


def yuzde(bulunan: int, toplam: int) -> str:
    return f"{bulunan}/{toplam} = {bulunan / max(1, toplam):.0%}"


async def olc(llm_kullan: bool):
    vakalar = json.loads((PROJE_KOKU / "eval" / "vakalar.json").read_text(encoding="utf-8"))

    embedding_modeli = SentenceTransformer(config.EMBEDDING_MODELI, device="cpu", local_files_only=True)
    koleksiyon = chromadb.PersistentClient(path=config.CHROMA_YOLU).get_collection(config.KOLEKSIYON_ADI)
    kayitlar = koleksiyon.get(where={"mulga": False}, include=["documents", "metadatas"])
    bm25_indeksi = BM25Indeksi(kayitlar)
    ceza_indeksi = ceza_indeksi_olustur(kayitlar)
    halk_dili_sozlugu = halk_dili_sozlugu_yukle(config.ONTOLOJI_YOLU)

    istemci = None
    dil_modeli = None
    if llm_kullan:
        istemci = AsyncOpenAI(base_url=config.LM_STUDIO_ADRESI, api_key=config.LM_STUDIO_ANAHTARI, timeout=120)
        dil_modeli = DilModeli(istemci, config.MODEL_ADI)

    zorunlu_sonuclar = []
    ek_sonuclar = []
    for vaka in vakalar:
        soru = vaka["soru"]
        if dil_modeli:
            kavramlar, _ = await kavramlari_cikar(soru, dil_modeli, halk_dili_sozlugu, ek_soru_izni=False)
        else:
            kavramlar = halk_dili_kavramlari(soru, halk_dili_sozlugu)

        bulunanlar, _, _ = maddeleri_bul(
            soru, embedding_modeli, koleksiyon, config.KAYNAK_SAYISI, kavramlar, bm25_indeksi,
        )

        zorunlu = gruplari_kontrol_et(vaka["beklenen"], bulunanlar)
        ek = gruplari_kontrol_et(vaka.get("ek", []), bulunanlar)
        zorunlu_sonuclar.extend(zorunlu)
        ek_sonuclar.extend(ek)

        eksik_gruplar = []
        for grup, bulundu in zip(vaka["beklenen"], zorunlu):
            if not bulundu:
                eksik_gruplar.append(" / ".join(grup))

        isaret = "✓" if all(zorunlu) else "✗"
        tablo = "var" if ceza_tablosu(bulunanlar, ceza_indeksi) else "yok"
        eksik = ", ".join(eksik_gruplar) or "-"
        print(f"{isaret} {vaka['id']:<26} tablo={tablo:<3} eksik={eksik}")
        print(f"    kavramlar={kavramlar}")
        print(f"    bulunan={bulunanlar}")

    if istemci:
        await istemci.close()

    print("\n" + "=" * 70)
    print(f"Zorunlu kapsama: {yuzde(sum(zorunlu_sonuclar), len(zorunlu_sonuclar))}")
    if ek_sonuclar:
        print(f"Ek (olması iyi) kapsama: {yuzde(sum(ek_sonuclar), len(ek_sonuclar))}")


if __name__ == "__main__":
    ayristirici = argparse.ArgumentParser()
    ayristirici.add_argument("--llm", action="store_true", help="Kavram çıkarmayı LM Studio ile yap")
    asyncio.run(olc(ayristirici.parse_args().llm))
