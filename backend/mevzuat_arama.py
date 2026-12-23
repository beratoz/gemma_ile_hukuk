"""Panelin mevzuat aramasi: dogrudan madde numarasi + BM25 + anlamsal arama."""

from __future__ import annotations

import re
from typing import TYPE_CHECKING

from atiflar import ATIF_DESENI, atiflari_bul
from mevzuat import DOKTRIN, GEREKCE, MevzuatDeposu
from retrieval import BM25Indeksi, RRFBirlestirici, anlamsal_ara, kaynak_ve_numara, kelimelere_ayir

if TYPE_CHECKING:
    import chromadb
    from sentence_transformers import SentenceTransformer

ADAY_SAYISI = 80
ALINTI_UZUNLUGU = 220
ALINTI_ONCESI = 60
KOK_UZUNLUGU = 5

YALNIZ_NUMARA = re.compile(r"^\s*(?:m\.?|md\.?|madde)?\s*(\d{1,3})(?:\s*/\s*(\d{1,2}))?\s*$", re.IGNORECASE)


def dogrudan_maddeler(sorgu: str, depo: MevzuatDeposu) -> list[dict]:
    """"TCK 86/2" -> o madde; yalnizca "86" -> TCK 86 ve CMK 86."""
    yalniz_numara = YALNIZ_NUMARA.match(sorgu)
    if yalniz_numara:
        fikra = int(yalniz_numara.group(2)) if yalniz_numara.group(2) else None
        adaylar = [
            {"kaynak": kaynak, "no": int(yalniz_numara.group(1)), "fikra": fikra}
            for kaynak in ("TCK", "CMK")
        ]
    else:
        adaylar = atiflari_bul(sorgu)

    return [aday for aday in adaylar if depo.getir(aday["kaynak"], aday["no"])]


def yalniz_madde_sorgusu_mu(sorgu: str) -> bool:
    """"TCK 86/2" veya "125" gibi, aranacak baska kelime icermeyen sorgu."""
    if YALNIZ_NUMARA.match(sorgu):
        return True
    return bool(ATIF_DESENI.search(sorgu)) and not re.search(r"\w{3,}", ATIF_DESENI.sub("", sorgu))


def ek_kaynaklari_ekle(maddeler: list[dict], depo: MevzuatDeposu) -> list[dict]:
    """TCK maddesinin ardina gerekcesini ve doktrinini ekler."""
    sonuc = []
    for madde in maddeler:
        sonuc.append(madde)
        if madde["kaynak"] != "TCK":
            continue
        for kaynak in (GEREKCE, DOKTRIN):
            if depo.getir(kaynak, madde["no"]):
                sonuc.append({"kaynak": kaynak, "no": madde["no"], "fikra": None})
    return sonuc


def alinti_cikar(metin: str, sorgu: str) -> str:
    """Sorgudaki bir kelimenin gectigi yerin cevresinden kisa alinti alir."""
    metin = " ".join(metin.split())
    kokler = [kelime[:KOK_UZUNLUGU] for kelime in kelimelere_ayir(sorgu) if len(kelime) >= 3]

    konum = 0
    for eslesme in re.finditer(r"\w+", metin):
        kelimeler = kelimelere_ayir(eslesme.group(0))
        if kelimeler and any(kelimeler[0].startswith(kok) for kok in kokler):
            konum = eslesme.start()
            break

    baslangic = max(0, konum - ALINTI_ONCESI)
    if baslangic:
        baslangic = metin.find(" ", baslangic) + 1
    alinti = metin[baslangic:baslangic + ALINTI_UZUNLUGU]
    on_ek = "…" if baslangic else ""
    son_ek = "…" if baslangic + ALINTI_UZUNLUGU < len(metin) else ""
    return on_ek + alinti + son_ek


def mevzuat_ara(
    sorgu: str,
    kaynak: str | None,
    limit: int,
    depo: MevzuatDeposu,
    bm25_indeksi: BM25Indeksi,
    embedding_modeli: SentenceTransformer,
    koleksiyon: "chromadb.Collection",
) -> list[dict]:
    """Panelin sonuc listesi: madde basina bir satir, dogrudan istenen madde en ustte."""
    yalniz_madde = yalniz_madde_sorgusu_mu(sorgu)
    dogrudan = dogrudan_maddeler(sorgu, depo)
    if yalniz_madde:
        dogrudan = ek_kaynaklari_ekle(dogrudan, depo)
    sonuclar = [{**aday, "dogrudan": True} for aday in dogrudan if kaynak in (None, aday["kaynak"])]

    if not yalniz_madde:
        birlestirici = RRFBirlestirici()
        listeler = [
            bm25_indeksi.baslik_eslesmeleri(sorgu, limit=5),
            bm25_indeksi.ara(sorgu, ADAY_SAYISI),
            anlamsal_ara(sorgu, embedding_modeli, koleksiyon, ADAY_SAYISI),
        ]
        for liste in listeler:
            uygunlar = [
                parca for parca in liste
                if kaynak in (None, kaynak_ve_numara(parca["meta"], parca["kimlik"])[0])
            ]
            birlestirici.ekle(uygunlar)

        eklenenler = {(sonuc["kaynak"], sonuc["no"]) for sonuc in sonuclar}
        for parca in birlestirici.sirala(oncelikli=set(), limit=limit):
            parca_kaynagi, numara = kaynak_ve_numara(parca["meta"], parca["kimlik"])
            if not numara.isdigit() or (parca_kaynagi, int(numara)) in eklenenler:
                continue
            sonuclar.append({"kaynak": parca_kaynagi, "no": int(numara), "fikra": None, "dogrudan": False})

    for sonuc in sonuclar:
        madde = depo.getir(sonuc["kaynak"], sonuc["no"])
        sonuc["baslik"] = madde["baslik"] if madde else ""
        sonuc["alinti"] = alinti_cikar(madde["metin"], sorgu) if madde else ""
        sonuc["degisti"] = bool(depo.degisiklik_uyarilari(sonuc["kaynak"], sonuc["no"]))
    return sonuclar[:limit]
