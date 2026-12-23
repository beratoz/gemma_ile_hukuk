"""Hukukcu paneli uclari: mevzuat, usul ozeti, dosyalar, analiz kayitlari, sureler.

Uclar senkron tanimlidir; FastAPI bunlari ayri is parcaciginda calistirir,
boylece devam eden analiz akisi beklemez.
"""

from __future__ import annotations

import sqlite3
from datetime import date
from typing import Annotated, Literal

from fastapi import APIRouter, HTTPException, Path, Query, Request
from pydantic import BaseModel, ConfigDict, Field

from atiflar import atiflari_denetle
from mevzuat_arama import mevzuat_ara
from sureler import SURE_TURLERI, sure_hesapla, sure_turleri_listesi
from veritabani import KayitBulunamadi

KaynakKodu = Literal["TCK", "CMK", "CGTIK", "TCK_GEREKCE", "TCK_DOKTRIN"]
KanunKodu = Literal["TCK", "CMK", "CGTIK"]
MaddeNo = Annotated[int, Path(ge=1, le=999)]

MAKS_NOT = 50_000
MAKS_MUTALAA = 60_000
YAKLASAN_SURE_SAYISI = 6
SON_KAYIT_SAYISI = 6


class Govde(BaseModel):
    """Bilinmeyen alanlari reddeder, bastaki ve sondaki bosluklari siler."""

    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)


class DosyaAlanlari(Govde):
    esas_no: str = Field(default="", max_length=60)
    mahkeme: str = Field(default="", max_length=160)
    muvekkil: str = Field(default="", max_length=160)
    sifat: str = Field(default="", max_length=40)
    asama: str = Field(default="", max_length=40)
    kapali: bool = False
    notlar: str = Field(default="", max_length=MAKS_NOT)


class DosyaEkle(DosyaAlanlari):
    ad: str = Field(min_length=1, max_length=160)


class DosyaGuncelle(DosyaAlanlari):
    ad: str = Field(default="", min_length=1, max_length=160)


class AnalizEkle(Govde):
    dosya_id: str | None = None
    baslik: str = Field(default="", max_length=160)
    soru: str = Field(min_length=1, max_length=2000)
    ek_soru: str = Field(default="", max_length=240)
    ek_bilgi: str = Field(default="", max_length=1200)
    mutalaa: str = Field(min_length=1, max_length=MAKS_MUTALAA)
    kavramlar: list[str] = Field(default_factory=list, max_length=50)
    referanslar: list[str] = Field(default_factory=list, max_length=50)
    kaynaksiz_araliklar: list[str] = Field(default_factory=list, max_length=50)
    model: str = Field(default="", max_length=120)
    tamamlandi: bool = True


class AnalizGuncelle(Govde):
    dosya_id: str | None = None
    baslik: str = Field(default="", min_length=1, max_length=160)


class SureAlanlari(Govde):
    dosya_id: str | None = None
    dayanak: str = Field(default="", max_length=60)
    aciklama: str = Field(default="", max_length=2000)
    tamamlandi: bool = False


class SureEkle(SureAlanlari):
    ad: str = Field(min_length=1, max_length=160)
    son_gun: date


class SureGuncelle(SureAlanlari):
    ad: str = Field(default="", min_length=1, max_length=160)
    son_gun: date | None = None


class SureHesapla(Govde):
    kod: str
    baslangic: date
    e_tebligat: bool = False
    tutuklu: bool = False


yonlendirici = APIRouter(prefix="/api/v1", tags=["panel"])


def depo(istek: Request):
    return istek.app.state.mevzuat


def veritabani(istek: Request):
    return istek.app.state.veritabani


def bulunamadi(ad: str) -> HTTPException:
    return HTTPException(status_code=404, detail=f"{ad} bulunamadı.")


def degisen_alanlar(govde: Govde) -> dict:
    """PATCH icin yalnizca gonderilen alanlar."""
    degerler = govde.model_dump(exclude_unset=True)
    if isinstance(degerler.get("son_gun"), date):
        degerler["son_gun"] = degerler["son_gun"].isoformat()
    return degerler


def denetim_ekle(analiz: dict, istek: Request) -> dict:
    """Kayitli analize guncel atif denetimini ekler (veri degisirse sonuc da degisir)."""
    mevzuat = depo(istek)
    analiz["atiflar"] = atiflari_denetle(analiz["mutalaa"], analiz["referanslar"], mevzuat)
    return analiz


# --- Mevzuat ---


@yonlendirici.get("/mevzuat/durum")
def mevzuat_durumu(istek: Request):
    mevzuat = depo(istek)
    return {
        "veri_tarihi": mevzuat.durum.get("veri_tarihi", ""),
        "veri_aciklamasi": mevzuat.durum.get("veri_aciklamasi", ""),
        "kontrol_tarihi": mevzuat.durum.get("kontrol_tarihi", ""),
        "kaynaklar": mevzuat.kaynak_listesi(),
        "sonraki_degisiklikler": mevzuat.durum.get("sonraki_degisiklikler", []),
        "model": istek.app.state.dil_modeli.model_adi,
    }


@yonlendirici.get("/mevzuat/ara")
def mevzuatta_ara(
    istek: Request,
    q: Annotated[str, Query(min_length=1, max_length=300)],
    kaynak: KaynakKodu | None = None,
    limit: Annotated[int, Query(ge=1, le=50)] = 20,
):
    durum = istek.app.state
    sonuclar = mevzuat_ara(
        q, kaynak, limit, durum.mevzuat, durum.bm25_indeksi, durum.embedding_modeli, durum.koleksiyon,
    )
    return {"sonuclar": sonuclar}


@yonlendirici.get("/mevzuat/{kaynak}")
def mevzuat_icindekiler(istek: Request, kaynak: KaynakKodu):
    return {"kaynak": kaynak, "maddeler": depo(istek).icindekiler(kaynak)}


@yonlendirici.get("/mevzuat/{kaynak}/{numara}")
def madde_ayrintisi(istek: Request, kaynak: KaynakKodu, numara: MaddeNo):
    ayrinti = depo(istek).ayrinti(kaynak, numara)
    if ayrinti is None:
        raise bulunamadi(f"{kaynak} {numara}")
    ayrinti["usul"] = istek.app.state.usul.ozet(numara) if kaynak == "TCK" else None
    return ayrinti


@yonlendirici.get("/usul")
def usul_ozetleri(istek: Request, madde: Annotated[list[int], Query(max_length=30)]):
    """Birden cok TCK maddesi icin usul tablosu. Suc tanimlamayan maddeler atlanir."""
    ozetler = [istek.app.state.usul.ozet(numara) for numara in dict.fromkeys(madde)]
    return {"maddeler": [ozet for ozet in ozetler if ozet]}


# --- Ana sayfa ---


@yonlendirici.get("/ozet")
def ana_sayfa_ozeti(istek: Request):
    kayitlar = veritabani(istek)
    dosyalar = [dosya for dosya in kayitlar.dosyalar() if not dosya["kapali"]]
    acik_sureler = kayitlar.sureler(yalniz_acik=True)
    return {
        "sureler": acik_sureler[:YAKLASAN_SURE_SAYISI],
        "acik_sure_sayisi": len(acik_sureler),
        "dosyalar": dosyalar[:SON_KAYIT_SAYISI],
        "acik_dosya_sayisi": len(dosyalar),
        "analizler": kayitlar.analizler(limit=SON_KAYIT_SAYISI),
    }


# --- Dosyalar ---


@yonlendirici.get("/dosyalar")
def dosyalari_listele(istek: Request):
    return {"dosyalar": veritabani(istek).dosyalar()}


@yonlendirici.post("/dosyalar", status_code=201)
def dosya_olustur(istek: Request, govde: DosyaEkle):
    return veritabani(istek).dosya_ekle(govde.model_dump())


@yonlendirici.get("/dosyalar/{kimlik}")
def dosya_getir(istek: Request, kimlik: str):
    try:
        dosya = veritabani(istek).dosya(kimlik)
    except KayitBulunamadi:
        raise bulunamadi("Dosya")
    for madde in dosya["maddeler"]:
        kayit = depo(istek).getir(madde["kaynak"], madde["no"])
        madde["baslik"] = kayit["baslik"] if kayit else ""
    return dosya


@yonlendirici.patch("/dosyalar/{kimlik}")
def dosya_guncelle(istek: Request, kimlik: str, govde: DosyaGuncelle):
    try:
        veritabani(istek).dosya_guncelle(kimlik, degisen_alanlar(govde))
    except KayitBulunamadi:
        raise bulunamadi("Dosya")
    return dosya_getir(istek, kimlik)


@yonlendirici.delete("/dosyalar/{kimlik}", status_code=204)
def dosya_sil(istek: Request, kimlik: str):
    try:
        veritabani(istek).dosya_sil(kimlik)
    except KayitBulunamadi:
        raise bulunamadi("Dosya")


@yonlendirici.put("/dosyalar/{kimlik}/maddeler/{kaynak}/{numara}", status_code=204)
def madde_sabitle(istek: Request, kimlik: str, kaynak: KanunKodu, numara: MaddeNo):
    if depo(istek).getir(kaynak, numara) is None:
        raise bulunamadi(f"{kaynak} {numara}")
    try:
        veritabani(istek).madde_sabitle(kimlik, kaynak, numara)
    except sqlite3.IntegrityError:
        raise bulunamadi("Dosya")


@yonlendirici.delete("/dosyalar/{kimlik}/maddeler/{kaynak}/{numara}", status_code=204)
def madde_birak(istek: Request, kimlik: str, kaynak: KanunKodu, numara: MaddeNo):
    veritabani(istek).madde_birak(kimlik, kaynak, numara)


# --- Analiz kayitlari ---


@yonlendirici.get("/analizler")
def analizleri_listele(istek: Request):
    return {"analizler": veritabani(istek).analizler()}


@yonlendirici.post("/analizler", status_code=201)
def analiz_kaydet(istek: Request, govde: AnalizEkle):
    try:
        analiz = veritabani(istek).analiz_ekle(govde.model_dump())
    except sqlite3.IntegrityError:
        raise bulunamadi("Dosya")
    return denetim_ekle(analiz, istek)


@yonlendirici.get("/analizler/{kimlik}")
def analiz_getir(istek: Request, kimlik: str):
    try:
        return denetim_ekle(veritabani(istek).analiz(kimlik), istek)
    except KayitBulunamadi:
        raise bulunamadi("Analiz")


@yonlendirici.patch("/analizler/{kimlik}")
def analiz_guncelle(istek: Request, kimlik: str, govde: AnalizGuncelle):
    try:
        analiz = veritabani(istek).analiz_guncelle(kimlik, degisen_alanlar(govde))
    except KayitBulunamadi:
        raise bulunamadi("Analiz")
    except sqlite3.IntegrityError:
        raise bulunamadi("Dosya")
    return denetim_ekle(analiz, istek)


@yonlendirici.delete("/analizler/{kimlik}", status_code=204)
def analiz_sil(istek: Request, kimlik: str):
    try:
        veritabani(istek).analiz_sil(kimlik)
    except KayitBulunamadi:
        raise bulunamadi("Analiz")


# --- Sureler ---


@yonlendirici.get("/sureler/turler")
def sure_turleri():
    return {"turler": sure_turleri_listesi()}


@yonlendirici.post("/sureler/hesapla")
def sureyi_hesapla(govde: SureHesapla):
    if govde.kod not in SURE_TURLERI:
        raise HTTPException(status_code=422, detail="Bilinmeyen süre türü.")
    try:
        return sure_hesapla(govde.kod, govde.baslangic, govde.e_tebligat, govde.tutuklu)
    except (OverflowError, ValueError):
        raise HTTPException(status_code=422, detail="Bu tarih için süre hesaplanamıyor.")


@yonlendirici.get("/sureler")
def sureleri_listele(istek: Request):
    return {"sureler": veritabani(istek).sureler()}


@yonlendirici.post("/sureler", status_code=201)
def sure_kaydet(istek: Request, govde: SureEkle):
    degerler = govde.model_dump()
    degerler["son_gun"] = govde.son_gun.isoformat()
    try:
        return veritabani(istek).sure_ekle(degerler)
    except sqlite3.IntegrityError:
        raise bulunamadi("Dosya")


@yonlendirici.patch("/sureler/{kimlik}")
def sure_guncelle(istek: Request, kimlik: str, govde: SureGuncelle):
    try:
        return veritabani(istek).sure_guncelle(kimlik, degisen_alanlar(govde))
    except KayitBulunamadi:
        raise bulunamadi("Süre")
    except sqlite3.IntegrityError:
        raise bulunamadi("Dosya")


@yonlendirici.delete("/sureler/{kimlik}", status_code=204)
def sure_sil(istek: Request, kimlik: str):
    try:
        veritabani(istek).sure_sil(kimlik)
    except KayitBulunamadi:
        raise bulunamadi("Süre")
