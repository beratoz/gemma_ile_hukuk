"""Hukukcu paneli testleri.

Calistirma:
    python -m unittest -v backend.test_panel     (proje kokunden)

Kural tabanli moduller (mevzuat, usul, atif, sure, veritabani) yalnizca standart
kutuphane ister ve gercek data/rag dosyalariyla denenir. Uc testleri FastAPI ister.
"""

import importlib.util
import json
import os
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))

from atiflar import atiflari_bul, atiflari_denetle
from mevzuat import MevzuatDeposu, basligi_temizle, bolumlere_ayir
from mevzuat_arama import alinti_cikar, dogrudan_maddeler, yalniz_madde_sorgusu_mu
from penalties import ceza_indeksi_olustur
from sureler import DINI_BAYRAMLAR, SURE_TURLERI, ay_ekle, sure_hesapla, tatil_adi
from usul import (
    HIRSIZLIK_ISTISNASI,
    ONODEME_KAPSAMI,
    SIKAYETI_BASKA_MADDEDE,
    UZLASTIRMA_DISI,
    UsulBilgisi,
    dava_zamanasimi,
)
from veritabani import KayitBulunamadi, PanelVeritabani, baslik_uret

VERI = Path(__file__).resolve().parent.parent / "data"
VERI_DOSYALARI = [str(yol) for yol in sorted((VERI / "rag").glob("*.json"))]
KUTUPHANELER = ("fastapi", "chromadb", "openai", "sentence_transformers", "dotenv", "httpx")
KUTUPHANELER_KURULU = all(importlib.util.find_spec(ad) is not None for ad in KUTUPHANELER)

DEPO = MevzuatDeposu.dosyalardan(VERI_DOSYALARI, str(VERI / "mevzuat_durumu.json"))


def ceza_indeksi():
    kayitlar = {"documents": [], "metadatas": []}
    for (kaynak, numara), madde in DEPO.maddeler.items():
        if kaynak == "TCK" and not madde["mulga"]:
            kayitlar["documents"].append(madde["metin"])
            kayitlar["metadatas"].append({"kaynak_kodu": "TCK", "birim_no": str(numara)})
    return ceza_indeksi_olustur(kayitlar)


USUL = UsulBilgisi(DEPO, ceza_indeksi())


def duz_metin(kaynak, numara, fikra):
    madde = DEPO.getir(kaynak, numara)
    metinler = [kayit["metin"] for kayit in madde["fikralar"] if kayit["no"] == fikra]
    return " ".join(metinler)


class MevzuatTestleri(unittest.TestCase):
    def test_butun_kaynaklar_yuklenir(self):
        self.assertEqual(
            {kaynak["kod"]: kaynak["madde_sayisi"] for kaynak in DEPO.kaynak_listesi()},
            {"TCK": 343, "CMK": 335, "CGTIK": 197, "TCK_GEREKCE": 343, "TCK_DOKTRIN": 41},
        )

    def test_basliklar_temizlenir(self):
        self.assertEqual(basligi_temizle("Madde 173 - Savcının kararına itiraz6768"), "Savcının kararına itiraz")
        self.assertEqual(basligi_temizle("Madde 5 - itiraz75 76"), "İtiraz")
        self.assertEqual(DEPO.getir("CMK", 256)["baslik"], "Başvuru")
        for (kaynak, numara), madde in DEPO.maddeler.items():
            with self.subTest(madde=f"{kaynak} {numara}"):
                self.assertTrue(madde["baslik"])
                self.assertNotRegex(madde["baslik"], r"\d$|ibaresi|değiştirilmiştir\.$")

    def test_dipnot_ayirma_metin_silmez(self):
        for (kaynak, numara), madde in DEPO.maddeler.items():
            for fikra in madde["fikralar"]:
                bolumler = bolumlere_ayir(fikra["metin"])
                birlesik = "".join("".join(bolum["metin"].split()) for bolum in bolumler)
                self.assertEqual(birlesik, "".join(fikra["metin"].split()), f"{kaynak} {numara}/{fikra['no']}")

    def test_dipnot_ayrilir(self):
        ayrinti = DEPO.ayrinti("CMK", 273)
        turler = {bolum["tur"] for fikra in ayrinti["fikralar"] for bolum in fikra["bolumler"]}
        self.assertEqual(turler, {"metin", "dipnot"})
        self.assertIn("iki hafta içinde", ayrinti["fikralar"][0]["bolumler"][0]["metin"])

    def test_ayrinti_gerekce_doktrin_ve_komsular(self):
        ayrinti = DEPO.ayrinti("TCK", 29)
        self.assertEqual(ayrinti["baslik"], "Haksız Tahrik")
        self.assertTrue(ayrinti["gerekce"])
        self.assertTrue(ayrinti["doktrin"])
        self.assertEqual((ayrinti["onceki"], ayrinti["sonraki"]), (28, 30))
        self.assertEqual(DEPO.ayrinti("TCK", 60)["sonraki"], 62)
        self.assertIsNone(DEPO.ayrinti("TCK", 61))

    def test_guncellik_uyarilari_gercek_maddeleri_gosterir(self):
        for degisiklik in DEPO.durum["sonraki_degisiklikler"]:
            self.assertIsNotNone(DEPO.getir(degisiklik["kaynak"], degisiklik["madde"]))
            date.fromisoformat(degisiklik["yururluk"])
        uyarilar = DEPO.guncellik_uyarilari(["TCK 125", "CMK 231", "TCK 158"])
        self.assertEqual([uyari["referans"] for uyari in uyarilar], ["CMK 231", "TCK 158"])
        self.assertIn("Yönetmelik", DEPO.kaynak_uyarisi("CGTIK"))


class UsulTestleri(unittest.TestCase):
    def test_sikayet_ayni_maddeden_okunur(self):
        yaralama = USUL.ozet(86)["sikayet"]
        self.assertEqual([dayanak["fikra"] for dayanak in yaralama["dayanaklar"]], [2])
        self.assertFalse(USUL.ozet(141)["sikayet"]["bagli"])
        self.assertFalse(USUL.ozet(82)["sikayet"]["bagli"])

    def test_sikayet_baska_maddeden_okunur(self):
        for suc, (madde, fikra) in SIKAYETI_BASKA_MADDEDE.items():
            dayanaklar = USUL.ozet(suc)["sikayet"]["dayanaklar"]
            self.assertIn((madde, fikra), [(kayit["madde"], kayit["fikra"]) for kayit in dayanaklar])
        self.assertFalse(USUL.ozet(135)["sikayet"]["bagli"])
        for suc in (132, 133, 134):
            self.assertEqual(DEPO.getir("TCK", suc)["bolum"], DEPO.getir("TCK", 139)["bolum"])

    def test_hirsizlik_istisnasi_kanunda_var(self):
        metin = duz_metin("TCK", 142, 4)
        self.assertIn("şikâyet aranmaz", metin)
        self.assertIn("konut dokunulmazlığının", metin)
        self.assertEqual(HIRSIZLIK_ISTISNASI, {116, 151})

    def test_uzlastirma_listesi_kanundan_okunur(self):
        self.assertEqual(
            set(USUL.uzlastirma),
            {86, 88, 89, 106, 116, 117, 119, 141, 155, 157, 165, 234, 239},
        )
        self.assertEqual(USUL.ozet(106)["uzlastirma"]["dayanak"], "CMK 253/1-b-3")
        self.assertEqual(USUL.ozet(151)["uzlastirma"]["dayanak"], "CMK 253/1-a")
        self.assertFalse(USUL.ozet(82)["uzlastirma"]["kapsamda"])

    def test_uzlastirma_disi_suclar_kanunla_uyumlu(self):
        metin = duz_metin("CMK", 253, 3)
        self.assertIn("cinsel dokunulmazlığa karşı suçlarda", " ".join(metin.split()))
        self.assertIn("(madde 125)", metin)
        cinsel_suclar = {
            numara for (kaynak, numara), madde in DEPO.maddeler.items()
            if kaynak == "TCK" and "Cinsel Dokunulmazlığa" in madde["bolum"]
        }
        self.assertEqual(UZLASTIRMA_DISI, cinsel_suclar | {125})

    def test_onodeme_listesi_kanunla_uyumlu(self):
        metin = duz_metin("TCK", 75, 6)
        for numara in ONODEME_KAPSAMI:
            self.assertRegex(metin, rf"madde {numara}\)|\({numara} (?:inci|ıncı|nci|ncı|üncü|uncu) maddenin")
        self.assertIsNone(USUL.ozet(86)["onodeme"])

    def test_dava_zamanasimi_ust_sinira_gore(self):
        ornekler = {
            "üç aydan iki yıla kadar hapis": 8,
            "bir yıldan beş yıla kadar hapis": 8,
            "iki yıldan yedi yıla kadar hapis": 15,
            "beş yıldan oniki yıla kadar hapis": 15,
            "on yıldan yirmi yıla kadar hapis": 20,
            "onbeş yıldan yirmidört yıla kadar hapis": 20,
            "yirmi yıldan otuz yıla kadar hapis": 20,
            "bir yıla kadar hapis cezası": 8,
            "müebbet hapis cezası ile cezalandırılır": 25,
            "ağırlaştırılmış müebbet hapis cezası": 30,
        }
        for cumle, yil in ornekler.items():
            self.assertEqual(dava_zamanasimi(cumle)["yil"], yil, cumle)
        self.assertIsNone(dava_zamanasimi("verilecek ceza yarı oranında artırılır"))

    def test_ceza_ozeti(self):
        kisalar = {ceza["fikra"]: ceza["kisa"] for ceza in USUL.ozet(125)["cezalar"]}
        self.assertEqual(kisalar[1], "üç aydan iki yıla kadar hapis veya adlî para")
        self.assertEqual(kisalar[4], "")
        self.assertEqual(USUL.ozet(81)["cezalar"][0]["kisa"], "müebbet hapis")
        self.assertEqual(USUL.ozet(82)["cezalar"][0]["kisa"], "ağırlaştırılmış müebbet hapis")

    def test_suc_tanimlamayan_madde_icin_ozet_yok(self):
        for numara in (29, 44, 61, 131, 999):
            self.assertIsNone(USUL.ozet(numara), numara)


class AtifTestleri(unittest.TestCase):
    def test_yazim_bicimleri(self):
        ornekler = {
            "TCK Madde 125/1'e göre": ("TCK", 125, 1),
            "TCK m. 86": ("TCK", 86, None),
            "TCK'nın 129. maddesi": ("TCK", 129, None),
            "CMK 231/5": ("CMK", 231, 5),
            "tck madde 141": ("TCK", 141, None),
        }
        for metin, beklenen in ornekler.items():
            atif = atiflari_bul(metin)[0]
            self.assertEqual((atif["kaynak"], atif["no"], atif["fikra"]), beklenen, metin)
        self.assertEqual(atiflari_bul("5237 sayılı TCK. TCK 5237"), [])

    def test_durumlar(self):
        metin = "TCK Madde 125, TCK 129, TCK 86/9, TCK 61, TCK 999, TCK Madde 86"
        durumlar = {
            (atif["no"], atif["fikra"]): atif["durum"]
            for atif in atiflari_denetle(metin, ["TCK 125", "TCK_GEREKCE 86"], DEPO)
        }
        self.assertEqual(durumlar, {
            (125, None): "kaynakli",
            (129, None): "kaynak_disi",
            (86, 9): "gecersiz",
            (61, None): "veride_yok",
            (999, None): "gecersiz",
            (86, None): "kaynakli",
        })

    def test_yanlis_suc_adi_yakalanir(self):
        yanlis = atiflari_denetle("TCK Madde 106 — Şantaj suçu", [], DEPO)[0]
        self.assertEqual(yanlis["ad_uyusmazligi"], "Şantaj suçu")
        dogru = atiflari_denetle("TCK Madde 151 — Mala Zarar Verme", [], DEPO)[0]
        self.assertEqual(dogru["ad_uyusmazligi"], "")

    def test_atif_cevresindeki_yanlis_suc_adi_yakalanir(self):
        ornekler = {
            "* **Suç:** Hakaret (TCK 86/2)": "Hakaret",
            "Tehdit suçu (TCK Madde 107)": "Tehdit",
            "**TCK 86/2:** Hakaret suçu, kişiye karşı işlenir.": "Hakaret",
            "TCK 86 (Hakaret)": "Hakaret",
            "TCK 86/3-e maddesi uyarınca silahtan sayılır": "",
            "Suç Türü: İşyeri Dokunulmazlığını İhlal (TCK 151)": "İşyeri Dokunulmazlığını İhlal",
            "İşyeri dokunulmazlığının ihlali (TCK 116/2)": "",
            "soruşturulması ve kovuşturulması şikâyete bağlı (TCK 86/2)": "",
            "TCK 125/1: Hakaret suçunun cezalandırılabilmesi için": "",
            "TCK 86/2: Mağdurun şikâyeti üzerine, ceza verilir": "",
            "Hakaret (TCK 125/1)": "",
            "Kasten yaralama suçundan (TCK 86/2)": "",
            "ceza yarı oranında artırılır (TCK 86/3)": "",
            "şikâyete bağlıdır (TCK 131/1)": "",
        }
        for metin, beklenen in ornekler.items():
            self.assertEqual(atiflari_denetle(metin, [], DEPO)[0]["ad_uyusmazligi"], beklenen, metin)

    def test_degisen_madde_isaretlenir(self):
        self.assertTrue(atiflari_denetle("CMK Madde 231", [], DEPO)[0]["degisti"])


class SureTestleri(unittest.TestCase):
    def son_gun(self, *degerler, **ayarlar):
        return sure_hesapla(*degerler, **ayarlar)["son_gun"]

    def test_sureler_veri_setindeki_kanun_metniyle_ayni(self):
        for kod, tur in SURE_TURLERI.items():
            metin = " ".join(duz_metin(*tur["dayanak"]).split())
            self.assertIn(tur["ifade"], metin, kod)

    def test_hafta_ayni_gun_adinda_biter(self):
        self.assertEqual(self.son_gun("istinaf", date(2026, 12, 10)), "2026-12-24")

    def test_resmi_tatil_ve_hafta_sonu_ertesi_is_gunune_gecer(self):
        self.assertEqual(self.son_gun("istinaf", date(2026, 10, 15)), "2026-10-30")
        self.assertEqual(self.son_gun("uzlasma_cevap", date(2027, 3, 2)), "2027-03-12")
        self.assertEqual(self.son_gun("itiraz", date(2026, 12, 18)), "2027-01-04")

    def test_adli_tatil_yalniz_uygun_surelerde_uzatir(self):
        self.assertEqual(self.son_gun("istinaf", date(2026, 7, 10)), "2026-09-03")
        self.assertEqual(self.son_gun("istinaf", date(2026, 8, 25)), "2026-09-08")
        tutuklu = sure_hesapla("istinaf", date(2026, 7, 10), tutuklu=True)
        self.assertEqual(tutuklu["son_gun"], "2026-07-24")
        self.assertIn("tartışmalı", tutuklu["uyarilar"][0])
        self.assertEqual(self.son_gun("kyok_itiraz", date(2026, 7, 10)), "2026-07-24")

    def test_e_tebligat_besinci_gun(self):
        sonuc = sure_hesapla("istinaf", date(2026, 12, 18), e_tebligat=True)
        self.assertEqual((sonuc["baslangic"], sonuc["son_gun"]), ("2026-12-23", "2027-01-06"))

    def test_sikayet_suresi_ay_hesabi_ve_uzamama(self):
        sonuc = sure_hesapla("sikayet", date(2026, 8, 31), e_tebligat=True)
        self.assertEqual(sonuc["son_gun"], "2027-02-28")
        self.assertIn("Hak düşürücü", sonuc["uyarilar"][0])
        self.assertEqual(ay_ekle(date(2026, 11, 15), 3), date(2027, 2, 15))

    def test_arife_ve_bilinmeyen_yil_uyarisi(self):
        self.assertIn("arife", sure_hesapla("istinaf", date(2026, 10, 14))["uyarilar"][0])
        uyarilar = sure_hesapla("istinaf", date(2031, 2, 3))["uyarilar"]
        self.assertTrue(any("2031" in uyari for uyari in uyarilar))

    def test_bayram_tablosu(self):
        self.assertEqual(tatil_adi(date(2027, 5, 18)), "Kurban Bayramı")
        self.assertEqual(tatil_adi(date(2027, 3, 12)), "")
        for yil, bayramlar in DINI_BAYRAMLAR.items():
            self.assertTrue(all(ilk_gun.year == yil for ilk_gun, _, _ in bayramlar))


class AramaYardimcilariTestleri(unittest.TestCase):
    def test_dogrudan_madde(self):
        self.assertEqual(dogrudan_maddeler("86/2", DEPO)[0], {"kaynak": "TCK", "no": 86, "fikra": 2})
        self.assertEqual([aday["kaynak"] for aday in dogrudan_maddeler("100", DEPO)], ["TCK", "CMK"])
        self.assertEqual(dogrudan_maddeler("cmk 100", DEPO)[0]["kaynak"], "CMK")
        self.assertEqual(dogrudan_maddeler("şantaj", DEPO), [])
        self.assertTrue(yalniz_madde_sorgusu_mu("TCK 86/2"))
        self.assertFalse(yalniz_madde_sorgusu_mu("TCK 86/2 yaralama"))

    def test_alinti_aranan_kelimenin_cevresini_verir(self):
        metin = "kelime " * 60 + "tutuklama nedeni burada " + "son " * 80
        alinti = alinti_cikar(metin, "TUTUKLAMA")
        self.assertIn("tutuklama nedeni", alinti)
        self.assertTrue(alinti.startswith("…") and alinti.endswith("…"))


class VeritabaniTestleri(unittest.TestCase):
    def setUp(self):
        self.klasor = tempfile.TemporaryDirectory()
        self.addCleanup(self.klasor.cleanup)
        self.vt = PanelVeritabani(os.path.join(self.klasor.name, "alt", "panel.db"))

    def test_dosya_yasam_dongusu(self):
        dosya = self.vt.dosya_ekle({"ad": "Yılmaz", "esas_no": "2026/12"})
        analiz = self.vt.analiz_ekle({"dosya_id": dosya["id"], "soru": "Olay", "mutalaa": "Metin", "referanslar": ["TCK 125"]})
        self.vt.sure_ekle({"dosya_id": dosya["id"], "ad": "İstinaf", "son_gun": "2027-01-06"})
        self.vt.madde_sabitle(dosya["id"], "TCK", 125)
        self.vt.madde_sabitle(dosya["id"], "TCK", 125)

        dosya = self.vt.dosya(dosya["id"])
        self.assertEqual(len(dosya["maddeler"]), 1)
        self.assertEqual(dosya["analizler"][0]["referanslar"], ["TCK 125"])
        self.assertEqual(self.vt.dosyalar()[0]["siradaki_sure"], "2027-01-06")

        self.vt.dosya_guncelle(dosya["id"], {"kapali": True, "id": "sahte"})
        self.assertTrue(self.vt.dosya(dosya["id"])["kapali"])

        self.vt.dosya_sil(dosya["id"])
        with self.assertRaises(KayitBulunamadi):
            self.vt.analiz(analiz["id"])
        self.assertEqual(self.vt.sureler(), [])

    def test_analiz_dosyadan_cikarilabilir(self):
        dosya = self.vt.dosya_ekle({"ad": "A"})
        analiz = self.vt.analiz_ekle({"dosya_id": dosya["id"], "soru": "x" * 200, "mutalaa": "M"})
        self.assertIsNone(self.vt.analiz_guncelle(analiz["id"], {"dosya_id": None})["dosya_id"])

    def test_olmayan_kayit_ve_baslik(self):
        with self.assertRaises(KayitBulunamadi):
            self.vt.sure_sil("yok")
        self.assertTrue(baslik_uret("uzun kelime " * 20).endswith("…"))

    def test_sureler_acik_ve_yakin_once(self):
        gec = self.vt.sure_ekle({"ad": "geç", "son_gun": "2027-05-01"})
        self.vt.sure_ekle({"ad": "yakın", "son_gun": "2027-01-01"})
        self.vt.sure_ekle({"ad": "biten", "son_gun": "2026-01-01", "tamamlandi": True})
        self.assertEqual([sure["ad"] for sure in self.vt.sureler()], ["yakın", "geç", "biten"])
        self.vt.sure_guncelle(gec["id"], {"tamamlandi": True})
        self.assertEqual([sure["ad"] for sure in self.vt.sureler(yalniz_acik=True)], ["yakın"])


class SahteBM25:
    def ara(self, sorgu, limit):
        return [
            {"kimlik": "tck-m107", "metin": "x", "anahtar": "TCK 107", "meta": {"kaynak_kodu": "TCK", "birim_no": "107"}},
            {"kimlik": "cmk-m100", "metin": "x", "anahtar": "CMK 100", "meta": {"kaynak_kodu": "CMK", "birim_no": "100"}},
        ]

    def baslik_eslesmeleri(self, sorgu, limit=2):
        return []


class SahteKoleksiyon:
    def query(self, **ayarlar):
        return {"ids": [[]], "documents": [[]], "metadatas": [[]]}


class SahteEmbedding:
    def encode(self, metin, **ayarlar):
        return SimpleNamespace(tolist=lambda: [0.1])


@unittest.skipUnless(KUTUPHANELER_KURULU, "FastAPI uc testleri icin proje kutuphaneleri gerekli")
class PanelUcuTestleri(unittest.IsolatedAsyncioTestCase):
    @classmethod
    def setUpClass(cls):
        os.environ["HF_HUB_OFFLINE"] = "1"
        import main
        cls.app = main.app

    def setUp(self):
        import httpx
        self.klasor = tempfile.TemporaryDirectory()
        self.addCleanup(self.klasor.cleanup)
        durum = SimpleNamespace(
            mevzuat=DEPO,
            usul=USUL,
            veritabani=PanelVeritabani(os.path.join(self.klasor.name, "panel.db")),
            bm25_indeksi=SahteBM25(),
            embedding_modeli=SahteEmbedding(),
            koleksiyon=SahteKoleksiyon(),
            dil_modeli=SimpleNamespace(model_adi="local-test"),
        )
        yama = patch.object(self.app, "state", durum)
        yama.start()
        self.addCleanup(yama.stop)
        self.istemci = httpx.AsyncClient(
            transport=httpx.ASGITransport(app=self.app), base_url="http://localhost/api/v1",
        )

    async def test_mevzuat_uclari(self):
        async with self.istemci as istemci:
            durum = (await istemci.get("/mevzuat/durum")).json()
            self.assertEqual(durum["model"], "local-test")
            madde = (await istemci.get("/mevzuat/TCK/86")).json()
            self.assertEqual(madde["usul"]["uzlastirma"]["kapsamda"], True)
            self.assertEqual((await istemci.get("/mevzuat/TCK/61")).status_code, 404)
            self.assertEqual((await istemci.get("/mevzuat/XYZ/1")).status_code, 422)
            icindekiler = (await istemci.get("/mevzuat/CMK")).json()["maddeler"]
            self.assertEqual(len(icindekiler), 335)
            usul = (await istemci.get("/usul", params={"madde": [125, 29, 125]})).json()["maddeler"]
            self.assertEqual([ozet["madde"] for ozet in usul], [125])

    async def test_arama_kaynak_suzgeci_ve_dogrudan_madde(self):
        async with self.istemci as istemci:
            sonuclar = (await istemci.get("/mevzuat/ara", params={"q": "şantaj", "kaynak": "TCK"})).json()["sonuclar"]
            self.assertEqual([(sonuc["kaynak"], sonuc["no"]) for sonuc in sonuclar], [("TCK", 107)])
            sonuclar = (await istemci.get("/mevzuat/ara", params={"q": "TCK 86/2 yaralama"})).json()["sonuclar"]
            self.assertEqual((sonuclar[0]["no"], sonuclar[0]["fikra"], sonuclar[0]["dogrudan"]), (86, 2, True))

    async def test_dosya_analiz_ve_sure_akisi(self):
        async with self.istemci as istemci:
            dosya = (await istemci.post("/dosyalar", json={"ad": " Yılmaz "})).json()
            self.assertEqual(dosya["ad"], "Yılmaz")
            yanit = await istemci.post("/analizler", json={
                "dosya_id": dosya["id"], "soru": "Olay", "mutalaa": "TCK Madde 125/9", "referanslar": ["TCK 125"],
            })
            self.assertEqual(yanit.status_code, 201)
            self.assertEqual(yanit.json()["atiflar"][0]["durum"], "gecersiz")

            self.assertEqual((await istemci.put(f"/dosyalar/{dosya['id']}/maddeler/TCK/125")).status_code, 204)
            hesap = (await istemci.post("/sureler/hesapla", json={"kod": "istinaf", "baslangic": "2026-12-10"})).json()
            await istemci.post("/sureler", json={"dosya_id": dosya["id"], "ad": "İstinaf", "son_gun": hesap["son_gun"]})

            dosya = (await istemci.patch(f"/dosyalar/{dosya['id']}", json={"notlar": "not"})).json()
            self.assertEqual((dosya["ad"], dosya["notlar"]), ("Yılmaz", "not"))
            self.assertEqual(dosya["maddeler"][0]["baslik"], "Hakaret")
            self.assertEqual(dosya["sureler"][0]["son_gun"], "2026-12-24")
            ozet = (await istemci.get("/ozet")).json()
            self.assertEqual((ozet["acik_sure_sayisi"], ozet["acik_dosya_sayisi"]), (1, 1))

            self.assertEqual((await istemci.delete(f"/dosyalar/{dosya['id']}")).status_code, 204)
            self.assertEqual((await istemci.get("/analizler")).json()["analizler"], [])

    async def test_hatali_istekler(self):
        async with self.istemci as istemci:
            self.assertEqual((await istemci.post("/dosyalar", json={"ad": "  "})).status_code, 422)
            self.assertEqual((await istemci.post("/dosyalar", json={"ad": "A", "bilinmeyen": 1})).status_code, 422)
            self.assertEqual((await istemci.patch("/sureler/yok", json={"tamamlandi": True})).status_code, 404)
            yanit = await istemci.post("/sureler", json={"dosya_id": "yok", "ad": "x", "son_gun": "2027-01-01"})
            self.assertEqual(yanit.status_code, 404)
            yanit = await istemci.post("/sureler/hesapla", json={"kod": "yok", "baslangic": "2026-12-10"})
            self.assertEqual(yanit.status_code, 422)

    async def test_yabanci_alan_adi_reddedilir(self):
        async with self.istemci as istemci:
            yanit = await istemci.get("/dosyalar", headers={"Host": "kotu.example"})
            self.assertEqual(yanit.status_code, 400)


if __name__ == "__main__":
    unittest.main()
