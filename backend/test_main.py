"""Birim testleri.

Calistirma:
    python -m unittest -v backend.test_main     (proje kokunden)
    python -m unittest -v test_main             (backend/ icinden)

Arama, ceza tablosu ve analiz akisi yalnizca standart kutuphane kullandigi icin
her ortamda test edilir. FastAPI uc testleri proje kutuphaneleri kuruluysa calisir.
ChromaDB, embedding modeli ve LM Studio sahte nesnelerle temsil edilir.
"""

import asyncio
import importlib.util
import json
import os
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import AsyncMock, patch

sys.path.insert(0, str(Path(__file__).resolve().parent))

from penalties import (
    aralik_uyarisi,
    araliklari_bul,
    ceza_indeksi_olustur,
    ceza_tablosu,
    kaynaksiz_araliklar,
    madde_satirlarini_sec,
)
from pipeline import (
    DilModeli,
    analiz_olaylari,
    halk_dili_kavramlari,
    kavram_yanitini_coz,
    kavramlari_cikar,
    ornekleme_ayarlari,
    resmi_terime_cevir,
    sse_akisi,
)
from retrieval import (
    SORGU_ONEKI,
    MAKS_YORUM_KAYNAGI,
    BM25Indeksi,
    RRFBirlestirici,
    acik_madde_referanslari,
    iliskili_maddeler,
    kaynaklari_sec,
    kelimelere_ayir,
    maddeleri_bul,
    turkce_kucuk_harf,
)

KUTUPHANELER = ("fastapi", "chromadb", "openai", "sentence_transformers", "dotenv")
KUTUPHANELER_KURULU = all(importlib.util.find_spec(ad) is not None for ad in KUTUPHANELER)


def ornek_kayitlar():
    return {
        "ids": ["tck-125-c1", "tck-125-c2", "tck-141", "old"],
        "documents": ["Hakaret ve şeref", "Hakaret ikinci parça", "Hırsızlık taşınır mal", "Hırsızlık eski hüküm"],
        "metadatas": [
            {"kaynak_kodu": "TCK", "birim_no": "125", "baslik": "Hakaret", "mulga": False},
            {"kaynak_kodu": "TCK", "birim_no": "125", "baslik": "Hakaret", "mulga": False},
            {"kaynak_kodu": "TCK", "birim_no": "141", "baslik": "Hırsızlık", "mulga": False},
            {"kaynak_kodu": "TCK", "birim_no": "999", "mulga": True},
        ],
    }


class SahteKoleksiyon:
    """Anlamsal arama hirsizlik maddesini kaciriyormus gibi davranir."""

    def query(self, **ayarlar):
        assert ayarlar["where"] == {"mulga": False}
        kayitlar = ornek_kayitlar()
        return {
            "ids": [kayitlar["ids"][:2]],
            "documents": [kayitlar["documents"][:2]],
            "metadatas": [kayitlar["metadatas"][:2]],
        }


class SahteEmbedding:
    def encode(self, metin, **ayarlar):
        assert metin.startswith(SORGU_ONEKI)
        return SimpleNamespace(tolist=lambda: [0.1, 0.2])


class AramaTestleri(unittest.TestCase):
    def test_turkce_harf_esitleme(self):
        self.assertEqual(kelimelere_ayir("İŞYERİ HIRSIZLIK"), ["işyeri", "hirsizlik"])

    def test_bm25_kacan_maddeyi_bulur_ve_mulgayi_atlar(self):
        indeks = BM25Indeksi(ornek_kayitlar())
        sonuclar = indeks.ara("hırsızlık", 8)
        self.assertEqual([parca["kimlik"] for parca in sonuclar], ["tck-141"])
        self.assertEqual(indeks.ara("bilinmeyenkelime", 8), [])
        self.assertEqual(len(indeks.parcalar), 3)

    def test_hibrit_arama_parca_tekrari_ve_kaynak_siniri(self):
        referanslar, metin, metadatalar = maddeleri_bul(
            "hırsızlık", SahteEmbedding(), SahteKoleksiyon(), 2, [], BM25Indeksi(ornek_kayitlar()),
        )
        self.assertEqual(set(referanslar), {"TCK 125", "TCK 141"})
        self.assertEqual(len(metadatalar), 2)
        self.assertIn("Hırsızlık", metin)

    def test_acik_madde_once_gelir(self):
        referanslar, _, _ = maddeleri_bul(
            "TCK Madde 141", SahteEmbedding(), SahteKoleksiyon(), 2, ["hakaret"], BM25Indeksi(ornek_kayitlar()),
        )
        self.assertEqual(referanslar[0], "TCK 141")
        self.assertEqual(len(referanslar), len(set(referanslar)))
        self.assertEqual(acik_madde_referanslari("TCK 141/1"), {"TCK 141"})

    def test_bos_indeks_ve_yalniz_anlamsal_arama(self):
        bos_indeks = BM25Indeksi({"ids": [], "documents": [], "metadatas": []})
        self.assertEqual(bos_indeks.ara("hakaret", 3), [])
        referanslar, _, _ = maddeleri_bul("hakaret", SahteEmbedding(), SahteKoleksiyon(), 3)
        self.assertEqual(referanslar, ["TCK 125"])

    def test_bm25_her_maddeyi_bir_kez_dondurur(self):
        sonuclar = BM25Indeksi(ornek_kayitlar()).ara("hakaret", 6)
        self.assertEqual([parca["anahtar"] for parca in sonuclar], ["TCK 125"])
        self.assertEqual(BM25Indeksi(ornek_kayitlar()).ara("hakaret", 0), [])

    def test_iliskili_maddeler_ve_birlikte_kurali(self):
        sonuc = iliskili_maddeler(["TCK 86", "TCK 125"])
        self.assertEqual(sonuc, ["TCK 87", "TCK 129", "TCK 29"])
        self.assertEqual(iliskili_maddeler(["TCK 141", "TCK 142"]), ["TCK 143"])

    def test_yorum_secilirse_kanun_metni_once_gelir_ve_yorum_sinirli(self):
        kimlikler, belgeler, metalar = [], [], []
        for kaynak in ("TCK", "TCK_GEREKCE", "TCK_DOKTRIN"):
            for numara in ("25", "26", "27"):
                kimlikler.append(f"{kaynak}-{numara}")
                belgeler.append(f"{kaynak} {numara} metni")
                metalar.append({"kaynak_kodu": kaynak, "birim_no": numara, "baslik": "Başlık", "mulga": False})
        indeks = BM25Indeksi({"ids": kimlikler, "documents": belgeler, "metadatas": metalar})

        birlestirici = RRFBirlestirici()
        yorumlar = [indeks.madde_parcasi(f"{kaynak} {numara}")
                    for kaynak in ("TCK_DOKTRIN", "TCK_GEREKCE") for numara in ("25", "26", "27")]
        birlestirici.ekle(yorumlar)
        secilenler = [parca["anahtar"] for parca in kaynaklari_sec(birlestirici, indeks, set(), [], 8)]

        self.assertEqual(secilenler[:2], ["TCK 25", "TCK_DOKTRIN 25"])
        yorum_sayisi = sum(1 for anahtar in secilenler if "_" in anahtar.split(" ")[0])
        self.assertEqual(yorum_sayisi, MAKS_YORUM_KAYNAGI)

    def test_kavram_garantisi_tek_kavramli_maddeyi_korur(self):
        referanslar, _, _ = maddeleri_bul(
            "olay", SahteEmbedding(), SahteKoleksiyon(), 1, ["hırsızlık"], BM25Indeksi(ornek_kayitlar()),
        )
        self.assertEqual(referanslar, ["TCK 141"])

    def test_suclar_ve_kurumlar_ayri_sinirla_cozulur(self):
        ham = json.dumps({
            "suclar": ["s1", "s2", "s3", "s4", "s5", "s6"],
            "kurumlar": ["meşru savunma", "k2", "k3", "k4"],
            "ek_soru": None,
        })
        kavramlar, ek_soru = kavram_yanitini_coz(ham, True)
        self.assertEqual(kavramlar, ["s1", "s2", "s3", "s4", "s5", "meşru savunma", "k2", "k3"])
        self.assertIsNone(ek_soru)
        self.assertEqual(kavram_yanitini_coz('{"suclar": "hatalı", "kurumlar": ["haksız tahrik"]}', True),
                         (["haksız tahrik"], None))

    def test_ek_soru_bicimi_siniri_ve_tek_soru(self):
        ham = json.dumps({"kavramlar": ["hakaret"], "ek_soru": "Ne söyledi? Nerede söyledi?"})
        self.assertEqual(kavram_yanitini_coz(ham, True), (["hakaret"], "Ne söyledi?"))
        self.assertEqual(kavram_yanitini_coz(ham, False), (["hakaret"], None))

        ham = json.dumps({"kavramlar": [], "ek_soru": "x" * 500})
        self.assertEqual(len(kavram_yanitini_coz(ham, True)[1]), 240)

        self.assertEqual(kavram_yanitini_coz('{"kavramlar": [', True), ([], None))
        self.assertEqual(kavram_yanitini_coz("hakaret, tehdit", True), (["hakaret", "tehdit"], None))


def tam_yanit(metin):
    mesaj = SimpleNamespace(content=metin)
    return SimpleNamespace(choices=[SimpleNamespace(message=mesaj)])


def akis_parcasi(icerik, bitis_nedeni):
    secim = SimpleNamespace(delta=SimpleNamespace(content=icerik), finish_reason=bitis_nedeni)
    return SimpleNamespace(choices=[secim])


class SahteAkis:
    def __init__(self, kesik=False, yavas=False):
        self.kapandi = False
        self.kesik = kesik
        self.yavas = yavas
        self.bekliyor = asyncio.Event()

    async def __aenter__(self):
        return self

    async def __aexit__(self, *hata_bilgisi):
        self.kapandi = True

    async def __aiter__(self):
        yield akis_parcasi("Türkçe yanıt", None)
        if self.yavas:
            self.bekliyor.set()
            await asyncio.Event().wait()
        yield akis_parcasi(None, "length" if self.kesik else "stop")


def sahte_durum(akis=None, ek_soru=None):
    kavram_yaniti = json.dumps({"kavramlar": ["hakaret"], "ek_soru": ek_soru})
    istek_at = AsyncMock(side_effect=[tam_yanit(kavram_yaniti), tam_yanit("YOK"), akis or SahteAkis()])
    istemci = SimpleNamespace(chat=SimpleNamespace(completions=SimpleNamespace(create=istek_at)))

    durum = SimpleNamespace(
        analiz_kilidi=asyncio.Semaphore(1),
        halk_dili_sozlugu={},
        embedding_modeli=SahteEmbedding(),
        koleksiyon=SahteKoleksiyon(),
        bm25_indeksi=BM25Indeksi(ornek_kayitlar()),
        ceza_indeksi={},
        kaynak_sayisi=3,
        dil_modeli=DilModeli(istemci, "local-test"),
    )
    return durum, istek_at


def sahte_istek(yanitlandi=False):
    return SimpleNamespace(
        soru="Bir olay anlatıyorum",
        ek_soru_yanitlandi=yanitlandi,
        ek_bilgi="",
        analiz_metni=lambda: "Bir olay anlatıyorum",
    )


async def tum_olaylar(istek, durum):
    return [olay async for olay in analiz_olaylari(istek, durum)]


class AnalizAkisiTestleri(unittest.IsolatedAsyncioTestCase):
    async def test_dogrudan_madde_sorusunda_suc_tahmin_edilmez(self):
        durum, istek_at = sahte_durum()
        kavramlar, ek_soru = await kavramlari_cikar("TCK Madde 125 neyi düzenler?", durum.dil_modeli)
        self.assertEqual(kavramlar, [])
        self.assertIsNone(ek_soru)
        istek_at.assert_not_awaited()

    async def test_ilerleme_tokenler_ve_sonuc(self):
        akis = SahteAkis()
        durum, istek_at = sahte_durum(akis)
        olaylar = await tum_olaylar(sahte_istek(), durum)
        turler = [olay["type"] for olay in olaylar]

        self.assertLess(turler.index("progress"), turler.index("token"))
        self.assertEqual(olaylar[-1]["type"], "result")
        self.assertEqual(olaylar[-1]["mutalaa"], "Türkçe yanıt")
        self.assertTrue(akis.kapandi)
        self.assertFalse(durum.analiz_kilidi.locked())
        self.assertTrue(istek_at.call_args.kwargs["stream"])
        self.assertEqual(istek_at.call_args.kwargs["max_tokens"], 7000)  # 4000 yanit + 3000 dusunme payi

    async def test_ek_soru_gelirse_analiz_durur(self):
        durum, istek_at = sahte_durum(ek_soru="Size ne yaptı?")
        olaylar = await tum_olaylar(sahte_istek(), durum)
        self.assertEqual(istek_at.await_count, 1)
        self.assertEqual(olaylar[-1]["ek_soru"], "Size ne yaptı?")
        self.assertNotIn("token", [olay["type"] for olay in olaylar])

    async def test_ikinci_ek_soru_sorulmaz(self):
        durum, istek_at = sahte_durum(ek_soru="Tekrar soru?")
        olaylar = await tum_olaylar(sahte_istek(yanitlandi=True), durum)
        self.assertEqual(istek_at.await_count, 3)
        self.assertEqual(olaylar[-1]["type"], "result")
        self.assertFalse(olaylar[-1].get("ek_soru"))

    async def test_belirsiz_olayda_analiz_uydurulmaz(self):
        durum, istek_at = sahte_durum()
        istek_at.side_effect = [tam_yanit('{"kavramlar": [], "ek_soru": null}')]
        olaylar = await tum_olaylar(sahte_istek(yanitlandi=True), durum)
        self.assertEqual(istek_at.await_count, 1)
        self.assertEqual(olaylar[-1]["type"], "result")
        self.assertEqual(olaylar[-1]["bulunan_madde_numaralari"], [])
        self.assertIn("somut eylem", olaylar[-1]["mutalaa"])
        self.assertFalse(olaylar[-1].get("ek_soru"))

    async def test_cikti_siniri_hata_olarak_doner(self):
        durum, _ = sahte_durum(SahteAkis(kesik=True))
        olaylar = await tum_olaylar(sahte_istek(), durum)
        self.assertEqual(olaylar[-1]["type"], "error")
        self.assertNotIn("result", [olay["type"] for olay in olaylar])

    async def test_baglanti_kesilince_model_akisi_kapanir(self):
        akis = SahteAkis(yavas=True)
        durum, _ = sahte_durum(akis)
        sse = sse_akisi(sahte_istek(), durum)

        while True:
            satir = await anext(sse)
            if '"type": "token"' in satir:
                break

        bekleyen = asyncio.create_task(anext(sse))
        await asyncio.wait_for(akis.bekliyor.wait(), timeout=2)
        bekleyen.cancel()
        with self.assertRaises(asyncio.CancelledError):
            await bekleyen
        await sse.aclose()

        self.assertTrue(akis.kapandi)
        self.assertFalse(durum.analiz_kilidi.locked())

    async def test_hata_mesajinda_soru_icerigi_sizmaz(self):
        durum, istek_at = sahte_durum()
        istek_at.side_effect = RuntimeError("PRIVATE QUESTION CONTENT")
        olaylar = await tum_olaylar(sahte_istek(), durum)
        self.assertEqual(olaylar[-1]["type"], "error")
        self.assertNotIn("PRIVATE", json.dumps(olaylar))
        self.assertFalse(durum.analiz_kilidi.locked())


class EslestirmeTestleri(unittest.TestCase):
    def test_kavram_kanun_basliginda_butun_olarak_aranir(self):
        indeks = BM25Indeksi(ornek_kayitlar())
        self.assertEqual([parca["anahtar"] for parca in indeks.baslik_eslesmeleri("hakaret")], ["TCK 125"])
        self.assertEqual(indeks.baslik_eslesmeleri("ceza"), [])

    def test_yildizli_ifade_yalnizca_kelime_basinda_eslesir(self):
        sozluk = {"çaldı*": "hırsızlık", "küfür": "hakaret"}
        self.assertEqual(halk_dili_kavramlari("Cüzdanımı çaldılar ve küfür etti", sozluk), ["hırsızlık", "hakaret"])
        self.assertEqual(halk_dili_kavramlari("Bugün çalıştım, küfürbaz değilim", sozluk), [])

    def test_turkce_buyuk_harf_ve_resmi_terim(self):
        self.assertEqual(turkce_kucuk_harf("İNTERNET IRZ"), "internet ırz")
        sozluk = {"internet*": "bilişim", "meşru müdafaa": "meşru savunma"}
        self.assertEqual(halk_dili_kavramlari("İnternetten aldım", sozluk), ["bilişim"])
        self.assertEqual(resmi_terime_cevir("Meşru Müdafaa", sozluk), "meşru savunma")
        self.assertEqual(resmi_terime_cevir("hırsızlık", sozluk), "hırsızlık")

    def test_resmi_terim_baska_kavrama_cevrilmez(self):
        sozluk = {"rüşvet": "yolsuzluk", "çorba parası": "rüşvet"}
        self.assertEqual(resmi_terime_cevir("Rüşvet", sozluk), "Rüşvet")
        self.assertEqual(resmi_terime_cevir("çorba parası", sozluk), "rüşvet")

    def test_ornekleme_ayarlari_bos_degerleri_gondermez(self):
        self.assertEqual(ornekleme_ayarlari("", ""), {})
        self.assertEqual(ornekleme_ayarlari("0.95", "64"), {"top_p": 0.95, "top_k": 64})


class CezaTablosuTestleri(unittest.TestCase):
    KAYITLAR = {
        "documents": [
            "Türk Ceza Kanunu Madde 86\nBaşlık: Kasten Yaralama\nKonu: Vücut\n\n"
            "(1) Kasten başkasının vücuduna acı veren kişi, bir yıl altı aydan üç yıla kadar hapis cezası ile cezalandırılır.\n"
            "(2) (Ek fıkra: 31/3/2005 – 5328/4 md.) Etkinin hafif olması hâlinde, mağdurun şikâyeti üzerine, "
            "altı aydan bir yıl altı aya kadar hapis veya adlî para cezasına hükmolunur.",
            "CMK metni beş yıldan on yıla kadar",
        ],
        "metadatas": [
            {"kaynak_kodu": "TCK", "birim_no": "86", "mulga": False},
            {"kaynak_kodu": "CMK", "birim_no": "1", "mulga": False},
        ],
    }

    def test_fikra_bazinda_ceza_ve_sikayet_cikarilir(self):
        indeks = ceza_indeksi_olustur(self.KAYITLAR)
        self.assertEqual(list(indeks), ["TCK 86"])
        self.assertTrue(indeks["TCK 86"][0].startswith("86/1: "))
        self.assertIn("şikâyeti üzerine", indeks["TCK 86"][1])
        self.assertNotIn("Ek fıkra", indeks["TCK 86"][1])

    def test_tablo_yalnizca_bulunan_maddeler_icin(self):
        indeks = ceza_indeksi_olustur(self.KAYITLAR)
        self.assertEqual(ceza_tablosu(["CMK 1"], indeks), "")
        self.assertIn("TCK 86/2", ceza_tablosu(["TCK 86"], indeks))

    def test_yaziyla_ve_rakamla_aralik_ayni_sayilir(self):
        araliklar = araliklari_bul("bir yıl altı aydan üç yıla kadar; 18 aydan 3 yıla kadar")
        self.assertEqual(araliklar[0][1], araliklar[1][1])

    def test_kaynakta_olmayan_aralik_isaretlenir(self):
        kaynak = self.KAYITLAR["documents"][0]
        eksikler = kaynaksiz_araliklar("altı aydan bir yıl altı aya kadar ve 6 aydan 2 yıla kadar", kaynak)
        self.assertEqual(eksikler, ["6 aydan 2 yıla kadar"])
        self.assertIn("Otomatik kontrol", aralik_uyarisi(eksikler))
        self.assertEqual(aralik_uyarisi([]), "")

    def test_tek_sinir_ve_rakamli_aralik_kontrol_edilir(self):
        kaynak = "(1) ... bir yıldan üç yıla kadar hapis cezası verilir. İki yıl veya daha az süreyle hapis."
        yanit = "Şantaj (1-3 yıl), üç yıla kadar, 2 yıla kadar; ayrıca 2-5 yıl ve beş yıla kadar."
        self.assertEqual(kaynaksiz_araliklar(yanit, kaynak), ["2-5 yıl", "beş yıla kadar"])

    def test_ondalikli_sure_tek_parca_okunur(self):
        self.assertEqual(araliklari_bul("1,5 yıldan 4,5 yıla kadar"), [("1,5 yıldan 4,5 yıla kadar", (540, 1620))])
        self.assertEqual(kaynaksiz_araliklar("4,5 yıla kadar", "bir yıldan beş yıla kadar"), ["4,5 yıla kadar"])

    def test_kanuni_alt_sinirdan_turetilen_aralik_kabul_edilir(self):
        kaynak = (
            "(1) ... üç yıldan on yıla kadar hapis cezası verilir. Ancak, (f) bendinde hapis cezasının "
            "alt sınırı dört yıldan, adli para cezasının miktarı menfaatin iki katından az olamaz."
        )
        yanit = "158/1-f: 4 yıldan 10 yıla kadar; yanlış örnek: 4 yıldan 12 yıla kadar"
        self.assertEqual(kaynaksiz_araliklar(yanit, kaynak), ["4 yıldan 12 yıla kadar"])

    def test_bitisik_yazilan_sayilar_okunur(self):
        kaynak = "müebbet hapis cezası yerine on yıldan onsekiz yıla kadar; on yıldan onbeş yıla kadar hapis"
        self.assertEqual(araliklari_bul("on yıldan onbeş yıla kadar")[0][1], (3600, 5400))
        self.assertEqual(kaynaksiz_araliklar("10 yıldan 18 yıla kadar ve 10 yıldan 15 yıla kadar", kaynak), [])

    def test_oranla_turetilen_aralik_kabul_edilir(self):
        artirim = "(1) ... dört aydan iki yıla kadar hapis cezası. (2) ... birinci fıkraya göre belirlenen ceza, yarı oranında artırılır."
        yanit = "89/2-b ile 6 aydan 3 yıla kadar; yanlış örnek: 6 aydan 4 yıla kadar, ayrıca 3 yıla kadar"
        self.assertEqual(kaynaksiz_araliklar(yanit, artirim), ["6 aydan 4 yıla kadar"])

        indirim = "(1) ... dört yıldan oniki yıla kadar hapis. (4) ... verilecek ceza yarı oranında indirilir."
        self.assertEqual(kaynaksiz_araliklar("iki yıldan altı yıla kadar", indirim), [])

        oransiz = "(1) ... dört yıldan oniki yıla kadar hapis cezası ile cezalandırılır."
        self.assertEqual(kaynaksiz_araliklar("iki yıldan altı yıla kadar", oransiz), ["iki yıldan altı yıla kadar"])

    def test_sikayet_satiri_madde_siniri_asilsa_da_kalir(self):
        satirlar = [f"142/{no}: ceza cümlesi" for no in range(1, 6)] + ["142/6: şikâyet aranmaz."]
        secilenler = madde_satirlarini_sec(satirlar)
        self.assertEqual(len(secilenler), 5)
        self.assertEqual(secilenler[-1], "142/6: şikâyet aranmaz.")

    def test_hakaret_icin_sikayet_maddesi_tabloya_eklenir(self):
        indeks = {
            "TCK 125": ["125/1: üç aydan iki yıla kadar hapis cezası ile cezalandırılır."],
            "TCK 131": ["131/1: hakaret suçunun soruşturulması mağdurun şikayetine bağlıdır.", "131/2: ceza diğer cümle"],
        }
        tablo = ceza_tablosu(["TCK 125"], indeks)
        self.assertIn("TCK 131/1 (yalnızca TCK 125, 127, 129, 130 için):", tablo)
        self.assertNotIn("131/2", tablo)

    def test_kisisel_veri_suclarina_sikayet_kapsami_yayilmaz(self):
        indeks = {
            "TCK 134": ["134/1: bir yıldan üç yıla kadar hapis cezası ile cezalandırılır."],
            "TCK 136": ["136/1: iki yıldan dört yıla kadar hapis cezası ile cezalandırılır."],
            "TCK 139": ["139/1: Kişisel verilerin kaydedilmesi ... hariç, bu bölümde yer alan suçların soruşturulması şikayete bağlıdır."],
        }
        self.assertNotIn("TCK 139", ceza_tablosu(["TCK 136"], indeks))
        self.assertIn("TCK 139/1 (yalnızca TCK 132, 133, 134 için):", ceza_tablosu(["TCK 134"], indeks))
        self.assertIn("TCK 139/1 (yalnızca TCK 132, 133, 134 için):", ceza_tablosu(["TCK 136", "TCK 139"], indeks))


@unittest.skipUnless(KUTUPHANELER_KURULU, "FastAPI uc testleri icin proje kutuphaneleri gerekli")
class ApiUcuTestleri(unittest.IsolatedAsyncioTestCase):
    @classmethod
    def setUpClass(cls):
        os.environ["HF_HUB_OFFLINE"] = "1"
        os.environ["HF_HUB_DISABLE_TELEMETRY"] = "1"
        os.environ["ANONYMIZED_TELEMETRY"] = "False"
        import main
        cls.app = main.app

    async def istek_gonder(self, durum, govde):
        import httpx
        with patch.object(self.app, "state", durum):
            tasima = httpx.ASGITransport(app=self.app)
            async with httpx.AsyncClient(transport=tasima, base_url="http://localhost") as istemci:
                return await istemci.post("/api/v1/analyze/stream", json=govde)

    async def test_sse_protokolu(self):
        durum, _ = sahte_durum()
        yanit = await self.istek_gonder(durum, {"soru": "Örnek olay anlatımı"})

        self.assertEqual(yanit.status_code, 200)
        self.assertIn("text/event-stream", yanit.headers["content-type"])
        olaylar = [json.loads(satir[6:]) for satir in yanit.text.splitlines() if satir.startswith("data: ")]
        self.assertEqual(olaylar[0]["type"], "progress")
        self.assertEqual(olaylar[-1]["type"], "result")
        self.assertEqual(olaylar[-1]["mutalaa"], "Türkçe yanıt")

    async def test_gecersiz_soru_modele_gitmeden_reddedilir(self):
        durum, istek_at = sahte_durum()
        yanit = await self.istek_gonder(durum, {"soru": ""})
        self.assertEqual(yanit.status_code, 422)
        istek_at.assert_not_awaited()


if __name__ == "__main__":
    unittest.main()
