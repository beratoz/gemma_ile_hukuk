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
KOK_UZUNLUGU = int(os.getenv("BM25_KOK_UZUNLUGU", "0"))  # 0 = kapali; 5 = ilk 5 harf (olcumde fark yok)
BM25_B = 0.75
BASLIK_AGIRLIGI = 3
TAM_BASLIK_CARPANI = 1.75

RRF_K = 60
SORGU_BASINA_EN_AZ_SONUC = 3
SORGU_BASINA_EN_COK_SONUC = 6

# Kaynak secimi (adim 2)
KANUN_KAYNAKLARI = ("TCK", "CMK", "CGTIK")
YORUM_KAYNAKLARI = {"TCK_GEREKCE": "TCK", "TCK_DOKTRIN": "TCK"}
MAKS_YORUM_KAYNAGI = 3      # 8 kaynagin en fazla 3'u gerekce/doktrin olsun
MAKS_KAVRAM_GARANTISI = 5   # her kavramin en iyi kanun maddesine ayrilan yer
MAKS_ILISKILI_MADDE = 3

# Bir madde bulununca birlikte degerlendirilmesi gereken maddeler.
# Veride "referans_maddeler" alani bos oldugu icin elle yazildi; madde basliklari tck_rag.json'dan dogrulandi.
ILISKILI_MADDELER = {
    "TCK 25": ["TCK 27"],                 # mesru savunma -> sinirin asilmasi
    "TCK 81": ["TCK 82"],                 # kasten oldurme -> nitelikli hal
    "TCK 86": ["TCK 87"],                 # kasten yaralama -> neticesi sebebiyle agirlasmis yaralama
    "TCK 107": ["TCK 106"],               # santaj -> tehdit
    "TCK 125": ["TCK 129"],               # hakaret -> haksiz fiil nedeniyle veya karsilikli hakaret
    "TCK 141": ["TCK 142", "TCK 143"],    # hirsizlik -> nitelikli hirsizlik, gece vakti
    "TCK 142": ["TCK 141", "TCK 143"],
    "TCK 148": ["TCK 149"],               # yagma -> nitelikli yagma
    "TCK 151": ["TCK 152"],               # mala zarar verme -> nitelikli hal
    "TCK 157": ["TCK 158"],               # dolandiricilik -> nitelikli dolandiricilik
    "TCK 158": ["TCK 157"],
    "CMK 231": ["TCK 51", "TCK 50"],      # HAGB -> erteleme, secenek yaptirimlar
    "TCK 51": ["CMK 231"],
}
# Birlikte bulunduklarinda ek madde gerektiren suclar: kavgada hakaret + yaralama
BIRLIKTE_ILISKILI_MADDELER = [
    ({"TCK 86", "TCK 125"}, ["TCK 29", "TCK 129"]),  # haksiz tahrik, 129/2 yaralamaya tepki hakaret
]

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


def arama_terimleri(metin: str) -> list[str]:
    """BM25 terimleri: kelimelerin ilk KOK_UZUNLUGU harfi ("fotoğraflarımı" -> "fotoğ").

    Turkce eklemeli bir dil; kok bulucu olmadan "küfretti" ile "küfür" eslesmez.
    Can vd. (2008, Bilkent) ilk 5 harfe kesmenin Turkce aramada kok bulucu kadar
    etkili oldugunu gostermistir.
    """
    if not KOK_UZUNLUGU:
        return kelimelere_ayir(metin)
    return [kelime[:KOK_UZUNLUGU] for kelime in kelimelere_ayir(metin)]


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


def kaynak_kodu(anahtar: str) -> str:
    """"TCK_DOKTRIN 25" -> "TCK_DOKTRIN"."""
    return anahtar.split(" ", 1)[0]


def yorum_mu(anahtar: str) -> bool:
    """Gerekce veya doktrin kaydi mi?"""
    return kaynak_kodu(anahtar) in YORUM_KAYNAKLARI


def ana_madde(anahtar: str) -> str:
    """Gerekce/doktrin kaydinin ait oldugu kanun maddesi: "TCK_DOKTRIN 25" -> "TCK 25"."""
    kaynak, numara = anahtar.split(" ", 1)
    return f"{YORUM_KAYNAKLARI.get(kaynak, kaynak)} {numara}"


def iliskili_maddeler(maddeler: list[str]) -> list[str]:
    """Bulunan maddelerle birlikte degerlendirilmesi gereken maddeler (bulunanlar haric)."""
    bulunanlar = set(maddeler)
    sonuc = []
    for madde in maddeler:
        sonuc.extend(ILISKILI_MADDELER.get(madde, []))
    for gerekenler, eklenecekler in BIRLIKTE_ILISKILI_MADDELER:
        if gerekenler <= bulunanlar:
            sonuc.extend(eklenecekler)
    return [madde for madde in dict.fromkeys(sonuc) if madde not in bulunanlar]


def acik_madde_referanslari(metin: str) -> set[str]:
    """Metinde acikca yazilan maddeleri bulur. "TCK 141/1" -> {"TCK 141"}."""
    referanslar = set()
    for kaynak, numara in ACIK_MADDE_DESENI.findall(metin):
        madde_no = numara.split("/")[0]
        referanslar.add(f"{kaynak.upper()} {madde_no}")
    return referanslar


def parca_numarasi(parca: dict) -> int:
    """Uzun maddeler parcalara bolunmustur; parcasiz kayit 1 sayilir."""
    return int(parca["meta"].get("chunk_no") or 1)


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
            baslik_kelimeleri = arama_terimleri(meta.get("baslik", ""))
            kelimeler = arama_terimleri(f"{anahtar} {metin}") + baslik_kelimeleri * BASLIK_AGIRLIGI

            sira = len(self.parcalar)
            self.parcalar.append({"kimlik": kimlik, "metin": metin, "meta": meta, "anahtar": anahtar})
            self.uzunluklar.append(len(kelimeler))
            self.basliklar.append(baslik_kelimeleri)

            for kelime, tekrar in Counter(kelimeler).items():
                self.ters_indeks[kelime][sira] = tekrar

        toplam_uzunluk = sum(self.uzunluklar)
        self.ortalama_uzunluk = toplam_uzunluk / max(1, len(self.uzunluklar)) or 1

        # Her maddenin ilk parcasi: iliskili madde veya kanun metni eklemek icin
        self.madde_parcalari = {}
        for parca in self.parcalar:
            onceki = self.madde_parcalari.get(parca["anahtar"])
            if onceki is None or parca_numarasi(parca) < parca_numarasi(onceki):
                self.madde_parcalari[parca["anahtar"]] = parca

    def madde_parcasi(self, anahtar: str) -> dict | None:
        """Maddenin ilk parcasini dondurur; madde yoksa None."""
        return self.madde_parcalari.get(anahtar)

    def ara(self, sorgu: str, limit: int) -> list[dict]:
        """BM25 puanina gore en iyi parcalari dondurur; her maddeden yalnizca bir parca."""
        if limit <= 0:
            return []

        puanlar = defaultdict(float)
        belge_sayisi = len(self.parcalar)
        sorgu_kelimeleri = arama_terimleri(sorgu)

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
        kavram_kelimeleri = arama_terimleri(kavram)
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


def kavramin_en_iyi_maddesi(baslik_sonuclari, anlamsal_sonuclar, kelime_sonuclari) -> str | None:
    """Bir kavram icin en uygun kanun maddesi.

    Kavram bir madde basliginda geciyorsa o madde; yoksa kavramin kendi aramasinda
    en ustteki kanun maddesi (gerekce/doktrin geldiyse ait oldugu madde).
    """
    if baslik_sonuclari:
        return baslik_sonuclari[0]["anahtar"]

    birlestirici = RRFBirlestirici()
    birlestirici.ekle(anlamsal_sonuclar)
    birlestirici.ekle(kelime_sonuclari)
    for madde in birlestirici.sirala(oncelikli=set(), limit=len(birlestirici.maddeler)):
        anahtar = madde["anahtar"]
        if kaynak_kodu(anahtar) in KANUN_KAYNAKLARI:
            return anahtar
        if yorum_mu(anahtar):
            return ana_madde(anahtar)
    return None


class KaynakSecici:
    """Secilen kaynaklari kurallara gore toplar.

    - Gerekce/doktrin en fazla MAKS_YORUM_KAYNAGI tane; secilirse once kanun metni eklenir.
    - Aday listede olmayan madde (iliskili madde, kanun metni) BM25 indeksinden alinir.
    """

    def __init__(self, birlestirici: RRFBirlestirici, bm25_indeksi: BM25Indeksi | None, limit: int):
        self.adaylar = birlestirici.maddeler
        self.bm25_indeksi = bm25_indeksi
        self.limit = limit
        self.secilenler: dict[str, dict] = {}
        self.yorum_sayisi = 0

    def dolu(self) -> bool:
        return len(self.secilenler) >= self.limit

    def parca_bul(self, anahtar: str) -> dict | None:
        if anahtar in self.adaylar:
            return self.adaylar[anahtar]
        if self.bm25_indeksi:
            return self.bm25_indeksi.madde_parcasi(anahtar)
        return None

    def ekle(self, anahtar: str):
        if self.dolu() or anahtar in self.secilenler:
            return
        parca = self.parca_bul(anahtar)
        if parca is None:
            return

        if yorum_mu(anahtar):
            if self.yorum_sayisi >= MAKS_YORUM_KAYNAGI:
                return
            self.ekle(ana_madde(anahtar))
            if self.dolu():
                return
            self.yorum_sayisi += 1

        self.secilenler[anahtar] = parca

    def kanun_maddeleri(self) -> list[str]:
        return [anahtar for anahtar in self.secilenler if not yorum_mu(anahtar)]


def kaynaklari_sec(
    birlestirici: RRFBirlestirici,
    bm25_indeksi: BM25Indeksi | None,
    acik_maddeler: set[str],
    kavram_garantileri: list[str],
    limit: int,
) -> list[dict]:
    """Secim sirasi: acik madde > her kavramin en iyi maddesi > iliskili maddeler > RRF puani.

    Eski yontem yalnizca RRF puanina bakiyordu; benzer kavramlar ayni madde grubunu
    sisirince tek kavramla bulunan madde (or. santaj -> TCK 107) 9. siraya dusup kesiliyordu.
    """
    rrf_sirasi = birlestirici.sirala(oncelikli=acik_maddeler, limit=len(birlestirici.maddeler))
    secici = KaynakSecici(birlestirici, bm25_indeksi, limit)

    for madde in rrf_sirasi:
        if madde["anahtar"] in acik_maddeler:
            secici.ekle(madde["anahtar"])

    for anahtar in kavram_garantileri[:MAKS_KAVRAM_GARANTISI]:
        secici.ekle(anahtar)

    temel_maddeler = secici.kanun_maddeleri()
    if not temel_maddeler:
        temel_maddeler = [
            madde["anahtar"] for madde in rrf_sirasi
            if kaynak_kodu(madde["anahtar"]) in KANUN_KAYNAKLARI
        ][:MAKS_ILISKILI_MADDE]
        for anahtar in temel_maddeler:
            secici.ekle(anahtar)
    for anahtar in iliskili_maddeler(temel_maddeler)[:MAKS_ILISKILI_MADDE]:
        secici.ekle(anahtar)

    for madde in rrf_sirasi:
        secici.ekle(madde["anahtar"])

    return list(secici.secilenler.values())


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
    kavram_garantileri = []
    for sorgu in sorgular:
        anlamsal_sonuclar = anlamsal_ara(sorgu, embedding_modeli, koleksiyon, sorgu_basina_sonuc)
        birlestirici.ekle(anlamsal_sonuclar)

        kelime_sonuclari = []
        baslik_sonuclari = []
        if bm25_indeksi:
            kelime_sonuclari = bm25_indeksi.ara(sorgu, sorgu_basina_sonuc)
            birlestirici.ekle(kelime_sonuclari)
            if sorgu != soru:
                baslik_sonuclari = bm25_indeksi.baslik_eslesmeleri(sorgu)
                birlestirici.ekle(baslik_sonuclari)

        if sorgu != soru:
            en_iyi = kavramin_en_iyi_maddesi(baslik_sonuclari, anlamsal_sonuclar, kelime_sonuclari)
            if en_iyi:
                kavram_garantileri.append(en_iyi)

    acik_maddeler = acik_madde_referanslari(soru)
    if bm25_indeksi:
        istenen_parcalar = [
            parca for parca in bm25_indeksi.parcalar
            if parca["anahtar"] in acik_maddeler
        ]
        birlestirici.ekle(istenen_parcalar)

    secilenler = kaynaklari_sec(
        birlestirici, bm25_indeksi, acik_maddeler, kavram_garantileri, kaynak_sayisi,
    )

    referanslar = []
    bloklar = []
    metadatalar = []
    for sira, madde in enumerate(secilenler, start=1):
        referanslar.append(madde_anahtari(madde["meta"], madde["kimlik"]))
        bloklar.append(kaynak_blogu_olustur(madde, sira))
        metadatalar.append(madde["meta"])

    return referanslar, "".join(bloklar), metadatalar
