"""Ceza tablosu ve ceza araligi kontrolu (yalnizca standart kutuphane).

1) Kanun metinlerinden fikra bazinda ceza ve sikayet cumlelerini cikarir.
   Bu tablo mutalaa istegine eklenir; model araligi ezberden yazmak yerine
   kaynaktan alir ve hafif/nitelikli halleri (or. TCK 86/2) ayri gorur.
2) Yanittaki "X'den Y'ye kadar" araliklarini gun sayisina cevirip kaynak
   metinlerdeki araliklarla karsilastirir; kaynakta olmayanlari isaretler.
"""

from __future__ import annotations

import re

CEZA_KAYNAKLARI = ("TCK",)
MAKS_CUMLE_UZUNLUGU = 170
MADDE_BASINA_MAKS_SATIR = 5
MAKS_TABLO_UZUNLUGU = 1800

CEZA_KELIMELERI = re.compile(
    r"hapis|adl[îi] para|artırılır|indirilir|şik[âa]yet|cezalandırılır|hükmolunur|ceza verilmez",
    re.IGNORECASE,
)
DEGISIKLIK_NOTU = re.compile(r"\((?:Ek|Değişik|Mülga|İptal)[^)]*\)", re.IGNORECASE)
CIKARILMIS_IBARE = re.compile(r"\(\.\.\.\)\s*\d{0,3}")
DIPNOT_NUMARASI = re.compile(r"(?<=[a-zçğıöşü,.;)])\d{1,3}(?=\s|$)")
FIKRA_NUMARASI = re.compile(r"(?:^|\n|\s)\((\d{1,2})\)\s")
CUMLE_SONU = re.compile(r"(?<=[.;])\s+(?=[A-ZÇĞİÖŞÜ(])")


def metni_temizle(metin: str) -> str:
    """Degisiklik notlarini, "(...)" ibarelerini ve dipnot numaralarini siler."""
    metin = DEGISIKLIK_NOTU.sub("", metin)
    metin = CIKARILMIS_IBARE.sub("", metin)
    metin = DIPNOT_NUMARASI.sub("", metin)
    metin = re.sub(r"\s+", " ", metin)
    return metin.strip()


def kanun_metni(belge: str) -> str:
    """Belgenin basindaki "Madde X / Baslik / Konu" satirlarini atar."""
    parcalar = belge.split("\n\n", 1)
    if len(parcalar) == 2:
        ust_bilgi = parcalar[0]
        if ust_bilgi.count("\n") <= 3 and "Madde" in ust_bilgi:
            return parcalar[1]
    return belge


def fikralara_ayir(metin: str) -> list[tuple[str, str]]:
    """Metni "(1) ... (2) ..." fikralarina ayirir: [("1", metin), ("2", metin)]."""
    eslesmeler = list(FIKRA_NUMARASI.finditer(metin))
    if not eslesmeler:
        return [("", metin)]

    fikralar = []
    for sira, eslesme in enumerate(eslesmeler):
        if sira + 1 < len(eslesmeler):
            bitis = eslesmeler[sira + 1].start()
        else:
            bitis = len(metin)
        fikralar.append((eslesme.group(1), metin[eslesme.end():bitis]))
    return fikralar


def ceza_cumleleri(fikra_metni: str) -> list[str]:
    """Fikradaki ceza veya sikayet iceren cumleleri dondurur."""
    cumleler = CUMLE_SONU.split(metni_temizle(fikra_metni))

    secilenler = []
    for cumle in cumleler:
        if not CEZA_KELIMELERI.search(cumle):
            continue
        if len(cumle) > MAKS_CUMLE_UZUNLUGU:
            son_kisim = cumle[-MAKS_CUMLE_UZUNLUGU:]
            cumle = "…" + son_kisim.split(" ", 1)[-1]
        secilenler.append(cumle)
    return secilenler


def ceza_indeksi_olustur(kayitlar: dict) -> dict[str, list[str]]:
    """ChromaDB kayitlarindan {"TCK 86": ["86/1: ...", "86/2: ..."]} indeksi kurar.

    Parcalanmis maddeler sirayla birlestirilir; tekrar eden cumleler elenir.
    """
    madde_parcalari: dict[str, list[tuple[int, str]]] = {}
    for belge, meta in zip(kayitlar.get("documents", []), kayitlar.get("metadatas", [])):
        meta = meta or {}
        kaynak = meta.get("kaynak_kodu") or "TCK"
        numara = str(meta.get("birim_no") or meta.get("madde_no") or "")

        if kaynak not in CEZA_KAYNAKLARI:
            continue
        if not numara or meta.get("mulga") or not belge:
            continue

        parca_no = int(meta.get("chunk_no") or 1)
        madde_parcalari.setdefault(f"{kaynak} {numara}", []).append((parca_no, belge))

    indeks: dict[str, list[str]] = {}
    for anahtar, parcalar in madde_parcalari.items():
        numara = anahtar.split(" ", 1)[1]

        metinler = []
        for sira, (_, belge) in enumerate(sorted(parcalar)):
            metinler.append(kanun_metni(belge) if sira == 0 else belge)
        tam_metin = " ".join(metinler)

        satirlar = []
        gorulen_cumleler = set()
        for fikra_no, fikra_metni in fikralara_ayir(tam_metin):
            for cumle in ceza_cumleleri(fikra_metni):
                if cumle in gorulen_cumleler:
                    continue
                gorulen_cumleler.add(cumle)
                etiket = f"{numara}/{fikra_no}" if fikra_no else numara
                satirlar.append(f"{etiket}: {cumle}")

        if satirlar:
            indeks[anahtar] = satirlar
    return indeks


def ceza_tablosu(referanslar: list[str], indeks: dict[str, list[str]]) -> str:
    """Bulunan maddeler icin kisa ceza tablosu; tablo bossa bos metin."""
    satirlar = []
    kullanilan_uzunluk = 0
    for referans in dict.fromkeys(referanslar):
        kaynak = referans.split(" ", 1)[0]
        for satir in indeks.get(referans, [])[:MADDE_BASINA_MAKS_SATIR]:
            tablo_satiri = f"- {kaynak} {satir}"
            if kullanilan_uzunluk + len(tablo_satiri) > MAKS_TABLO_UZUNLUGU:
                continue
            satirlar.append(tablo_satiri)
            kullanilan_uzunluk += len(tablo_satiri)

    if not satirlar:
        return ""

    baslik = "--- CEZA VE ŞİKÂYET TABLOSU (kanun metninden, fıkra bazında) ---"
    return baslik + "\n" + "\n".join(satirlar) + "\n\n"


SAYILAR = {
    "bir": 1, "iki": 2, "üç": 3, "dört": 4, "beş": 5, "altı": 6, "yedi": 7, "sekiz": 8,
    "dokuz": 9, "on": 10, "yirmi": 20, "otuz": 30, "kırk": 40, "elli": 50,
}
BIRIM_GUN = {"yıl": 360, "ay": 30, "gün": 1}

SAYI = r"(?:\d+|" + "|".join(sorted(SAYILAR, key=len, reverse=True)) + r")"
# Kanun bitisik ("oniki"), model ayri ("on iki") yazabilir; ikisi de taninir.
BIRLESIK_SAYI = rf"{SAYI}(?:\s*{SAYI})*"
SURE = rf"{BIRLESIK_SAYI}\s+(?:yıl|ay|gün)(?:\s+{BIRLESIK_SAYI}\s+(?:yıl|ay|gün))?"
ARALIK_DESENI = re.compile(
    rf"(?<![\wçğıöşü])({SURE})(?:dan|den|tan|ten)\s+({SURE})(?:a|e|ya|ye)\s+kadar",
    re.IGNORECASE,
)


def gune_cevir(sure: str) -> int:
    """"bir yıl altı ay" -> 540 (yil 360, ay 30 gun sayilir)."""
    toplam_gun = 0
    sayi = 0
    for kelime in re.findall(rf"{SAYI}|yıl|ay|gün", sure.lower()):
        if kelime in BIRIM_GUN:
            toplam_gun += (sayi or 1) * BIRIM_GUN[kelime]
            sayi = 0
        elif kelime.isdigit():
            sayi += int(kelime)
        else:
            sayi += SAYILAR[kelime]
    return toplam_gun


def araliklari_bul(metin: str) -> list[tuple[str, tuple[int, int]]]:
    """Metindeki ceza araliklari: [("üç aydan iki yıla kadar", (90, 720)), ...]"""
    metin = metin.replace(" ", " ")

    araliklar = []
    for eslesme in ARALIK_DESENI.finditer(metin):
        alt_sinir = gune_cevir(eslesme.group(1))
        ust_sinir = gune_cevir(eslesme.group(2))
        araliklar.append((eslesme.group(0), (alt_sinir, ust_sinir)))
    return araliklar


def kaynaksiz_araliklar(yanit: str, kaynaklar: str) -> list[str]:
    """Yanitta gecen ama kaynak metinlerde karsiligi olmayan araliklar."""
    kaynaktaki_araliklar = {deger for _, deger in araliklari_bul(kaynaklar)}

    eksikler = []
    for ifade, deger in araliklari_bul(yanit):
        if deger not in kaynaktaki_araliklar and ifade not in eksikler:
            eksikler.append(ifade)
    return eksikler


def aralik_uyarisi(eksikler: list[str]) -> str:
    """Kaynaksiz araliklar icin yanitin sonuna eklenecek uyari metni."""
    if not eksikler:
        return ""

    liste = "; ".join(f"“{ifade}”" for ifade in eksikler[:5])
    return (
        "\n\n> ⚠️ Otomatik kontrol: Şu ceza aralıkları verilen kaynak metinlerde bulunamadı: "
        f"{liste}. Bu aralıkları ilgili kanun maddesinin güncel metninden doğrulayın."
    )
