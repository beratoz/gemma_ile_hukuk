"""Usul ozeti: sikayet, uzlastirma, onodeme ve dava zamanasimi (stdlib).

Bu bilgiler LLM'den degil, dogrudan kanun metninden kurallarla cikarilir.
Kucuk modelin en cok hata yaptigi konu usul oldugu icin panel bu tabloyu
mutalaanin yaninda ayrica gosterir.
"""

from __future__ import annotations

import re

from mevzuat import MevzuatDeposu
from penalties import CUMLE_SONU, SURE, araliklari_bul, gune_cevir, metni_temizle

ILK_OZEL_HUKUM = 76
SONDAKI_DIPNOT = re.compile(r"(?<=\.)\d+(?:\s\d+)*$")
YIL_GUN = 360

YAPTIRIM = re.compile(r"hapis|adl[îi] para", re.IGNORECASE)
CEZA_CUMLESI = re.compile(
    r"hapis|adl[îi] para|artırılır|indirilir|cezalandırılır|hükmolunur|ceza verilmez",
    re.IGNORECASE,
)
SIKAYET_KOSULU = re.compile(
    r"ş[iı]k[aâ]yet[iî]?\s+(?:üzerine|h[aâ]linde)|ş[iı]k[aâ]yet(?:ine|e)\s+bağlı",
    re.IGNORECASE,
)

# Sikayet kosulu baska maddede duzenlenen suclar: {suc maddesi: (madde, fikra)}
SIKAYETI_BASKA_MADDEDE = {
    125: (131, 1),
    132: (139, 1),
    133: (139, 1),
    134: (139, 1),
}
# Hirsizlik amaciyla islenirse sikayet aranmaz (TCK 142/4)
HIRSIZLIK_ISTISNASI = {116, 151}

# CMK 253/3: sikayete bagli olsa bile uzlastirma disinda kalanlar
UZLASTIRMA_DISI = {102, 103, 104, 105, 125}
UZLASTIRMA_LISTESI = re.compile(r"b\)\s*Şikâyete bağlı olup olmadığına bakılmaksızın(.*?)suçları\.", re.DOTALL)
LISTE_MADDESI = re.compile(r"(?:^|\s)(\d{1,2})\.\s+(.*?)(?=\s\d{1,2}\.\s+[(A-ZÇĞİÖŞÜ]|$)", re.DOTALL)
MADDE_NUMARASI = re.compile(r"madde\s+(\d+)")

# TCK 75/6-a listesi
ONODEME_KAPSAMI = {
    98: "birinci fıkra",
    125: "üçüncü fıkranın (a) bendi hariç",
    171: "",
    182: "birinci fıkra",
    264: "birinci fıkra",
    278: "birinci ve ikinci fıkra",
}


# "bir yıla kadar hapis": alt siniri yazilmayan cezalar
YALNIZ_UST_SINIR = re.compile(rf"(?<![\wçğıöşü])({SURE})(?:a|e|ya|ye)\s+kadar\s+hapis", re.IGNORECASE)


# "on yıldan az olmamak üzere hapis": ust siniri yazilmayan cezalar
YALNIZ_ALT_SINIR = re.compile(rf"(?<![\wçğıöşü]){SURE}(?:dan|den)\s+(?:az|aşağı)\s+olmamak\s+üzere\s+hapis", re.IGNORECASE)
HAPIS_IFADESI = re.compile(r"\s+hapis(?:\s+veya\s+adl[îi]\s+para)?", re.IGNORECASE)
MUEBBET = re.compile(r"(?:ağırlaştırılmış\s+)?müebbet\s+hapis", re.IGNORECASE)


def ceza_ozeti(ceza_cumlesi: str) -> str:
    """"üç aydan iki yıla kadar hapis veya adlî para". Yalniz artirim/indirim cumlesiyse bos."""
    ozetler = []
    for ifade, _ in araliklari_bul(ceza_cumlesi):
        devami = ceza_cumlesi[ceza_cumlesi.index(ifade) + len(ifade):]
        hapis = HAPIS_IFADESI.match(devami)
        ozetler.append(ifade + (hapis.group(0) if hapis else ""))
    if not ozetler:
        ozetler = [eslesme.group(0) for eslesme in MUEBBET.finditer(ceza_cumlesi)]
    for desen in (YALNIZ_UST_SINIR, YALNIZ_ALT_SINIR):
        if not ozetler:
            ozetler = [eslesme.group(0) for eslesme in desen.finditer(ceza_cumlesi)]
    return "; ".join(dict.fromkeys(" ".join(ozet.split()) for ozet in ozetler))


def fikra_cumleleri(metin: str) -> list[str]:
    return [cumle.strip() for cumle in CUMLE_SONU.split(metni_temizle(metin)) if cumle.strip()]


def sikayet_bilgisi(depo: MevzuatDeposu, numara: int) -> dict:
    """Sikayet kosulunu, dayanagi olan cumlelerle birlikte dondurur."""
    dayanaklar = []

    def cumleleri_ekle(madde_no: int, yalniz_fikra: int | None = None):
        madde = depo.getir("TCK", madde_no)
        if madde is None:
            return
        for fikra in madde["fikralar"]:
            if yalniz_fikra is not None and fikra["no"] != yalniz_fikra:
                continue
            for cumle in fikra_cumleleri(fikra["metin"]):
                if SIKAYET_KOSULU.search(cumle):
                    dayanaklar.append({"madde": madde_no, "fikra": fikra["no"], "metin": cumle})

    cumleleri_ekle(numara)
    if numara in SIKAYETI_BASKA_MADDEDE:
        baska_madde, baska_fikra = SIKAYETI_BASKA_MADDEDE[numara]
        cumleleri_ekle(baska_madde, baska_fikra)

    istisna = ""
    if numara in HIRSIZLIK_ISTISNASI:
        istisna = "Hırsızlık amacıyla işlenirse şikâyet aranmaz (TCK 142/4)."

    return {"bagli": bool(dayanaklar), "dayanaklar": dayanaklar, "istisna": istisna}


def uzlastirma_listesi(depo: MevzuatDeposu) -> dict[int, dict]:
    """CMK 253/1-b'de tek tek sayilan TCK maddeleri: {86: {"bent": 1, "metin": ...}}"""
    madde = depo.getir("CMK", 253)
    if madde is None:
        return {}

    metin = re.sub(r"\s+", " ", madde["metin"])
    bolum = UZLASTIRMA_LISTESI.search(metin)
    if bolum is None:
        return {}

    liste = {}
    for eslesme in LISTE_MADDESI.finditer(bolum.group(1)):
        ifade = metni_temizle(eslesme.group(2)).rstrip(" ,")
        for madde_no in MADDE_NUMARASI.findall(ifade):
            liste[int(madde_no)] = {"bent": int(eslesme.group(1)), "metin": ifade}
    return liste


def uzlastirma_bilgisi(numara: int, sikayet: dict, liste: dict[int, dict]) -> dict:
    if numara in UZLASTIRMA_DISI:
        return {"kapsamda": False, "dayanak": "CMK 253/3", "metin": "Kanun bu suçta uzlaştırmayı açıkça dışlıyor."}
    if numara in liste:
        kayit = liste[numara]
        return {"kapsamda": True, "dayanak": f"CMK 253/1-b-{kayit['bent']}", "metin": kayit["metin"]}
    if sikayet["bagli"]:
        return {
            "kapsamda": True,
            "dayanak": "CMK 253/1-a",
            "metin": "Yalnızca şikâyete bağlı hâlleri kapsamdadır.",
        }
    return {"kapsamda": False, "dayanak": "CMK 253/1", "metin": "Sayılan suçlar arasında değil."}


def onodeme_bilgisi(numara: int) -> dict | None:
    if numara not in ONODEME_KAPSAMI:
        return None
    return {"dayanak": "TCK 75/6-a", "kapsam": ONODEME_KAPSAMI[numara]}


def dava_zamanasimi(ceza_cumlesi: str) -> dict | None:
    """Cezanin ust sinirina gore olagan dava zamanasimi (TCK 66/1). Belirsizse None."""
    ust_sinirlar = [ust for _, (_, ust) in araliklari_bul(ceza_cumlesi)]
    if not ust_sinirlar:
        ust_sinirlar = [gune_cevir(sure) for sure in YALNIZ_UST_SINIR.findall(ceza_cumlesi)]
    if ust_sinirlar:
        ust_sinir = max(ust_sinirlar)
        if ust_sinir <= 5 * YIL_GUN:
            return {"yil": 8, "dayanak": "TCK 66/1-e"}
        if ust_sinir < 20 * YIL_GUN:
            return {"yil": 15, "dayanak": "TCK 66/1-d"}
        return {"yil": 20, "dayanak": "TCK 66/1-c"}

    metin = ceza_cumlesi.lower()
    if "ağırlaştırılmış müebbet" in metin:
        return {"yil": 30, "dayanak": "TCK 66/1-a"}
    if "müebbet" in metin:
        return {"yil": 25, "dayanak": "TCK 66/1-b"}
    return None


class UsulBilgisi:
    """Bir TCK maddesi icin usul ozetini hazirlar."""

    def __init__(self, depo: MevzuatDeposu, ceza_indeksi: dict[str, list[str]]):
        self.depo = depo
        self.ceza_indeksi = ceza_indeksi
        self.uzlastirma = uzlastirma_listesi(depo)

    def ozet(self, numara: int) -> dict | None:
        """Suc tanimlamayan maddeler (genel hukumler, cezasiz maddeler) icin None."""
        madde = self.depo.getir("TCK", numara)
        ceza_satirlari = [
            satir for satir in self.ceza_indeksi.get(f"TCK {numara}", [])
            if CEZA_CUMLESI.search(satir)
        ]
        if madde is None or numara < ILK_OZEL_HUKUM:
            return None
        if not any(YAPTIRIM.search(satir) for satir in ceza_satirlari):
            return None

        cezalar = []
        for satir in ceza_satirlari:
            etiket, _, metin = satir.partition(": ")
            metin = SONDAKI_DIPNOT.sub("", metin)
            _, _, fikra = etiket.partition("/")
            cezalar.append({
                "fikra": int(fikra) if fikra else None,
                "metin": metin,
                "kisa": ceza_ozeti(metin),
                "zamanasimi": dava_zamanasimi(metin),
            })

        sikayet = sikayet_bilgisi(self.depo, numara)
        return {
            "madde": numara,
            "baslik": madde["baslik"],
            "cezalar": cezalar,
            "sikayet": sikayet,
            "uzlastirma": uzlastirma_bilgisi(numara, sikayet, self.uzlastirma),
            "onodeme": onodeme_bilgisi(numara),
            "guncellik": self.depo.degisiklik_uyarilari("TCK", numara),
        }
