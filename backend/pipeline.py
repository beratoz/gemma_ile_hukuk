"""Analiz akisi.

Asama 1   : Kavram cikarma (LLM + halk dili sozlugu)
Asama 2   : Hibrit arama (retrieval.py)
Asama 2.5 : Eksik suc kontrolu (LLM)
Asama 3   : Mutalaa (LLM, token token akis)

Bu dosya yalnizca standart kutuphaneyi kullanir; LLM istemcisi ve modeller
disaridan (main.py) verilir.
"""

from __future__ import annotations

import asyncio
import json
import os
import re
from typing import TYPE_CHECKING

from atiflar import atiflari_denetle
from penalties import aralik_uyarisi, ceza_tablosu, kaynaksiz_araliklar
from prompts import EKSIK_SUC_PROMPTU, MUTALAA_PROMPTU, TERCUMAN_PROMPTU
from retrieval import acik_madde_referanslari, maddeleri_bul, turkce_kucuk_harf

if TYPE_CHECKING:
    from openai import AsyncOpenAI


KAVRAM_SICAKLIGI = 0.3
KAVRAM_MAKS_TOKEN = 512
EKSIK_SUC_SICAKLIGI = 0.3
EKSIK_SUC_MAKS_TOKEN = 300
MUTALAA_MAKS_TOKEN = 4000

# Mutalaa ornekleme ayarlari. Google'in Gemma 4 onerisi: sicaklik 1.0, top_p 0.95, top_k 64.
# top_p / top_k bos birakilirsa istege eklenmez (sunucunun varsayilani kullanilir).
MUTALAA_SICAKLIGI = float(os.getenv("ANSWER_TEMPERATURE", "0.1"))
MUTALAA_TOP_P = os.getenv("ANSWER_TOP_P", "")
MUTALAA_TOP_K = os.getenv("ANSWER_TOP_K", "")

# Dusunme (reasoning_effort): "none" kapatir, "low"/"high" acar, bos = modelin varsayilani.
# LM Studio'da Gemma 4 varsayilan olarak dusunur; dusunce metni ayri alanda gelir, ekrana basilmaz.
# Dusunce token'lari maks_token'dan duser (12B mutalaada ~1300-1900 token dusunuyor),
# bu yuzden dusunme acikken yanit sinirina ek pay verilir: mutalaa 4000 + 3000 = 7000.
KAVRAM_DUSUNMESI = os.getenv("CONCEPT_REASONING_EFFORT", "none")
MUTALAA_DUSUNMESI = os.getenv("ANSWER_REASONING_EFFORT", "")
DUSUNME_EK_TOKENI = 3000

TOPLAM_MAKS_KAVRAM = 8
LLM_MAKS_KAVRAM = 5        # suclar
LLM_MAKS_KURUM = 3         # genel hukum / usul kurumlari (mesru savunma, HAGB ...)
EKSIK_SUC_MAKS_KAVRAM = 3
MAKS_KAVRAM_UZUNLUGU = 100
MAKS_EK_SORU_UZUNLUGU = 240
KISA_MADDE_SORUSU_UZUNLUGU = 160
CANLI_TUTMA_SANIYESI = 10

MADDE_SORUSU_DESENI = re.compile(r"\b(neyi düzenler|nedir|ne diyor|açıkla|metni|metnini)\b")

EK_SORU_HAKKI_BITTI = (
    "\nBu olay için ek soru hakkı kullanıldı. Yeni soru SORMA; ek_soru null olsun. "
    "Mevcut bilgilerle kavramları çıkar."
)
BELIRSIZ_OLAY_YANITI = (
    "Anlatımda somut eylem belirtilmediği için bir suç tipi veya ceza aralığı "
    "belirlenemez. Eksik bilgileri varsaymadan değerlendirme yapabilmek için "
    "kişinin ne yaptığı veya ne söylediği bilgisi gerekir."
)
KESILEN_YANIT_MESAJI = (
    "Yanıt modelin çıktı sınırına ulaştığı için tamamlanamadı. "
    "Görünen metin kısmi yanıttır."
)
HATA_MESAJI = (
    "{asama} tamamlanamadı. LM Studio bağlantısını, modelin yüklü olduğunu "
    "ve bağlam sınırını kontrol edin."
)


class CiktiSiniriAsildi(Exception):
    """Model yaniti maks_token sinirinda kesildi."""


def dusunme_payi(dusunme_seviyesi: str) -> int:
    """Dusunme aciksa dusunce token'lari yanit sinirini yemesin diye ek pay verir."""
    if dusunme_seviyesi == "none":
        return 0
    return DUSUNME_EK_TOKENI


def ornekleme_ayarlari(top_p: str, top_k: str) -> dict:
    """.env'deki top_p / top_k degerlerini istek govdesine eklenecek sozluge cevirir."""
    ayarlar = {}
    if top_p:
        ayarlar["top_p"] = float(top_p)
    if top_k:
        ayarlar["top_k"] = int(top_k)
    return ayarlar


class DilModeli:
    """LM Studio'ya (OpenAI uyumlu API) istek atan kucuk sarmalayici."""

    def __init__(self, istemci: AsyncOpenAI, model_adi: str):
        self.istemci = istemci
        self.model_adi = model_adi

    async def yanit_al(
        self,
        sistem_promptu: str,
        mesaj: str,
        sicaklik: float,
        maks_token: int,
        dusunme_seviyesi: str | None = None,
    ) -> str:
        """Tek seferde tam yanit alir."""
        ek_ayarlar = {}
        if dusunme_seviyesi:
            ek_ayarlar["reasoning_effort"] = dusunme_seviyesi

        cevap = await self.istemci.chat.completions.create(
            model=self.model_adi,
            messages=[
                {"role": "system", "content": sistem_promptu},
                {"role": "user", "content": mesaj},
            ],
            temperature=sicaklik,
            max_tokens=maks_token,
            extra_body=ek_ayarlar,
        )

        if cevap.choices and cevap.choices[0].message.content:
            return cevap.choices[0].message.content.strip()
        return ""

    async def yanit_akisi(
        self,
        sistem_promptu: str,
        mesaj: str,
        sicaklik: float,
        maks_token: int,
        dusunme_seviyesi: str | None = None,
        ornekleme: dict | None = None,
    ):
        """Yaniti parca parca (token token) dondurur. ornekleme: {"top_p": .., "top_k": ..}"""
        ek_ayarlar = dict(ornekleme or {})
        if dusunme_seviyesi:
            ek_ayarlar["reasoning_effort"] = dusunme_seviyesi

        akis = await self.istemci.chat.completions.create(
            model=self.model_adi,
            messages=[
                {"role": "system", "content": sistem_promptu},
                {"role": "user", "content": mesaj},
            ],
            temperature=sicaklik,
            max_tokens=maks_token,
            stream=True,
            extra_body=ek_ayarlar,
        )

        sinira_ulasti = False
        async with akis:
            async for parca in akis:
                if not parca.choices:
                    continue
                secim = parca.choices[0]
                if secim.finish_reason == "length":
                    sinira_ulasti = True
                if secim.delta.content:
                    yield secim.delta.content

        if sinira_ulasti:
            raise CiktiSiniriAsildi()


def halk_dili_sozlugu_olustur(ontoloji: dict) -> dict[str, str]:
    """Ontolojiden {"küfür": "hakaret", "cinayet": "kasten adam öldürme", ...} sozlugu kurar."""
    sozluk: dict[str, str] = {}
    for anahtar, kavram in ontoloji.items():
        if not isinstance(kavram, dict):
            continue

        resmi_terim = (kavram.get("resmi_terim") or anahtar or "").strip()
        if not resmi_terim:
            continue

        for ifade in kavram.get("halk_dili_karsiliklari") or []:
            if isinstance(ifade, str) and ifade.strip():
                sozluk[turkce_kucuk_harf(ifade.strip())] = resmi_terim
    return sozluk


def halk_dili_sozlugu_yukle(dosya_yolu: str | None) -> dict[str, str]:
    """Ontoloji dosyasini okur; dosya yoksa bos sozluk dondurur."""
    if not dosya_yolu or not os.path.isfile(dosya_yolu):
        return {}
    with open(dosya_yolu, "r", encoding="utf-8") as dosya:
        return halk_dili_sozlugu_olustur(json.load(dosya))


def halk_dili_kavramlari(soru: str, sozluk: dict[str, str]) -> list[str]:
    """Sorudaki halk dili ifadelerinin resmi karsiliklarini dondurur.

    Ifade "*" ile bitiyorsa kok eslesmesidir: "çaldı*" -> çaldı, çaldılar.
    """
    soru = turkce_kucuk_harf(soru)

    bulunanlar = []
    for ifade, resmi_terim in sozluk.items():
        if resmi_terim in bulunanlar:
            continue

        if ifade.endswith("*"):
            desen = r"\b" + re.escape(ifade[:-1])
        else:
            desen = r"\b" + re.escape(ifade) + r"\b"

        if re.search(desen, soru):
            bulunanlar.append(resmi_terim)
    return bulunanlar


def resmi_terime_cevir(kavram: str, sozluk: dict[str, str]) -> str:
    """LLM'in yazdigi kavrami sozlukteki resmi terime cevirir: "meşru müdafaa" -> "meşru savunma".

    Resmi terim TCK madde basligiyla ayni oldugu icin baslik eslesmesi bulunur.
    Kavram zaten bir resmi terimse degistirilmez ("rüşvet" -> "yolsuzluk" olmaz).
    """
    anahtar = turkce_kucuk_harf(kavram.strip())
    resmi_terimler = {turkce_kucuk_harf(terim) for terim in sozluk.values()}
    if anahtar in resmi_terimler:
        return kavram
    return sozluk.get(anahtar) or sozluk.get(anahtar + "*") or kavram


def acik_madde_sorusu_mu(soru: str) -> bool:
    """"TCK 116 neyi düzenler?" gibi kisa, dogrudan madde sorusu mu?"""
    if not acik_madde_referanslari(soru):
        return False
    if len(soru) >= KISA_MADDE_SORUSU_UZUNLUGU:
        return False
    return MADDE_SORUSU_DESENI.search(soru.lower()) is not None


def ek_soruyu_duzenle(ek_soru, ek_soru_izni: bool) -> str | None:
    """Modelin ek sorusunu tek soruya ve uzunluk sinirina indirir."""
    if not ek_soru_izni:
        return None
    if not isinstance(ek_soru, str) or not ek_soru.strip():
        return None

    ilk_soru = ek_soru.strip().split("?")[0].strip()
    if not ilk_soru:
        return None
    return ilk_soru[:MAKS_EK_SORU_UZUNLUGU - 1] + "?"


def kavram_yanitini_coz(ham_yanit: str, ek_soru_izni: bool) -> tuple[list[str], str | None]:
    """Modelin {"suclar": [...], "kurumlar": [...], "ek_soru": ...} yanitini cozer.

    Eski {"kavramlar": [...]} bicimini ve JSON'suz virgullu listeyi de kabul eder.
    Suclar once gelir (en fazla 5), sonra kurumlar (en fazla 3).
    """
    try:
        baslangic = ham_yanit.index("{")
        bitis = ham_yanit.rindex("}") + 1
        veri = json.loads(ham_yanit[baslangic:bitis])
        ek_soru = veri.get("ek_soru")
    except (ValueError, TypeError, AttributeError):
        if any(isaret in ham_yanit for isaret in "{}[]"):
            return [], None
        kavramlar = [kavram.strip()[:MAKS_KAVRAM_UZUNLUGU] for kavram in ham_yanit.split(",") if kavram.strip()]
        return kavramlar[:LLM_MAKS_KAVRAM], None

    if "suclar" in veri or "kurumlar" in veri:
        suclar = kavram_listesini_temizle(veri.get("suclar"))[:LLM_MAKS_KAVRAM]
        kurumlar = kavram_listesini_temizle(veri.get("kurumlar"))[:LLM_MAKS_KURUM]
        kavramlar = suclar + kurumlar
    else:
        kavramlar = kavram_listesini_temizle(veri.get("kavramlar"))[:LLM_MAKS_KAVRAM]

    return kavramlar, ek_soruyu_duzenle(ek_soru, ek_soru_izni)


def kavram_listesini_temizle(deger) -> list[str]:
    """Liste olmayan veya bos ogeleri atar, uzunlugu sinirlar."""
    if not isinstance(deger, list):
        return []

    temiz_kavramlar = []
    for kavram in deger:
        if isinstance(kavram, str) and kavram.strip():
            temiz_kavramlar.append(kavram.strip()[:MAKS_KAVRAM_UZUNLUGU])
    return temiz_kavramlar


def tekrarlari_sil(kavramlar: list[str]) -> list[str]:
    """Buyuk/kucuk harf farkini onemsemeden tekrarlari siler, sirayi korur."""
    gorulenler = set()
    sonuc = []
    for kavram in kavramlar:
        if kavram.lower() in gorulenler:
            continue
        gorulenler.add(kavram.lower())
        sonuc.append(kavram)
    return sonuc


async def kavramlari_cikar(
    soru: str,
    dil_modeli: DilModeli,
    halk_dili_sozlugu: dict[str, str] | None = None,
    ek_soru_izni: bool = True,
) -> tuple[list[str], str | None]:
    """Asama 1: Halk agzindaki olayi hukuki kavramlara cevirir.

    Iki kaynak birlesir: LLM'in cikardigi kavramlar + halk dili sozlugu eslesmeleri.
    Dondurur: (kavramlar, varsa netlestirme sorusu)
    """
    if acik_madde_sorusu_mu(soru):
        return [], None

    prompt = TERCUMAN_PROMPTU
    if not ek_soru_izni:
        prompt += EK_SORU_HAKKI_BITTI

    ham_yanit = await dil_modeli.yanit_al(
        prompt,
        soru,
        sicaklik=KAVRAM_SICAKLIGI,
        maks_token=KAVRAM_MAKS_TOKEN + dusunme_payi(KAVRAM_DUSUNMESI),
        dusunme_seviyesi=KAVRAM_DUSUNMESI,
    )
    llm_kavramlari, ek_soru = kavram_yanitini_coz(ham_yanit, ek_soru_izni)
    sozluk = halk_dili_sozlugu or {}
    llm_kavramlari = [resmi_terime_cevir(kavram, sozluk) for kavram in llm_kavramlari]
    sozluk_kavramlari = halk_dili_kavramlari(soru, sozluk)

    kavramlar = tekrarlari_sil(llm_kavramlari + sozluk_kavramlari)
    return kavramlar[:TOPLAM_MAKS_KAVRAM], ek_soru


async def eksik_suclari_bul(
    soru: str,
    referanslar: list[str],
    metadatalar: list[dict],
    dil_modeli: DilModeli,
) -> list[str]:
    """Asama 2.5: Bulunan maddelerin kapsamadigi suc kavramlarini modele sorar."""
    satirlar = []
    for referans, meta in zip(referanslar, metadatalar):
        baslik = (meta.get("baslik") or "").strip()
        if baslik:
            satirlar.append(f"- {referans}: {baslik}")
    basliklar = "\n".join(satirlar) or "(boş)"

    mesaj = (
        f"SORU:\n{soru}\n\n"
        f"MEVCUT MADDELERİN BAŞLIKLARI:\n{basliklar}\n\n"
        "Eksik suç kavramları (sadece virgülle ayrılmış kelimeler veya YOK):"
    )
    ham_yanit = await dil_modeli.yanit_al(
        EKSIK_SUC_PROMPTU,
        mesaj,
        sicaklik=EKSIK_SUC_SICAKLIGI,
        maks_token=EKSIK_SUC_MAKS_TOKEN + dusunme_payi(KAVRAM_DUSUNMESI),
        dusunme_seviyesi=KAVRAM_DUSUNMESI,
    )

    if not ham_yanit or ham_yanit.upper().startswith("YOK"):
        return []

    eksikler = []
    for kavram in ham_yanit.split(","):
        kavram = kavram.strip()
        if kavram and kavram.upper() != "YOK":
            eksikler.append(kavram[:MAKS_KAVRAM_UZUNLUGU])
    return eksikler[:EKSIK_SUC_MAKS_KAVRAM]


async def eksik_suclari_guvenli_bul(soru, referanslar, metadatalar, dil_modeli) -> list[str]:
    """Eksik suc kontrolu basarisiz olursa analizi durdurmadan bos liste dondurur."""
    try:
        return await eksik_suclari_bul(soru, referanslar, metadatalar, dil_modeli)
    except Exception as hata:
        print(f"Eksik suç kontrolü atlandı: {type(hata).__name__}")
        return []


async def kaynaklari_ara(soru: str, kavramlar: list[str], durum):
    """Asama 2: Hibrit aramayi ayri bir is parcaciginda calistirir (CPU isi)."""
    return await asyncio.to_thread(
        maddeleri_bul,
        soru,
        durum.embedding_modeli,
        durum.koleksiyon,
        durum.kaynak_sayisi,
        kavramlar,
        durum.bm25_indeksi,
    )


def belirsiz_olay_mi(istek, kavramlar: list[str]) -> bool:
    """Ek soru atlandi ve olayda hala somut bir eylem yoksa True."""
    if not istek.ek_soru_yanitlandi:
        return False
    if kavramlar or istek.ek_bilgi.strip():
        return False
    return not acik_madde_referanslari(istek.soru)


def ilerleme(adim: str, mesaj: str) -> dict:
    """adim: panelin ilerleme cizelgesindeki asama kodu."""
    return {"type": "progress", "adim": adim, "message": mesaj}


def denetim_sonucu(mutalaa: str, referanslar: list[str], araliklar: list[str], durum) -> dict:
    """Mutalaa bittikten sonra eklenen kural tabanli denetim bilgileri."""
    depo = getattr(durum, "mevzuat", None)
    return {
        "model": durum.dil_modeli.model_adi,
        "kaynaksiz_araliklar": araliklar,
        "atiflar": atiflari_denetle(mutalaa, referanslar, depo) if depo else [],
    }


def sonuc(soru: str, kavramlar: list[str], referanslar: list[str], mutalaa: str, ek_soru: str | None = None) -> dict:
    return {
        "type": "result",
        "soru": soru,
        "cikarilan_kavramlar": kavramlar,
        "bulunan_madde_numaralari": referanslar,
        "mutalaa": mutalaa,
        "ek_soru": ek_soru,
    }


async def analiz_olaylari(istek, durum):
    """Tum analiz adimlarini calistirir ve her adimda istemciye bir olay gonderir."""
    yield ilerleme("sira", "Analiz sırası bekleniyor…")

    async with durum.analiz_kilidi:
        asama = "Kavram çıkarma"
        try:
            soru = istek.analiz_metni()

            yield ilerleme("kavram", "Olay ve hukuki kavramlar inceleniyor…")
            kavramlar, ek_soru = await kavramlari_cikar(
                soru,
                durum.dil_modeli,
                durum.halk_dili_sozlugu,
                ek_soru_izni=not istek.ek_soru_yanitlandi,
            )
            if ek_soru:
                yield sonuc(istek.soru, kavramlar, [], mutalaa=ek_soru, ek_soru=ek_soru)
                return
            if belirsiz_olay_mi(istek, kavramlar):
                yield sonuc(istek.soru, [], [], mutalaa=BELIRSIZ_OLAY_YANITI)
                return

            asama = "Hibrit arama"
            yield ilerleme("arama", "Kanun kaynakları anlam ve kelime eşleşmesiyle aranıyor…")
            referanslar, kaynak_metni, metadatalar = await kaynaklari_ara(soru, kavramlar, durum)

            asama = "Eksik suç kontrolü"
            yield ilerleme("kapsam", "Kaynakların kapsamı kontrol ediliyor…")
            eksikler = await eksik_suclari_guvenli_bul(soru, referanslar, metadatalar, durum.dil_modeli)
            eksikler = [resmi_terime_cevir(kavram, durum.halk_dili_sozlugu or {}) for kavram in eksikler]
            yeni_kavramlar = tekrarlari_sil(kavramlar + eksikler)
            if len(yeni_kavramlar) > len(kavramlar):
                # Eksik suc onerileri kendi payiyla eklenir; eskiden liste doluysa sessizce atiliyordu
                kavramlar = yeni_kavramlar[:TOPLAM_MAKS_KAVRAM + EKSIK_SUC_MAKS_KAVRAM]
                referanslar, kaynak_metni, metadatalar = await kaynaklari_ara(soru, kavramlar, durum)

            tablo = ceza_tablosu(referanslar, durum.ceza_indeksi)
            yield {
                "type": "sources",
                "cikarilan_kavramlar": kavramlar,
                "bulunan_madde_numaralari": referanslar,
            }

            asama = "Mütalaa üretimi"
            yield ilerleme("mutalaa", "Yanıt hazırlanıyor…")
            mesaj = f"{kaynak_metni}{tablo}SORU:\n{soru}"
            parcalar = []
            try:
                async for parca in durum.dil_modeli.yanit_akisi(
                    MUTALAA_PROMPTU,
                    mesaj,
                    sicaklik=MUTALAA_SICAKLIGI,
                    maks_token=MUTALAA_MAKS_TOKEN + dusunme_payi(MUTALAA_DUSUNMESI),
                    dusunme_seviyesi=MUTALAA_DUSUNMESI or None,
                    ornekleme=ornekleme_ayarlari(MUTALAA_TOP_P, MUTALAA_TOP_K),
                ):
                    parcalar.append(parca)
                    yield {"type": "token", "content": parca}
            except CiktiSiniriAsildi:
                yield {"type": "error", "message": KESILEN_YANIT_MESAJI}
                return

            if not parcalar:
                raise ValueError("Bos model yaniti")

            yield ilerleme("denetim", "Atıflar ve ceza aralıkları denetleniyor…")
            araliklar = kaynaksiz_araliklar("".join(parcalar), kaynak_metni + tablo)
            uyari = aralik_uyarisi(araliklar)
            if uyari:
                parcalar.append(uyari)
                yield {"type": "token", "content": uyari}

            mutalaa = "".join(parcalar).strip()
            yield {
                **sonuc(istek.soru, kavramlar, referanslar, mutalaa),
                **denetim_sonucu(mutalaa, referanslar, araliklar, durum),
            }

        except Exception as hata:
            print(f"{asama} başarısız: {type(hata).__name__}")
            yield {"type": "error", "message": HATA_MESAJI.format(asama=asama)}


async def sse_akisi(istek, durum):
    """Analiz olaylarini SSE metnine cevirir.

    Model uzun sure dusunurken her 10 saniyede bir "keep-alive" gonderir;
    istemci baglantiyi keserse model akisi da kapatilir.
    """
    olaylar = analiz_olaylari(istek, durum)
    bekleyen = None
    try:
        while True:
            if bekleyen is None:
                bekleyen = asyncio.create_task(anext(olaylar))

            tamamlananlar, _ = await asyncio.wait({bekleyen}, timeout=CANLI_TUTMA_SANIYESI)
            if not tamamlananlar:
                yield ": keep-alive\n\n"
                continue

            try:
                olay = bekleyen.result()
            except StopAsyncIteration:
                return
            bekleyen = None
            yield "data: " + json.dumps(olay, ensure_ascii=False) + "\n\n"
    finally:
        if bekleyen is not None:
            bekleyen.cancel()
            try:
                await bekleyen
            except (asyncio.CancelledError, StopAsyncIteration):
                pass
        await olaylar.aclose()
