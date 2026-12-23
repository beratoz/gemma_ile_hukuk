"""Atif denetimi: mutalaadaki madde atiflarini kanun verisiyle karsilastirir (stdlib).

Her atif icin durum:
  kaynakli    : madde modele verilen kaynaklar arasindaydi
  kaynak_disi : madde gercek, ama model metnini gormeden yazdi
  veride_yok  : numara kanunun araliginda, fakat metni veri setinde yok
  gecersiz    : boyle bir madde veya fikra yok
"""

from __future__ import annotations

import re
from collections import defaultdict

from mevzuat import DOKTRIN, GEREKCE, MevzuatDeposu
from retrieval import kelimelere_ayir

# "TCK Madde 125/1", "TCK m. 86", "TCK'nın 125. maddesi", "CMK 231/5"
ATIF_DESENI = re.compile(
    r"\b(TCK|CMK|CGTIK)"
    r"(?:['’]?\s?(?:nın|nin|nun|nün|na|ne|ya|ye|da|de))?"
    r"\s*(?:madde(?:si)?|md?\.)?\s*"
    r"(\d{1,3})(?!\d)(?:\s*/\s*(\d{1,2})(?!\d))?",
    re.IGNORECASE,
)
# "TCK Madde 125 — Hakaret": atiftan sonra yazilan suc adi. "TCK 86/3-e" bent harfidir, ad degil.
SUC_ADI = re.compile(r"^[*_]*\s+[—–-]\s+([A-Za-zÇĞİÖŞÜçğıöşüâîû ]{4,60})")
# "Hakaret (TCK 125/1)", "**Suç:** Hakaret suçu (TCK 125)": parantezli atiftan once yazilan ad
ONCEKI_AD = re.compile(r"(?:^|[\n:;,.•()—–-])\s*([A-Za-zÇĞİÖŞÜçğıöşüâîû ]{4,60}?)\s*:?\s*\(\s*$")
ONCEKI_METIN_UZUNLUGU = 100
# "TCK 86/2: Hakaret suçu, ...", "TCK 125 (Hakaret)": iki nokta veya parantezden sonraki ad
SONRAKI_AD = re.compile(
    r"^[*_\s]*[:(][*_\s]*([A-Za-zÇĞİÖŞÜçğıöşüâîû ]{4,60}?)(?=\s+suç|[*_\s]*(?:[,.;:()\n]|$))"
)
SUC_KELIMESI = re.compile(r"\s+suç\w*$", re.IGNORECASE)
KOK_UZUNLUGU = 5
YAKIN_AD_ORANI = 0.6


def onceki_adi_bul(metin: str, atif_baslangici: int) -> str:
    """"Hakaret (TCK 86/2" icin "Hakaret". Parantezli atif degilse bos."""
    onceki = metin[max(0, atif_baslangici - ONCEKI_METIN_UZUNLUGU):atif_baslangici]
    eslesme = ONCEKI_AD.search(re.sub(r"[*_#]", "", onceki))
    return SUC_KELIMESI.sub("", eslesme.group(1).strip()) if eslesme else ""


def atiflari_bul(metin: str) -> list[dict]:
    """Atiflari ilk gecis sirasiyla, tekrarsiz dondurur."""
    bulunanlar: dict[tuple, dict] = {}
    for eslesme in ATIF_DESENI.finditer(metin or ""):
        kaynak = eslesme.group(1).upper()
        numara = int(eslesme.group(2))
        fikra = int(eslesme.group(3)) if eslesme.group(3) else None

        anahtar = (kaynak, numara, fikra)
        atif = bulunanlar.setdefault(
            anahtar,
            {"kaynak": kaynak, "no": numara, "fikra": fikra, "yazilan_ad": "", "aday_adlar": []},
        )

        suc_adi = SUC_ADI.match(metin[eslesme.end():])
        if suc_adi and not atif["yazilan_ad"]:
            atif["yazilan_ad"] = suc_adi.group(1).strip()

        onceki_ad = onceki_adi_bul(metin, eslesme.start())
        if onceki_ad:
            atif["aday_adlar"].append(onceki_ad)

        sonraki_ad = SONRAKI_AD.match(metin[eslesme.end():])
        if sonraki_ad:
            atif["aday_adlar"].append(sonraki_ad.group(1).strip())
    return list(bulunanlar.values())


def kelime_kokleri(ad: str) -> frozenset[str]:
    return frozenset(kelime[:KOK_UZUNLUGU] for kelime in kelimelere_ayir(ad))


def ad_uyusuyor_mu(yazilan_ad: str, resmi_baslik: str) -> bool:
    """Yazilan suc adi ile kanundaki baslik ortak bir kelime koku tasiyor mu?"""
    return bool(kelime_kokleri(yazilan_ad) & kelime_kokleri(resmi_baslik))


def baska_basliga_benziyor_mu(ad: str, kanun_basliklari: set[frozenset]) -> bool:
    """Ad, bir madde basligiyla ayni mi veya ona cok yakin mi?

    "İşyeri dokunulmazlığını ihlal", "Konut dokunulmazlığının ihlali" basligina yakindir.
    """
    kokler = kelime_kokleri(ad)
    if kokler in kanun_basliklari:
        return True
    for baslik in kanun_basliklari:
        ortak = len(kokler & baslik)
        if ortak >= 2 and ortak >= YAKIN_AD_ORANI * max(len(kokler), len(baslik)):
            return True
    return False


def ad_uyusmazligi_bul(atif: dict, baslik: str, kanun_basliklari: set[frozenset]) -> str:
    """Maddeyle uyusmayan suc adini dondurur.

    Tireden sonraki ad ("TCK 106 — Şantaj") dogrudan karsilastirilir. Parantez ve iki
    nokta cevresindeki metin siradan bir cumle parcasi olabilir; yalnizca ayni kanundaki
    baska bir maddenin basligina benziyorsa uyusmazlik sayilir.
    """
    if not baslik:
        return ""
    if atif["yazilan_ad"] and not ad_uyusuyor_mu(atif["yazilan_ad"], baslik):
        return atif["yazilan_ad"]
    for ad in atif["aday_adlar"]:
        if not ad_uyusuyor_mu(ad, baslik) and baska_basliga_benziyor_mu(ad, kanun_basliklari):
            return ad
    return ""


def atif_durumu(atif: dict, verilen_kaynaklar: set[str], depo: MevzuatDeposu) -> str:
    madde = depo.getir(atif["kaynak"], atif["no"])
    if madde is None:
        return "veride_yok" if depo.aralikta_mi(atif["kaynak"], atif["no"]) else "gecersiz"
    if atif["fikra"] is not None and not depo.fikra_var_mi(madde, atif["fikra"]):
        return "gecersiz"

    adaylar = {f"{atif['kaynak']} {atif['no']}"}
    if atif["kaynak"] == "TCK":
        adaylar |= {f"{GEREKCE} {atif['no']}", f"{DOKTRIN} {atif['no']}"}
    return "kaynakli" if adaylar & verilen_kaynaklar else "kaynak_disi"


def atiflari_denetle(metin: str, referanslar: list[str], depo: MevzuatDeposu) -> list[dict]:
    """Mutalaadaki her atif icin durum, resmi baslik ve uyarilari dondurur."""
    verilen_kaynaklar = set(referanslar)
    kanun_basliklari = defaultdict(set)
    for (kaynak, _), madde in depo.maddeler.items():
        kanun_basliklari[kaynak].add(kelime_kokleri(madde["baslik"]))

    sonuclar = []
    for atif in atiflari_bul(metin):
        madde = depo.getir(atif["kaynak"], atif["no"])
        baslik = madde["baslik"] if madde else ""

        sonuclar.append({
            "kaynak": atif["kaynak"],
            "no": atif["no"],
            "fikra": atif["fikra"],
            "baslik": baslik,
            "durum": atif_durumu(atif, verilen_kaynaklar, depo),
            "ad_uyusmazligi": ad_uyusmazligi_bul(atif, baslik, kanun_basliklari[atif["kaynak"]]),
            "mulga": bool(madde and madde["mulga"]),
            "degisti": bool(depo.degisiklik_uyarilari(atif["kaynak"], atif["no"])),
        })
    return sonuclar
