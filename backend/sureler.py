"""Ceza muhakemesi surelerinin hesabi (stdlib).

Kurallar: CMK 39 (gun/hafta/ay hesabi ve tatil), CMK 331/4 (adli tatil),
7201 s. Tebligat Kanunu 7/a (e-Tebligat: besinci gunun sonu).

Ilke: Uygulamasi tartismali noktalarda ERKEN tarih verilir ve uyari eklenir.
"""

from __future__ import annotations

import calendar
from datetime import date, timedelta

E_TEBLIGAT_GUNU = 5
ADLI_TATIL_UZATMA_GUNU = 3

GUNLER = ("Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma", "Cumartesi", "Pazar")

# 2429 sayili Kanun: her yil ayni gune gelen resmi tatiller
SABIT_TATILLER = {
    (1, 1): "Yılbaşı",
    (4, 23): "Ulusal Egemenlik ve Çocuk Bayramı",
    (5, 1): "Emek ve Dayanışma Günü",
    (5, 19): "Atatürk'ü Anma, Gençlik ve Spor Bayramı",
    (7, 15): "Demokrasi ve Millî Birlik Günü",
    (8, 30): "Zafer Bayramı",
    (10, 29): "Cumhuriyet Bayramı",
}
# Dini bayramlarin ilk gunu ve suresi. Yeni yil eklemek icin bu tabloyu guncelleyin.
DINI_BAYRAMLAR = {
    2026: ((date(2026, 3, 20), 3, "Ramazan Bayramı"), (date(2026, 5, 27), 4, "Kurban Bayramı")),
    2027: ((date(2027, 3, 9), 3, "Ramazan Bayramı"), (date(2027, 5, 16), 4, "Kurban Bayramı")),
}

# "ifade" alani, surenin veri setindeki kanun metninde aynen gectigini test etmek icindir.
SURE_TURLERI = {
    "istinaf": {
        "ad": "İstinaf başvurusu",
        "baslangic": "Gerekçeli kararın tebliği",
        "dayanak": ("CMK", 273, 1),
        "miktar": 2,
        "birim": "hafta",
        "ifade": "iki hafta",
        "adli_tatil": True,
    },
    "istinaf_cevap": {
        "ad": "İstinaf dilekçesine cevap",
        "baslangic": "İstinaf dilekçesinin tebliği",
        "dayanak": ("CMK", 277, 1),
        "miktar": 2,
        "birim": "hafta",
        "ifade": "iki hafta",
        "adli_tatil": True,
    },
    "temyiz": {
        "ad": "Temyiz başvurusu",
        "baslangic": "Gerekçeli kararın tebliği",
        "dayanak": ("CMK", 291, 1),
        "miktar": 2,
        "birim": "hafta",
        "ifade": "iki hafta",
        "adli_tatil": True,
    },
    "temyiz_cevap": {
        "ad": "Temyiz dilekçesine cevap",
        "baslangic": "Temyiz dilekçesinin tebliği",
        "dayanak": ("CMK", 297, 1),
        "miktar": 2,
        "birim": "hafta",
        "ifade": "iki hafta",
        "adli_tatil": True,
    },
    "teblignameye_cevap": {
        "ad": "Tebliğnameye cevap",
        "baslangic": "Tebliğnamenin tebliği",
        "dayanak": ("CMK", 297, 3),
        "miktar": 2,
        "birim": "hafta",
        "ifade": "iki hafta",
        "adli_tatil": True,
    },
    "itiraz": {
        "ad": "Hâkim veya mahkeme kararına itiraz",
        "baslangic": "Kararın öğrenilmesi (tebliğ veya tefhim)",
        "dayanak": ("CMK", 268, 1),
        "miktar": 2,
        "birim": "hafta",
        "ifade": "iki hafta",
        "adli_tatil": False,
    },
    "kyok_itiraz": {
        "ad": "Kovuşturmaya yer olmadığı kararına itiraz",
        "baslangic": "KYOK kararının tebliği",
        "dayanak": ("CMK", 173, 1),
        "miktar": 2,
        "birim": "hafta",
        "ifade": "iki hafta",
        "adli_tatil": False,
    },
    "basit_yargilama_savunma": {
        "ad": "Basit yargılamada beyan ve savunma",
        "baslangic": "İddianamenin tebliği",
        "dayanak": ("CMK", 251, 2),
        "miktar": 2,
        "birim": "hafta",
        "ifade": "iki hafta",
        "adli_tatil": False,
    },
    "uzlasma_cevap": {
        "ad": "Uzlaşma teklifine cevap",
        "baslangic": "Uzlaşma teklifinin yapılması",
        "dayanak": ("CMK", 253, 4),
        "miktar": 7,
        "birim": "gun",
        "ifade": "yedi gün",
        "adli_tatil": False,
    },
    "onodeme": {
        "ad": "Önödeme",
        "baslangic": "Önödeme tebliği",
        "dayanak": ("TCK", 75, 1),
        "miktar": 10,
        "birim": "gun",
        "ifade": "on gün",
        "adli_tatil": False,
    },
    "eski_hale_getirme": {
        "ad": "Eski hâle getirme",
        "baslangic": "Engelin kalkması",
        "dayanak": ("CMK", 41, 1),
        "miktar": 2,
        "birim": "hafta",
        "ifade": "iki hafta",
        "adli_tatil": False,
        "tebligat": False,
    },
    "sikayet": {
        "ad": "Şikâyet hakkı",
        "baslangic": "Fiilin ve failin öğrenilmesi",
        "dayanak": ("TCK", 73, 1),
        "miktar": 6,
        "birim": "ay",
        "ifade": "altı ay",
        "adli_tatil": False,
        "tebligat": False,
        "tatilde_uzar": False,
        "not": "Hakarette süre, fiilin gerçekleştiği tarihten itibaren iki yılı geçemez (TCK 73/2).",
    },
}

BIRIM_ADLARI = {"gun": "gün", "hafta": "hafta", "ay": "ay"}


def tarih_yaz(tarih: date) -> str:
    return f"{tarih:%d.%m.%Y} {GUNLER[tarih.weekday()]}"


def tatil_adi(tarih: date) -> str:
    """Tarih tam gun tatilse adini, degilse bos metin dondurur."""
    if (tarih.month, tarih.day) in SABIT_TATILLER:
        return SABIT_TATILLER[(tarih.month, tarih.day)]
    for ilk_gun, sure, ad in DINI_BAYRAMLAR.get(tarih.year, ()):
        if ilk_gun <= tarih < ilk_gun + timedelta(days=sure):
            return ad
    if tarih.weekday() >= 5:
        return "Hafta sonu"
    return ""


def arife_mi(tarih: date) -> bool:
    """Ogleden sonrasi tatil olan gunler."""
    if (tarih.month, tarih.day) == (10, 28):
        return True
    ertesi_gun = tarih + timedelta(days=1)
    return any(ilk_gun == ertesi_gun for ilk_gun, _, _ in DINI_BAYRAMLAR.get(tarih.year, ()))


def ay_ekle(tarih: date, ay: int) -> date:
    """CMK 39/3: son ayda ayni gun yoksa ayin son gunu."""
    sira = tarih.month - 1 + ay
    yil = tarih.year + sira // 12
    yeni_ay = sira % 12 + 1
    ayin_son_gunu = calendar.monthrange(yil, yeni_ay)[1]
    return date(yil, yeni_ay, min(tarih.day, ayin_son_gunu))


def sureyi_ekle(baslangic: date, miktar: int, birim: str) -> date:
    if birim == "gun":
        return baslangic + timedelta(days=miktar)
    if birim == "hafta":
        return baslangic + timedelta(weeks=miktar)
    return ay_ekle(baslangic, miktar)


def adli_tatilde_mi(tarih: date) -> bool:
    return date(tarih.year, 7, 20) <= tarih <= date(tarih.year, 8, 31)


def sure_turleri_listesi() -> list[dict]:
    liste = []
    for kod, tur in SURE_TURLERI.items():
        kaynak, madde, fikra = tur["dayanak"]
        liste.append({
            "kod": kod,
            "ad": tur["ad"],
            "baslangic": tur["baslangic"],
            "dayanak": {"kaynak": kaynak, "no": madde, "fikra": fikra},
            "sure": f"{tur['miktar']} {BIRIM_ADLARI[tur['birim']]}",
            "tebligat": tur.get("tebligat", True),
            "adli_tatil": tur["adli_tatil"],
            "not": tur.get("not", ""),
        })
    return liste


def sure_hesapla(kod: str, baslangic: date, e_tebligat: bool = False, tutuklu: bool = False) -> dict:
    """Son gunu ve hesabin adimlarini dondurur. Bilinmeyen tur icin KeyError."""
    tur = SURE_TURLERI[kod]
    kaynak, madde, fikra = tur["dayanak"]
    adimlar = []
    uyarilar = []

    if e_tebligat and tur.get("tebligat", True):
        ulasma = baslangic
        baslangic = ulasma + timedelta(days=E_TEBLIGAT_GUNU)
        adimlar.append(
            f"e-Tebligat {tarih_yaz(ulasma)} günü ulaştı; beşinci günün sonunda, "
            f"{tarih_yaz(baslangic)} günü yapılmış sayılır (7201 s. K. m. 7/a)."
        )
    else:
        adimlar.append(f"Başlangıç: {tur['baslangic']}, {tarih_yaz(baslangic)}.")

    son_gun = sureyi_ekle(baslangic, tur["miktar"], tur["birim"])
    adimlar.append(
        f"{tur['miktar']} {BIRIM_ADLARI[tur['birim']]} eklendi: {tarih_yaz(son_gun)} "
        f"({kaynak} {madde}/{fikra})."
    )

    if adli_tatilde_mi(son_gun):
        if tur["adli_tatil"] and not tutuklu:
            son_gun = date(son_gun.year, 8, 31) + timedelta(days=ADLI_TATIL_UZATMA_GUNU)
            adimlar.append(f"Son gün adli tatile rastladı; süre {tarih_yaz(son_gun)} gününe uzadı (CMK 331/4).")
        else:
            uyarilar.append(
                "Son gün adli tatile rastlıyor, ancak uzama uygulanmadı. Tutuklu işlerde ve adli tatilde "
                "görülebilen işlerde sürenin uzayıp uzamadığı tartışmalıdır; erken tarihi esas alın."
            )

    if tur.get("tatilde_uzar", True):
        while tatil_adi(son_gun):
            tatil = tatil_adi(son_gun)
            son_gun += timedelta(days=1)
            adimlar.append(f"Son gün tatile rastladı ({tatil}); {tarih_yaz(son_gun)} gününe geçildi (CMK 39/4).")
    elif tatil_adi(son_gun):
        uyarilar.append(
            f"Son gün tatile rastlıyor ({tatil_adi(son_gun)}). Hak düşürücü süre olduğu için uzama "
            "varsayılmadı; işlemi önceki iş gününe kadar tamamlayın."
        )

    if arife_mi(son_gun):
        uyarilar.append("Son gün arife: öğleden sonra tatildir. Yarım gün için uzama varsayılmadı.")
    if son_gun.year not in DINI_BAYRAMLAR:
        uyarilar.append(f"{son_gun.year} yılı için dini bayram tarihleri tanımlı değil; takvimi ayrıca kontrol edin.")
    if tur.get("not"):
        uyarilar.append(tur["not"])

    return {
        "kod": kod,
        "ad": tur["ad"],
        "dayanak": {"kaynak": kaynak, "no": madde, "fikra": fikra},
        "baslangic": baslangic.isoformat(),
        "son_gun": son_gun.isoformat(),
        "adimlar": adimlar,
        "uyarilar": uyarilar,
    }
