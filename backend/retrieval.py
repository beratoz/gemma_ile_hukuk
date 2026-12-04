"""Asama 2: Hibrit arama.

Her sorgu iki kanalda aranir:
  1) Anlamsal arama: E5 vektorleri ile ChromaDB
  2) Kelime aramasi: BM25

Iki kanalin siralamalari Reciprocal Rank Fusion (RRF) ile birlestirilir.
"""

from __future__ import annotations

import math
import os
import re
from collections import Counter, defaultdict
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    import chromadb
    from sentence_transformers import SentenceTransformer


BASLIK_KAYNAKLARI = ("TCK", "CMK")

# Embedding modeline gore sorgu oneki (E5: "query: ", EmbeddingGemma: "task: search result | query: ")
SORGU_ONEKI = os.getenv("EMBEDDING_QUERY_PREFIX", "query: ")

DURAK_KELIMELERI = {
    "ve", "veya", "ile", "bir", "bu", "su", "o", "da", "de",
    "mi", "mu", "icin", "gore", "nedir",
}

BM25_K1 = 1.5
BM25_B = 0.75
BASLIK_AGIRLIGI = 3
TAM_BASLIK_CARPANI = 1.75

RRF_K = 60
SORGU_BASINA_EN_AZ_SONUC = 3
SORGU_BASINA_EN_COK_SONUC = 6

ACIK_MADDE_DESENI = re.compile(
    r"\b(TCK_GEREKCE|TCK_DOKTRIN|TCK|CMK|CGTIK)\s*(?:madde(?:si)?\s*)?(\d+(?:/\d+)?)\b",
    re.IGNORECASE,
)


def turkce_kucuk_harf(metin: str) -> str:
    """Turkceye uygun kucuk harf: "İ" -> "i", "I" -> "ı" (str.lower() "İ"yi "i̇" yapar)."""
    return metin.translate(str.maketrans({"I": "ı", "İ": "i"})).lower()


def kelimelere_ayir(metin: str) -> list[str]:
    """Metni kucuk harfe cevirip kelimelere ayirir; Turkce I/i ve sapkali harfleri esitler."""
    metin = turkce_kucuk_harf(metin)
    metin = metin.translate(str.maketrans("ıâîû", "iaiu"))

    kelimeler = re.findall(r"\w+", metin)
    return [kelime for kelime in kelimeler if kelime not in DURAK_KELIMELERI]


def kaynak_ve_numara(meta: dict, kimlik: str) -> tuple[str, str]:
    """Bir kaydin kaynak kodunu (TCK, CMK...) ve madde numarasini dondurur."""
    kaynak = (meta.get("kaynak_kodu") or "TCK").strip() or "TCK"
    numara = (
        meta.get("birim_no")
        or meta.get("madde_no")
        or meta.get("madde")
        or kimlik
    )
    return kaynak, str(numara)


def madde_anahtari(meta: dict, kimlik: str) -> str:
    """Ornek: "TCK 141"."""
    kaynak, numara = kaynak_ve_numara(meta, kimlik)
    return f"{kaynak} {numara}"


def acik_madde_referanslari(metin: str) -> set[str]:
    """Metinde acikca yazilan maddeleri bulur. "TCK 141/1" -> {"TCK 141"}."""
    referanslar = set()
    for kaynak, numara in ACIK_MADDE_DESENI.findall(metin):
        madde_no = numara.split("/")[0]
        referanslar.add(f"{kaynak.upper()} {madde_no}")
    return referanslar


def kaynak_blogu_olustur(parca: dict, sira: int) -> str:
    """LLM'e gonderilecek "--- KAYNAK n: ... ---" blogunu hazirlar."""
    meta = parca["meta"]
    kaynak, numara = kaynak_ve_numara(meta, parca["kimlik"])

    baslik = (meta.get("baslik") or "").strip()
    baslik_kismi = f" — {baslik}" if baslik else ""

    parca_no = meta.get("chunk_no")
    parca_toplam = meta.get("chunk_toplam")
    parca_kismi = ""
    if parca_no and parca_toplam and parca_toplam > 1:
        parca_kismi = f" (parça {parca_no}/{parca_toplam})"

    ust_bilgi = f"--- KAYNAK {sira}: {kaynak} Madde {numara}{baslik_kismi}{parca_kismi} ---"
    return f"{ust_bilgi}\n{parca['metin']}\n\n"


class BM25Indeksi:
    """ChromaDB'deki metinlerden RAM'de kurulan kelime arama indeksi."""

    def __init__(self, kayitlar: dict):
        self.parcalar = []
        self.uzunluklar = []
        self.basliklar = []
        self.ters_indeks = defaultdict(dict)

        for kimlik, metin, meta in zip(kayitlar["ids"], kayitlar["documents"], kayitlar["metadatas"]):
            meta = meta or {}
            if meta.get("mulga") or not metin:
                continue

            anahtar = madde_anahtari(meta, kimlik)
            baslik_kelimeleri = kelimelere_ayir(meta.get("baslik", ""))
            kelimeler = kelimelere_ayir(f"{anahtar} {metin}") + baslik_kelimeleri * BASLIK_AGIRLIGI

            sira = len(self.parcalar)
            self.parcalar.append({"kimlik": kimlik, "metin": metin, "meta": meta, "anahtar": anahtar})
            self.uzunluklar.append(len(kelimeler))
            self.basliklar.append(baslik_kelimeleri)

            for kelime, tekrar in Counter(kelimeler).items():
                self.ters_indeks[kelime][sira] = tekrar

        toplam_uzunluk = sum(self.uzunluklar)
        self.ortalama_uzunluk = toplam_uzunluk / max(1, len(self.uzunluklar)) or 1

    def ara(self, sorgu: str, limit: int) -> list[dict]:
        """BM25 puanina gore en iyi parcalari dondurur; her maddeden yalnizca bir parca."""
        if limit <= 0:
            return []

        puanlar = defaultdict(float)
        belge_sayisi = len(self.parcalar)
        sorgu_kelimeleri = kelimelere_ayir(sorgu)

        for kelime in set(sorgu_kelimeleri):
            gecen_belgeler = self.ters_indeks.get(kelime, {})
            gecen_sayisi = len(gecen_belgeler)
            idf = math.log(1 + (belge_sayisi - gecen_sayisi + 0.5) / (gecen_sayisi + 0.5))

            for sira, tekrar in gecen_belgeler.items():
                uzunluk_orani = self.uzunluklar[sira] / self.ortalama_uzunluk
                payda = tekrar + BM25_K1 * (1 - BM25_B + BM25_B * uzunluk_orani)
                puanlar[sira] += idf * tekrar * (BM25_K1 + 1) / payda

        for sira in puanlar:
            if sorgu_kelimeleri == self.basliklar[sira]:
                puanlar[sira] *= TAM_BASLIK_CARPANI

        sirali = sorted(puanlar, key=lambda sira: (-puanlar[sira], self.parcalar[sira]["kimlik"]))

        sonuclar = []
        gorulen_maddeler = set()
        for sira in sirali:
            parca = self.parcalar[sira]
            if parca["anahtar"] in gorulen_maddeler:
                continue
            gorulen_maddeler.add(parca["anahtar"])
            sonuclar.append(parca)
            if len(sonuclar) >= limit:
                break
        return sonuclar

    def baslik_eslesmeleri(self, kavram: str, kaynaklar=BASLIK_KAYNAKLARI, limit: int = 2) -> list[dict]:
        """Kavram bir kanun maddesinin basliginda butun olarak geciyorsa o maddeyi dondurur.

        Ornek: "mesru savunma" -> TCK 25 "Mesru Savunma ve Zorunluluk Hali".
        En kisa (en tam) baslik once gelir.
        """
        kavram_kelimeleri = kelimelere_ayir(kavram)
        if not kavram_kelimeleri:
            return []

        boyut = len(kavram_kelimeleri)
        bulunanlar = {}
        for parca, baslik in zip(self.parcalar, self.basliklar):
            if parca["meta"].get("kaynak_kodu", "TCK") not in kaynaklar:
                continue
            if parca["anahtar"] in bulunanlar:
                continue

            for baslangic in range(len(baslik) - boyut + 1):
                if baslik[baslangic:baslangic + boyut] == kavram_kelimeleri:
                    bulunanlar[parca["anahtar"]] = (len(baslik), parca)
                    break

        sirali = sorted(bulunanlar.values(), key=lambda oge: (oge[0], oge[1]["anahtar"]))
        return [parca for _, parca in sirali[:limit]]


def anlamsal_ara(
    sorgu: str,
    embedding_modeli: SentenceTransformer,
    koleksiyon: "chromadb.Collection",
    limit: int,
) -> list[dict]:
    """Embedding vektoru ile ChromaDB'de arama yapar."""
    vektor = embedding_modeli.encode(SORGU_ONEKI + sorgu, normalize_embeddings=True).tolist()
    sonuc = koleksiyon.query(query_embeddings=[vektor], n_results=limit, where={"mulga": False})

    parcalar = []
    for metin, meta, kimlik in zip(sonuc["documents"][0], sonuc["metadatas"][0], sonuc["ids"][0]):
        meta = meta or {}
        if not metin or meta.get("mulga"):
            continue
        parcalar.append({
            "kimlik": kimlik,
            "metin": metin,
            "meta": meta,
            "anahtar": madde_anahtari(meta, kimlik),
        })
    return parcalar


class RRFBirlestirici:
    """Farkli arama listelerini Reciprocal Rank Fusion ile tek siralamada birlestirir."""

    def __init__(self):
        self.maddeler: dict[str, dict] = {}

    def ekle(self, parcalar: list[dict]):
        gorulen_maddeler = set()
        for sira, parca in enumerate(parcalar, start=1):
            anahtar = parca["anahtar"]
            if anahtar in gorulen_maddeler:
                continue
            gorulen_maddeler.add(anahtar)

            katki = 1 / (RRF_K + sira)

            if anahtar not in self.maddeler:
                self.maddeler[anahtar] = {**parca, "puan": 0, "parca_puanlari": defaultdict(float)}
            madde = self.maddeler[anahtar]
            madde["puan"] += katki
            madde["parca_puanlari"][parca["kimlik"]] += katki

            en_iyi_parca_puani = madde["parca_puanlari"][madde["kimlik"]]
            if madde["parca_puanlari"][parca["kimlik"]] > en_iyi_parca_puani:
                madde.update(parca)

    def sirala(self, oncelikli: set[str], limit: int) -> list[dict]:
        """Acikca istenen maddeler once, sonra RRF puanina gore."""
        def siralama_anahtari(madde):
            return (madde["anahtar"] not in oncelikli, -madde["puan"], madde["anahtar"])

        return sorted(self.maddeler.values(), key=siralama_anahtari)[:limit]


def maddeleri_bul(
    soru: str,
    embedding_modeli: SentenceTransformer,
    koleksiyon: "chromadb.Collection",
    kaynak_sayisi: int,
    kavramlar: list[str] | None = None,
    bm25_indeksi: BM25Indeksi | None = None,
) -> tuple[list[str], str, list[dict]]:
    """Soru ve her kavram icin hibrit arama yapar.

    Dondurur: (madde referanslari, LLM'e gidecek kaynak metni, metadata listesi)
    """
    kavramlar = [kavram for kavram in (kavramlar or []) if kavram.strip()]
    sorgular = list(dict.fromkeys([soru] + kavramlar))
    sorgu_basina_sonuc = max(SORGU_BASINA_EN_AZ_SONUC, min(kaynak_sayisi, SORGU_BASINA_EN_COK_SONUC))

    birlestirici = RRFBirlestirici()
    for sorgu in sorgular:
        birlestirici.ekle(anlamsal_ara(sorgu, embedding_modeli, koleksiyon, sorgu_basina_sonuc))

        if bm25_indeksi:
            birlestirici.ekle(bm25_indeksi.ara(sorgu, sorgu_basina_sonuc))
            if sorgu != soru:
                birlestirici.ekle(bm25_indeksi.baslik_eslesmeleri(sorgu))

    acik_maddeler = acik_madde_referanslari(soru)
    if bm25_indeksi:
        istenen_parcalar = [
            parca for parca in bm25_indeksi.parcalar
            if parca["anahtar"] in acik_maddeler
        ]
        birlestirici.ekle(istenen_parcalar)

    secilenler = birlestirici.sirala(oncelikli=acik_maddeler, limit=kaynak_sayisi)

    referanslar = []
    bloklar = []
    metadatalar = []
    for sira, madde in enumerate(secilenler, start=1):
        referanslar.append(madde_anahtari(madde["meta"], madde["kimlik"]))
        bloklar.append(kaynak_blogu_olustur(madde, sira))
        metadatalar.append(madde["meta"])

    return referanslar, "".join(bloklar), metadatalar
