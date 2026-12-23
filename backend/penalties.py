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
MAKS_TABLO_UZUNLUGU = 2400

# Sikayet sarti suc maddesinde degil ayri bir maddede duzenlenen suclar.
# Suc maddesi bulunursa o maddenin sikayet satirlari da tabloya eklenir.
# TCK 139 kisisel veri suclarini (135, 136, 138) acikca haric tutar; 137 yalnizca
# nitelikli hal maddesidir, sikayet durumu temel suca baglidir.
SIKAYET_MADDELERI = {
    "TCK 125": "TCK 131",
    "TCK 127": "TCK 131",
    "TCK 129": "TCK 131",
    "TCK 130": "TCK 131",
    "TCK 132": "TCK 139",
    "TCK 133": "TCK 139",
    "TCK 134": "TCK 139",
}
SIKAYET_DESENI = re.compile(r"şik[âa]yet", re.IGNORECASE)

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


def madde_satirlarini_sec(satirlar: list[str]) -> list[str]:
    """Madde basina en fazla MADDE_BASINA_MAKS_SATIR satir; sikayet satirlari her zaman kalir.

    Ornek: TCK 142'de 142/4 ("sikayet aranmaz") 6. satirdir, eskiden kesiliyordu.
    Fikra sirasi korunur.
    """
    sikayet_satirlari = [satir for satir in satirlar if SIKAYET_DESENI.search(satir)]
    kalan_yer = max(0, MADDE_BASINA_MAKS_SATIR - len(sikayet_satirlari))
    diger_satirlar = [satir for satir in satirlar if satir not in sikayet_satirlari][:kalan_yer]

    secilenler = set(sikayet_satirlari + diger_satirlar)
    return [satir for satir in satirlar if satir in secilenler]


def tablo_maddeleri(referanslar: list[str]) -> list[str]:
    """Bulunan maddeler + sikayeti ayri maddede duzenlenmis suclar icin o madde (125 -> 131)."""
    maddeler = []
    for referans in referanslar:
        maddeler.append(referans)
        if referans in SIKAYET_MADDELERI:
            maddeler.append(SIKAYET_MADDELERI[referans])
    return list(dict.fromkeys(maddeler))


def sikayet_kapsami(sikayet_maddesi: str) -> str:
    """"TCK 139" -> "TCK 132, 133, 134": sikayet maddesinin gercekten kapsadigi suclar.

    Aralik ("132–138") yazilmaz; arada haric tutulan maddeler (135, 136, 138) olabilir.
    """
    numaralar = [
        suc.split(" ")[1]
        for suc, madde in SIKAYET_MADDELERI.items()
        if madde == sikayet_maddesi
    ]
    return "TCK " + ", ".join(numaralar)


def tablo_satiri_yaz(kaynak: str, referans: str, satir: str) -> str:
    """Ayri sikayet maddesinin satirina kapsam eklenir; model sikayet sartini baska suclara yaymasin."""
    sikayet_maddesi_mi = referans in SIKAYET_MADDELERI.values()
    if sikayet_maddesi_mi and SIKAYET_DESENI.search(satir) and ": " in satir:
        etiket, cumle = satir.split(": ", 1)
        return f"- {kaynak} {etiket} (yalnızca {sikayet_kapsami(referans)} için): {cumle}"
    return f"- {kaynak} {satir}"


def ceza_tablosu(referanslar: list[str], indeks: dict[str, list[str]]) -> str:
    """Bulunan maddeler icin kisa ceza tablosu; tablo bossa bos metin."""
    satirlar = []
    kullanilan_uzunluk = 0
    for referans in tablo_maddeleri(referanslar):
        kaynak = referans.split(" ", 1)[0]
        madde_satirlari = indeks.get(referans, [])
        if referans in SIKAYET_MADDELERI.values() and referans not in referanslar:
            madde_satirlari = [satir for satir in madde_satirlari if SIKAYET_DESENI.search(satir)]

        for satir in madde_satirlarini_sec(madde_satirlari):
            tablo_satiri = tablo_satiri_yaz(kaynak, referans, satir)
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

YAZIYLA_SAYI = r"(?:" + "|".join(sorted(SAYILAR, key=len, reverse=True)) + r")"
RAKAMLA_SAYI = r"\d+(?:[,.]\d+)?"
SAYI = rf"(?:{RAKAMLA_SAYI}|{YAZIYLA_SAYI})"
# Kanun bitisik ("oniki"), model ayri ("on iki") yazabilir; ikisi de taninir.
BIRLESIK_SAYI = rf"(?:{RAKAMLA_SAYI}|{YAZIYLA_SAYI}(?:\s*{YAZIYLA_SAYI})*)"
SURE = rf"{BIRLESIK_SAYI}\s+(?:yıl|ay|gün)(?:\s+{BIRLESIK_SAYI}\s+(?:yıl|ay|gün))?"
ARALIK_DESENI = re.compile(
    rf"(?<![\wçğıöşü.,])({SURE})(?:dan|den|tan|ten)\s+({SURE})(?:a|e|ya|ye)\s+kadar",
    re.IGNORECASE,
)
# "1-3 yıl" gibi rakamla yazilan araliklar (kanun metninde yok, yanitta kontrol icin)
RAKAMLI_ARALIK_DESENI = re.compile(r"(?<![\d.,/])(\d+)\s*[-–]\s*(\d+)\s+(yıl|ay)", re.IGNORECASE)

# Yalniz ust siniri olan hapis sureleri: "üç yıla kadar". Gun dahil edilmez
# ("beş bin güne kadar adli para cezası" sayi olarak cozulemiyor).
HAPIS_SURESI = rf"(?:{SAYI}\s+)+(?:yıl|ay)(?:\s+(?:{SAYI}\s+)+(?:yıl|ay))?"
TEK_SINIR_DESENI = re.compile(rf"(?<![\wçğıöşü.,])({HAPIS_SURESI})(?:a|e|ya|ye)\s+kadar", re.IGNORECASE)
DAHA_AZ_DESENI = re.compile(rf"(?<![\wçğıöşü.,])({SURE})\s+(?:veya|ve)\s+daha\s+az", re.IGNORECASE)

# "alt sınırı dört yıldan ... az olamaz" gibi kanuni alt sinirlar (158/1 son cumle, 87 vb.)
ALT_SINIR_DESENI = re.compile(rf"(?<![\wçğıöşü.,])({SURE})(?:dan|den|tan|ten)(?![\wçğıöşü])", re.IGNORECASE)
AZ_OLAMAZ_DESENI = re.compile(r"az\s+ol(?:amaz|mamak)", re.IGNORECASE)
CUMLE_AYIRICI = re.compile(r"[.;\n]")

# Kanunda bitisik yazilan sayilar: "onbeş", "oniki", "yirmibir"
BIRLESIK_SAYI_DESENI = re.compile(
    r"\b(on|yirmi|otuz|kırk|elli)(bir|iki|üç|dört|beş|altı|yedi|sekiz|dokuz)\b",
    re.IGNORECASE,
)

# Kaynakta gecen kesin oranli artirim/indirim ifadeleri ve carpanlari.
# "oranına kadar" (en fazla) gibi belirsiz oranlar bilerek alinmaz.
ORAN_IFADELERI = (
    (re.compile(r"yarı(?:sı)? oranında[^.;]{0,60}?artırılır", re.IGNORECASE), 3 / 2),
    (re.compile(r"bir katı?(?: oranında)? artırılır", re.IGNORECASE), 2),
    (re.compile(r"iki katı?(?: oranında)? artırılır", re.IGNORECASE), 3),
    (re.compile(r"üçte biri? oranında artırılır", re.IGNORECASE), 4 / 3),
    (re.compile(r"dörtte biri? oranında artırılır", re.IGNORECASE), 5 / 4),
    (re.compile(r"altıda biri? oranında artırılır", re.IGNORECASE), 7 / 6),
    (re.compile(r"yarı(?:sı)? oranında indirilir", re.IGNORECASE), 1 / 2),
    (re.compile(r"üçte biri? oranında indirilir", re.IGNORECASE), 2 / 3),
)
ORAN_TOLERANSI = 0.02
MIN_TOLERANS_GUN = 3


def gune_cevir(sure: str) -> int:
    """"bir yıl altı ay" -> 540, "1,5 yıl" -> 540 (yil 360, ay 30 gun sayilir)."""
    toplam_gun = 0
    sayi = 0
    for kelime in re.findall(rf"{SAYI}|yıl|ay|gün", sure.lower()):
        if kelime in BIRIM_GUN:
            toplam_gun += (sayi or 1) * BIRIM_GUN[kelime]
            sayi = 0
        elif kelime[0].isdigit():
            sayi += float(kelime.replace(",", "."))
        else:
            sayi += SAYILAR[kelime]
    return round(toplam_gun)


def metni_duzelt(metin: str) -> str:
    """Bolunmez boslugu duzeltir; cumle basindaki "İki yıl" da eslessin diye İ/I kucultulur.

    Kanundaki bitisik sayilar ayrilir: "onbeş yıla" -> "on beş yıla" (35/2, 149/1).
    """
    metin = metin.replace(chr(0xA0), " ").replace("İ", "i").replace("I", "ı")
    return BIRLESIK_SAYI_DESENI.sub(r"\1 \2", metin)


def araliklari_bul(metin: str) -> list[tuple[str, tuple[int, int]]]:
    """Metindeki ceza araliklari: [("üç aydan iki yıla kadar", (90, 720)), ("1-3 yıl", (360, 1080))]"""
    metin = metni_duzelt(metin)

    araliklar = []
    for eslesme in ARALIK_DESENI.finditer(metin):
        alt_sinir = gune_cevir(eslesme.group(1))
        ust_sinir = gune_cevir(eslesme.group(2))
        araliklar.append((eslesme.group(0), (alt_sinir, ust_sinir)))

    for eslesme in RAKAMLI_ARALIK_DESENI.finditer(metin):
        birim = BIRIM_GUN[eslesme.group(3).lower()]
        alt_sinir = int(eslesme.group(1)) * birim
        ust_sinir = int(eslesme.group(2)) * birim
        araliklar.append((eslesme.group(0), (alt_sinir, ust_sinir)))
    return araliklar


def tek_sinirlari_bul(metin: str) -> list[tuple[str, int]]:
    """Yalniz ust siniri olan sureler: [("üç yıla kadar", 1080)]. Araligin ust ucu sayilmaz."""
    metin = metni_duzelt(metin)
    aralik_bolgeleri = [eslesme.span() for eslesme in ARALIK_DESENI.finditer(metin)]

    sinirlar = []
    for eslesme in TEK_SINIR_DESENI.finditer(metin):
        araligin_parcasi = any(bas <= eslesme.start() < son for bas, son in aralik_bolgeleri)
        if not araligin_parcasi:
            sinirlar.append((eslesme.group(0), gune_cevir(eslesme.group(1))))
    return sinirlar


def ust_sinirlari_bul(metin: str) -> set[int]:
    """Kaynaktaki tum ust sinirlar: araliklarin ust ucu, "üç yıla kadar", "iki yıl veya daha az"."""
    metin = metni_duzelt(metin)
    ust_sinirlar = {ust for _, (_, ust) in araliklari_bul(metin)}
    ust_sinirlar |= {deger for _, deger in tek_sinirlari_bul(metin)}
    ust_sinirlar |= {gune_cevir(eslesme.group(1)) for eslesme in DAHA_AZ_DESENI.finditer(metin)}
    return ust_sinirlar


def kanuni_alt_sinirlari_bul(metin: str) -> set[int]:
    """"... az olamaz" iceren cumlelerdeki alt sinirlar: "alt sınırı dört yıldan ... az olamaz" -> {1440}"""
    alt_sinirlar = set()
    for cumle in CUMLE_AYIRICI.split(metni_duzelt(metin)):
        if AZ_OLAMAZ_DESENI.search(cumle):
            alt_sinirlar |= {gune_cevir(eslesme.group(1)) for eslesme in ALT_SINIR_DESENI.finditer(cumle)}
    return alt_sinirlar


def oranlari_bul(metin: str) -> set[float]:
    """Kaynakta gecen kesin oranli degisiklikler: "yarı oranında artırılır" -> {1.5}"""
    metin = metni_duzelt(metin)
    return {carpan for desen, carpan in ORAN_IFADELERI if desen.search(metin)}


def yakin_mi(deger: float, hedef: float) -> bool:
    """Gun hesabindaki yuvarlama farklarina tolerans: en az MIN_TOLERANS_GUN gun."""
    return abs(deger - hedef) <= max(MIN_TOLERANS_GUN, hedef * ORAN_TOLERANSI)


def oranla_turetilmis_mi(aralik: tuple[int, int], kaynaktaki_araliklar: set, carpanlar: set[float]) -> bool:
    """Aralik, kaynaktaki bir araligin kaynakta gecen bir oranla carpimi mi?

    Ornek: 89/1 "dört aydan iki yıla" + 89/2 "yarı oranında artırılır" -> "6 aydan 3 yıla".
    """
    alt, ust = aralik
    for kaynak_alt, kaynak_ust in kaynaktaki_araliklar:
        for carpan in carpanlar:
            if yakin_mi(alt, kaynak_alt * carpan) and yakin_mi(ust, kaynak_ust * carpan):
                return True
    return False


def kaynaksiz_araliklar(yanit: str, kaynaklar: str) -> list[str]:
    """Yanitta gecen ama kaynak metinlerde karsiligi olmayan araliklar ve ust sinirlar.

    Kaynakli sayilan turetmeler:
    - kanuni alt sinirdan: "dört yıldan az olamaz" + "on yıla kadar" -> "4 yıldan 10 yıla kadar"
    - kaynakta gecen kesin bir oranla: 252/1 "dört yıldan oniki yıla" + 252/4 "yarı oranında
      indirilir" -> "2 yıldan 6 yıla kadar"
    """
    kaynaktaki_araliklar = {deger for _, deger in araliklari_bul(kaynaklar)}
    ust_sinirlar = ust_sinirlari_bul(kaynaklar)
    alt_sinirlar = kanuni_alt_sinirlari_bul(kaynaklar)
    carpanlar = oranlari_bul(kaynaklar)

    eksikler = []
    for ifade, (alt, ust) in araliklari_bul(yanit):
        alt_sinirdan = alt in alt_sinirlar and ust in ust_sinirlar
        orandan = oranla_turetilmis_mi((alt, ust), kaynaktaki_araliklar, carpanlar)
        kaynakli = (alt, ust) in kaynaktaki_araliklar or alt_sinirdan or orandan
        if not kaynakli and ifade not in eksikler:
            eksikler.append(ifade)

    for ifade, ust in tek_sinirlari_bul(yanit):
        orandan = any(yakin_mi(ust, sinir * carpan) for sinir in ust_sinirlar for carpan in carpanlar)
        if ust not in ust_sinirlar and not orandan and ifade not in eksikler:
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
