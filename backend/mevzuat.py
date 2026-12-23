"""Mevzuat deposu: madde metni, gerekce, doktrin ve guncellik bilgisi (stdlib).

Arama icin ChromaDB kullanilir; bu depo ise panelde maddenin TAMAMINI gostermek
icin data/rag altindaki JSON dosyalarini RAM'de tutar.
"""

from __future__ import annotations

import json
import os
import re

KANUNLAR = ("TCK", "CMK", "CGTIK")
KAYNAK_SIRASI = ("TCK", "CMK", "CGTIK", "TCK_GEREKCE", "TCK_DOKTRIN")
GEREKCE = "TCK_GEREKCE"
DOKTRIN = "TCK_DOKTRIN"

BASLIK_ONEKI = re.compile(r"^Madde\s+\d+\s*[-–—]\s*", re.IGNORECASE)
BASLIK_SONEKI = re.compile(r"\s*\((?:Gerekce|Doktrin ve Yargitay Kararlari)\)\s*$", re.IGNORECASE)
BASLIK_DIPNOTU = re.compile(r"(?<=[^\W\d])\d+(?:\s+\d+)*$")

# CMK metni PDF'ten geldigi icin dipnotlar fikralarin arasina karismis durumda.
# Silmek yerine isaretliyoruz; panel bu bolumleri soluk gosterir.
DIPNOT = re.compile(
    r"(?:(?<=\s)|^)\d{1,3}\s+"
    r"(?=\d{1,2}/\d{1,2}/\d{4}\s+tarihli|Bu\s+(?:madde|fıkra|bent)|Anayasa\s+Mahkemesinin)"
    r".*?(?:değiştirilmiştir|eklenmiştir|iptal\s+edilmiştir|çıkarılmıştır|kanunlaşmıştır"
    r"|ettirilmiştir|kaldırılmıştır|bakınız)\.?"
    r"(?:\s*Bu\s+Karar.*?yürürlüğe\s+girer\.)?",
    re.DOTALL,
)
SONRAKI_BASLIK = re.compile(
    r"\s(?:BİRİNCİ|İKİNCİ|ÜÇÜNCÜ|DÖRDÜNCÜ|BEŞİNCİ|ALTINCI|YEDİNCİ|SEKİZİNCİ|DOKUZUNCU|ONUNCU)"
    r"\s+(?:KISIM|BÖLÜM|KİTAP)\b.*$",
    re.DOTALL,
)


def basligi_temizle(baslik: str) -> str:
    """"Madde 173 - Savcının kararına itiraz6768" -> "Savcının kararına itiraz"."""
    baslik = BASLIK_ONEKI.sub("", (baslik or "").strip())
    baslik = BASLIK_SONEKI.sub("", baslik)
    baslik = BASLIK_DIPNOTU.sub("", baslik).strip()
    if baslik[:1].islower():
        baslik = baslik[0].replace("i", "İ").upper() + baslik[1:]
    return baslik


def bolumlere_ayir(metin: str) -> list[dict]:
    """Metni kanun metni ve dipnot parcalarina ayirir; hicbir karakter silinmez."""
    bolumler = []

    def ekle(tur: str, parca: str):
        if parca.strip():
            bolumler.append({"tur": tur, "metin": parca.strip()})

    son_baslik = SONRAKI_BASLIK.search(metin)
    govde = metin[:son_baslik.start()] if son_baslik else metin

    konum = 0
    for eslesme in DIPNOT.finditer(govde):
        ekle("metin", govde[konum:eslesme.start()])
        ekle("dipnot", eslesme.group(0))
        konum = eslesme.end()
    ekle("metin", govde[konum:])

    if son_baslik:
        ekle("dipnot", son_baslik.group(0))
    return bolumler


def kaynak_kodu(kayit: dict) -> str:
    """Eski TCK semasinda kaynak_kodu alani yoktur."""
    return str(kayit.get("kaynak_kodu") or "TCK")


def kaydi_donustur(kayit: dict) -> dict:
    """Iki farkli veri semasini tek bicime getirir."""
    fikralar = []
    for fikra in kayit.get("fikralar") or []:
        metin = str(fikra.get("metin") or "").lstrip(") ").strip()
        if metin:
            fikralar.append({"no": int(fikra["no"]), "metin": metin})

    degisiklikler = []
    for degisiklik in kayit.get("degisiklikler") or []:
        if isinstance(degisiklik, str):
            degisiklikler.append(degisiklik)

    return {
        "kaynak": kaynak_kodu(kayit),
        "no": int(kayit.get("birim_no") or kayit.get("madde_no")),
        "baslik": basligi_temizle(kayit.get("baslik")),
        "metin": str(kayit.get("metin") or "").strip(),
        "fikralar": fikralar,
        "kitap": kayit.get("kitap") or "",
        "kisim": kayit.get("kisim") or "",
        "bolum": kayit.get("bolum") or "",
        "degisiklikler": degisiklikler,
        "mulga": bool(kayit.get("mulga")),
        "mulga_aciklama": kayit.get("mulga_aciklama") or "",
    }


class MevzuatDeposu:
    """Butun maddeleri (kaynak, numara) anahtariyla tutar."""

    def __init__(self, kayitlar: list[dict], durum: dict | None = None):
        self.durum = durum or {}
        self.maddeler: dict[tuple[str, int], dict] = {}
        for kayit in kayitlar:
            madde = kaydi_donustur(kayit)
            madde["baslik"] = self.duzeltilmis_baslik(madde)
            self.maddeler[(madde["kaynak"], madde["no"])] = madde

        self.numaralar: dict[str, list[int]] = {}
        for kaynak, numara in sorted(self.maddeler):
            self.numaralar.setdefault(kaynak, []).append(numara)

        self.degisiklikler: dict[tuple[str, int], list[dict]] = {}
        for degisiklik in self.durum.get("sonraki_degisiklikler", []):
            anahtar = (degisiklik["kaynak"], degisiklik["madde"])
            self.degisiklikler.setdefault(anahtar, []).append(degisiklik)

    @classmethod
    def dosyalardan(cls, veri_yollari: list[str], durum_yolu: str) -> MevzuatDeposu:
        kayitlar = []
        for yol in veri_yollari:
            if not os.path.isfile(yol):
                print(f"UYARI: Mevzuat dosyası bulunamadı: {yol}")
                continue
            with open(yol, "r", encoding="utf-8") as dosya:
                kayitlar.extend(json.load(dosya))

        durum = {}
        if os.path.isfile(durum_yolu):
            with open(durum_yolu, "r", encoding="utf-8") as dosya:
                durum = json.load(dosya)
        return cls(kayitlar, durum)

    def duzeltilmis_baslik(self, madde: dict) -> str:
        """PDF aktariminda bozulan basliklar icin resmi metinden alinan duzeltmeler."""
        kanun = "TCK" if madde["kaynak"] in (GEREKCE, DOKTRIN) else madde["kaynak"]
        duzeltmeler = self.durum.get("baslik_duzeltmeleri", {})
        return duzeltmeler.get(f"{kanun} {madde['no']}", madde["baslik"])

    def getir(self, kaynak: str, numara: int) -> dict | None:
        return self.maddeler.get((kaynak, numara))

    def aralikta_mi(self, kaynak: str, numara: int) -> bool:
        """Numara kanunun madde araliginda mi? (Veride eksik madde olabilir.)"""
        numaralar = self.numaralar.get(kaynak)
        return bool(numaralar) and 1 <= numara <= numaralar[-1]

    def fikra_var_mi(self, madde: dict, fikra: int) -> bool:
        if not madde["fikralar"]:
            return fikra == 1
        return fikra in {kayit["no"] for kayit in madde["fikralar"]}

    def degisiklik_uyarilari(self, kaynak: str, numara: int) -> list[dict]:
        return self.degisiklikler.get((kaynak, numara), [])

    def kaynak_uyarisi(self, kaynak: str) -> str:
        return self.durum.get("kaynaklar", {}).get(kaynak, {}).get("uyari", "")

    def guncellik_uyarilari(self, referanslar: list[str]) -> list[dict]:
        """["TCK 158", ...] icinden veri tarihinden sonra degisenler."""
        uyarilar = []
        for referans in dict.fromkeys(referanslar):
            kaynak, _, numara = referans.partition(" ")
            if not numara.isdigit():
                continue
            for degisiklik in self.degisiklik_uyarilari(kaynak, int(numara)):
                uyarilar.append({"referans": referans, **degisiklik})
        return uyarilar

    def kaynak_listesi(self) -> list[dict]:
        kaynaklar = []
        for kod in KAYNAK_SIRASI:
            if kod not in self.numaralar:
                continue
            bilgi = self.durum.get("kaynaklar", {}).get(kod, {})
            kaynaklar.append({
                "kod": kod,
                "ad": bilgi.get("ad", kod),
                "kisa_ad": bilgi.get("kisa_ad", kod),
                "tur": bilgi.get("tur", ""),
                "sayi": bilgi.get("sayi", ""),
                "resmi_adres": bilgi.get("resmi_adres", ""),
                "uyari": bilgi.get("uyari", ""),
                "madde_sayisi": len(self.numaralar[kod]),
            })
        return kaynaklar

    def icindekiler(self, kaynak: str) -> list[dict]:
        liste = []
        for numara in self.numaralar.get(kaynak, []):
            madde = self.maddeler[(kaynak, numara)]
            liste.append({
                "no": numara,
                "baslik": madde["baslik"],
                "kitap": madde["kitap"],
                "kisim": madde["kisim"],
                "bolum": madde["bolum"],
                "mulga": madde["mulga"],
                "degisti": bool(self.degisiklik_uyarilari(kaynak, numara)),
            })
        return liste

    def ayrinti(self, kaynak: str, numara: int) -> dict | None:
        """Panelin madde sayfasi icin metin, gerekce, doktrin ve komsu maddeler."""
        madde = self.getir(kaynak, numara)
        if madde is None:
            return None

        fikralar = []
        for fikra in madde["fikralar"]:
            fikralar.append({"no": fikra["no"], "bolumler": bolumlere_ayir(fikra["metin"])})

        numaralar = self.numaralar[kaynak]
        sira = numaralar.index(numara)
        onceki = numaralar[sira - 1] if sira > 0 else None
        sonraki = numaralar[sira + 1] if sira + 1 < len(numaralar) else None

        gerekce = self.getir(GEREKCE, numara) if kaynak == "TCK" else None
        doktrin = self.getir(DOKTRIN, numara) if kaynak == "TCK" else None

        return {
            **madde,
            "fikralar": fikralar,
            "onceki": onceki,
            "sonraki": sonraki,
            "gerekce": gerekce["metin"] if gerekce else "",
            "doktrin": doktrin["metin"] if doktrin else "",
            "guncellik": self.degisiklik_uyarilari(kaynak, numara),
            "kaynak_uyarisi": self.kaynak_uyarisi(kaynak),
        }
