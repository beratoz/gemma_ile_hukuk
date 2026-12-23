"""Embedding modeli karsilastirmasi: ayni sorular, calisan API uzerinden uctan uca.

Kullanim (proje kokunden, API ve LM Studio acikken):
    python eval/embedding_karsilastirma.py calistir --etiket e5-base
    python eval/embedding_karsilastirma.py karsilastir e5-base gemma-300m gemma-2

"calistir" her soruyu --tekrar kez (varsayilan 2) gonderir; Asama 1 temperature 0.3
oldugu icin ayni soru farkli kaynaklar getirebilir. Sonuclar eval/sonuclar/ altina
<etiket>.json ve <etiket>.md olarak yazilir. "karsilastir" bu dosyalardan
KARSILASTIRMA.md uretir.

Yalnizca standart kutuphane kullanir.
"""

import argparse
import json
import os
import re
import time
import urllib.request
from datetime import datetime
from pathlib import Path

PROJE_KOKU = Path(__file__).resolve().parent.parent
SORU_DOSYASI = PROJE_KOKU / "eval" / "karsilastirma_sorulari.json"
SONUC_KLASORU = PROJE_KOKU / "eval" / "sonuclar"
ENV_DOSYASI = PROJE_KOKU / ".env"

VARSAYILAN_API = "http://127.0.0.1:8000"
VARSAYILAN_TEKRAR = 2
ISTEK_ZAMAN_ASIMI_SANIYESI = 660
OTOMATIK_KONTROL_ISARETI = "Otomatik kontrol"
ATIF_DESENI = re.compile(
    r"\b(TCK|CMK|CGT[İI]K)(?:'?n[ıi]n)?\s*(?:madde(?:si)?|m\.)?\s*(\d+)",
    re.IGNORECASE,
)


def env_oku() -> dict:
    """.env dosyasini basit anahtar=deger olarak okur (yalnizca kayit amacli)."""
    degerler = {}
    if not ENV_DOSYASI.is_file():
        return degerler

    for satir in ENV_DOSYASI.read_text(encoding="utf-8").splitlines():
        satir = satir.strip()
        if not satir or satir.startswith("#") or "=" not in satir:
            continue
        anahtar, deger = satir.split("=", 1)
        degerler[anahtar.strip()] = deger.strip()
    return degerler


def saglik_al(api_adresi: str) -> dict:
    with urllib.request.urlopen(f"{api_adresi}/health", timeout=10) as yanit:
        return json.loads(yanit.read().decode("utf-8"))


def analiz_et(api_adresi: str, soru: str, ek_soru: str = "", ek_bilgi: str = "") -> dict:
    """Soruyu SSE ucuna gonderir, olaylari toplayip tek bir sonuc sozlugune cevirir."""
    istek_verisi = {"soru": soru, "ek_soru_yanitlandi": False}
    if ek_soru:
        istek_verisi.update({"ek_soru": ek_soru, "ek_bilgi": ek_bilgi, "ek_soru_yanitlandi": True})
    govde = json.dumps(istek_verisi).encode("utf-8")
    istek = urllib.request.Request(
        f"{api_adresi}/api/v1/analyze/stream",
        data=govde,
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    sonuc = {
        "kavramlar": [],
        "kaynaklar": [],
        "mutalaa": "",
        "ek_soru": None,
        "hatalar": [],
    }
    parcalar = []
    baslangic = time.perf_counter()

    with urllib.request.urlopen(istek, timeout=ISTEK_ZAMAN_ASIMI_SANIYESI) as yanit:
        for ham_satir in yanit:
            satir = ham_satir.decode("utf-8").strip()
            if not satir.startswith("data: "):
                continue

            olay = json.loads(satir[len("data: "):])
            tur = olay.get("type")

            if tur == "sources":
                sonuc["kavramlar"] = olay.get("cikarilan_kavramlar", [])
                sonuc["kaynaklar"] = olay.get("bulunan_madde_numaralari", [])
            elif tur == "token":
                parcalar.append(olay.get("content", ""))
            elif tur == "result":
                sonuc["mutalaa"] = olay.get("mutalaa") or ""
                sonuc["ek_soru"] = olay.get("ek_soru")
            elif tur == "error":
                sonuc["hatalar"].append(olay.get("message", ""))

    if not sonuc["mutalaa"]:
        sonuc["mutalaa"] = "".join(parcalar)

    sonuc["sure_sn"] = round(time.perf_counter() - baslangic, 1)
    sonuc["otomatik_kontrol_uyarisi"] = OTOMATIK_KONTROL_ISARETI in sonuc["mutalaa"]
    return sonuc


def kaynak_maddeleri(kaynaklar: list[str]) -> set[str]:
    """Gerekce ve doktrin kayitlari ayni TCK maddesine aittir: "TCK_DOKTRIN 29" -> "TCK 29"."""
    maddeler = set()
    for kaynak in kaynaklar:
        maddeler.add(kaynak.replace("TCK_GEREKCE ", "TCK ").replace("TCK_DOKTRIN ", "TCK "))
    return maddeler


def yanittaki_atiflar(mutalaa: str) -> set[str]:
    """Mutalaada adi gecen maddeler: "TCK Madde 86/2", "CMK 231" -> {"TCK 86", "CMK 231"}."""
    atiflar = set()
    for kanun, numara in ATIF_DESENI.findall(mutalaa):
        kanun = kanun.upper().replace("İ", "I")
        atiflar.add(f"{kanun} {numara}")
    return atiflar


def kapsama_hesapla(beklenenler: list[str], kaynaklar: list[str], mutalaa: str = "") -> dict:
    """Kaynak kapsamasi (gerekce/doktrin dahil) ve yanitta atif yapilan beklenen maddeler."""
    maddeler = kaynak_maddeleri(kaynaklar)
    atiflar = yanittaki_atiflar(mutalaa)
    bulunanlar = [madde for madde in beklenenler if beklenen_var_mi(madde, maddeler)]
    eksikler = [madde for madde in beklenenler if not beklenen_var_mi(madde, maddeler)]
    return {
        "bulunan": bulunanlar,
        "eksik": eksikler,
        "oran": round(len(bulunanlar) / max(1, len(beklenenler)), 3),
        "yanitta": [madde for madde in beklenenler if beklenen_var_mi(madde, atiflar)],
    }


def beklenen_var_mi(beklenen: str, maddeler) -> bool:
    """"TCK 204|TCK 207" gibi alternatiflerden biri yeterlidir."""
    return any(secenek in maddeler for secenek in beklenen.split("|"))


def sonuc_kapsamasi(sonuc: dict) -> dict:
    """Kayittaki kapsamayi guncel kurallarla yeniden hesaplar (eski kayitlar da ayni olcuyle)."""
    return kapsama_hesapla(sonuc["beklenen"], sonuc["kaynaklar"], sonuc.get("mutalaa", ""))


def calistir(etiket: str, api_adresi: str, tekrar_sayisi: int, soru_dosyasi: Path = SORU_DOSYASI):
    sorular = json.loads(soru_dosyasi.read_text(encoding="utf-8"))
    env = env_oku()
    saglik = saglik_al(api_adresi)
    if saglik.get("status") != "ok":
        raise SystemExit(f"API hazır değil: {saglik}")

    kayit = {
        "etiket": etiket,
        "tarih": datetime.now().isoformat(timespec="seconds"),
        "embedding_modeli": env.get("EMBEDDING_MODEL_NAME"),
        "koleksiyon": env.get("COLLECTION_NAME"),
        "belge_sayisi": saglik.get("collection_doc_count"),
        "llm": env.get("LM_MODEL_NAME"),
        "kavram_dusunmesi": env.get("CONCEPT_REASONING_EFFORT", "none"),
        "mutalaa_dusunmesi": env.get("ANSWER_REASONING_EFFORT") or "varsayılan",
        "mutalaa_ornekleme": ornekleme_metni(env),
        "tekrar_sayisi": tekrar_sayisi,
        "sonuclar": [],
    }

    for soru in sorular:
        for tekrar in range(1, tekrar_sayisi + 1):
            print(f"[{etiket}] {soru['id']} — deneme {tekrar}/{tekrar_sayisi}...", flush=True)
            analiz = analiz_et(api_adresi, soru["soru"])
            yanitlanan_ek_soru = None

            # Sistem netlestirme sorusu sorduysa, soru dosyasindaki sabit ek bilgiyle bir kez yanitla
            if ek_soru_soruldu(analiz) and soru.get("ek_bilgi"):
                yanitlanan_ek_soru = analiz["ek_soru"]
                ilk_sure = analiz["sure_sn"]
                analiz = analiz_et(api_adresi, soru["soru"], yanitlanan_ek_soru, soru["ek_bilgi"])
                analiz["sure_sn"] = round(analiz["sure_sn"] + ilk_sure, 1)

            analiz["yanitlanan_ek_soru"] = yanitlanan_ek_soru
            kapsama = kapsama_hesapla(soru["beklenen"], analiz["kaynaklar"], analiz["mutalaa"])
            kayit["sonuclar"].append({
                "id": soru["id"],
                "soru": soru["soru"],
                "tekrar": tekrar,
                "beklenen": soru["beklenen"],
                "kapsama": kapsama,
                **analiz,
            })
            print(
                f"    {analiz['sure_sn']} sn, kapsama {len(kapsama['bulunan'])}/{len(soru['beklenen'])}, "
                f"yanıtta {len(kapsama['yanitta'])}/{len(soru['beklenen'])}, "
                f"eksik: {', '.join(kapsama['eksik']) or '-'}, hata: {len(analiz['hatalar'])}",
                flush=True,
            )

    SONUC_KLASORU.mkdir(parents=True, exist_ok=True)
    json_yolu = SONUC_KLASORU / f"{etiket}.json"
    json_yolu.write_text(json.dumps(kayit, indent=2, ensure_ascii=False), encoding="utf-8")
    (SONUC_KLASORU / f"{etiket}.md").write_text(rapor_yaz(kayit), encoding="utf-8")
    print(f"Kaydedildi: {json_yolu}")


def ek_soru_soruldu(sonuc: dict) -> bool:
    """Sistem arama yapmadan netlestirme sorusu sorduysa kapsama olculemez."""
    return bool(sonuc.get("ek_soru")) and not sonuc["kaynaklar"]


def ozet_hesapla(kayit: dict) -> dict:
    olculenler = [s for s in kayit["sonuclar"] if not ek_soru_soruldu(s)]
    kapsamalar = [sonuc_kapsamasi(s) for s in olculenler]
    toplam_beklenen = sum(len(s["beklenen"]) for s in olculenler)
    toplam_bulunan = sum(len(k["bulunan"]) for k in kapsamalar)
    toplam_yanitta = sum(len(k["yanitta"]) for k in kapsamalar)
    return {
        "kapsama": toplam_bulunan / max(1, toplam_beklenen),
        "toplam_bulunan": toplam_bulunan,
        "toplam_beklenen": toplam_beklenen,
        "yanitta": toplam_yanitta / max(1, toplam_beklenen),
        "toplam_yanitta": toplam_yanitta,
        "ortalama_sure": sum(s["sure_sn"] for s in olculenler) / max(1, len(olculenler)),
        "hatali_deneme": sum(1 for s in olculenler if s["hatalar"]),
        "otomatik_kontrol": sum(1 for s in olculenler if s["otomatik_kontrol_uyarisi"]),
        "ek_soru": len(kayit["sonuclar"]) - len(olculenler),
        "deneme_sayisi": len(kayit["sonuclar"]),
    }


def ayar_oku(env: dict, anahtar: str) -> str:
    """Once .env, yoksa ortam degiskeni (A/B denemesinde API ortam degiskeniyle baslatilir)."""
    return env.get(anahtar) or os.environ.get(anahtar, "")


def ornekleme_metni(env: dict) -> str:
    """Ornek: "sıcaklık 1.0, top_p 0.95, top_k 64"."""
    parcalar = [f"sıcaklık {ayar_oku(env, 'ANSWER_TEMPERATURE') or '0.1'}"]
    for anahtar, ad in (("ANSWER_TOP_P", "top_p"), ("ANSWER_TOP_K", "top_k")):
        deger = ayar_oku(env, anahtar)
        if deger:
            parcalar.append(f"{ad} {deger}")
    return ", ".join(parcalar)


def dusunme_metni(kayit: dict) -> str:
    """Eski kayitlarda alan yoksa o gunku varsayilan gecerliydi."""
    kavram = kayit.get("kavram_dusunmesi", "none")
    mutalaa = kayit.get("mutalaa_dusunmesi", "varsayılan")
    ornekleme = kayit.get("mutalaa_ornekleme", "sıcaklık 0.1")
    return f"kavram çıkarma `{kavram}`, mütalaa `{mutalaa}` ({ornekleme})"


def kapsama_hucresi(sonuc: dict) -> str:
    if ek_soru_soruldu(sonuc):
        return "ek soru"
    kapsama = sonuc_kapsamasi(sonuc)
    hucre = f"{len(kapsama['bulunan'])}/{len(sonuc['beklenen'])}"
    if sonuc.get("yanitlanan_ek_soru"):
        hucre += "*"
    return hucre


def rapor_yaz(kayit: dict) -> str:
    ozet = ozet_hesapla(kayit)
    satirlar = [
        f"# Test sonucu: {kayit['etiket']}",
        "",
        f"- Tarih: {kayit['tarih']}",
        f"- Embedding modeli: `{kayit['embedding_modeli']}`",
        f"- Koleksiyon: `{kayit['koleksiyon']}` ({kayit['belge_sayisi']} belge)",
        f"- LLM: `{kayit['llm']}`",
        f"- Düşünme: {dusunme_metni(kayit)}",
        f"- Tekrar: her soru {kayit['tekrar_sayisi']} kez",
        "",
        f"**Kaynak kapsaması:** {ozet['toplam_bulunan']}/{ozet['toplam_beklenen']} = {ozet['kapsama']:.0%} · "
        f"**Yanıtta atıf:** {ozet['toplam_yanitta']}/{ozet['toplam_beklenen']} = {ozet['yanitta']:.0%} · "
        f"**Ortalama süre:** {ozet['ortalama_sure']:.1f} sn · "
        f"**Hatalı deneme:** {ozet['hatali_deneme']} · "
        f"**Otomatik kontrol uyarısı:** {ozet['otomatik_kontrol']} · "
        f"**Ek soru (kapsamaya katılmadı):** {ozet['ek_soru']}",
        "",
        KAPSAMA_ACIKLAMASI,
        "",
        "| Soru | Deneme | Kaynakta / beklenen | Yanıtta | Kaynakta eksik | Süre (sn) |",
        "|---|---|---|---|---|---|",
    ]
    for sonuc in kayit["sonuclar"]:
        kapsama = sonuc_kapsamasi(sonuc)
        if ek_soru_soruldu(sonuc):
            eksik = "-"
            yanitta = "-"
        else:
            eksik = ", ".join(kapsama["eksik"]) or "-"
            yanitta = f"{len(kapsama['yanitta'])}/{len(sonuc['beklenen'])}"
        satirlar.append(
            f"| {sonuc['id']} | {sonuc['tekrar']} | {kapsama_hucresi(sonuc)} | {yanitta} | {eksik} | {sonuc['sure_sn']} |"
        )

    satirlar += ["", "---", "", "## Yanıtlar", ""]
    for sonuc in kayit["sonuclar"]:
        satirlar += [
            f"### {sonuc['id']} — deneme {sonuc['tekrar']}",
            "",
            f"**Soru:** {sonuc['soru']}",
            "",
            f"**Çıkarılan kavramlar:** {', '.join(sonuc['kavramlar']) or '-'}",
            "",
            f"**Bulunan kaynaklar:** {', '.join(sonuc['kaynaklar']) or '-'}",
            "",
        ]
        if sonuc["hatalar"]:
            satirlar += [f"**Hata:** {' | '.join(sonuc['hatalar'])}", ""]
        if ek_soru_soruldu(sonuc):
            satirlar += [f"**Sistem netleştirme sorusu sordu:** {sonuc['ek_soru']}", ""]
            continue
        if sonuc.get("yanitlanan_ek_soru"):
            satirlar += [
                f"**Netleştirme sorusu:** {sonuc['yanitlanan_ek_soru']} → sabit ek bilgiyle yanıtlandı.",
                "",
            ]
        satirlar += ["<details><summary>Mütalaa</summary>", "", sonuc["mutalaa"].strip(), "", "</details>", ""]

    return "\n".join(satirlar) + "\n"


KAPSAMA_ACIKLAMASI = (
    "Kaynak kapsaması: beklenen madde aramanın getirdiği kaynaklarda var mı "
    "(gerekçe ve doktrin kaydı da o maddeye sayılır). Yanıtta atıf: mütalaada o maddeye atıf yapılmış mı."
)
VARSAYILAN_RAPOR = "KARSILASTIRMA.md"
VARSAYILAN_BASLIK = "Embedding modeli karşılaştırması"
VARSAYILAN_ACIKLAMA = "Aynı sorular, aynı LLM; yalnızca embedding modeli ve koleksiyon değişiyor."


def karsilastir(etiketler: list[str], rapor_adi: str, baslik_metni: str, aciklama: str):
    kayitlar = []
    for etiket in etiketler:
        yol = SONUC_KLASORU / f"{etiket}.json"
        kayit = json.loads(yol.read_text(encoding="utf-8"))
        (SONUC_KLASORU / f"{etiket}.md").write_text(rapor_yaz(kayit), encoding="utf-8")
        kayitlar.append(kayit)

    baslik = "| | " + " | ".join(k["etiket"] for k in kayitlar) + " |"
    ayirici = "|---|" + "---|" * len(kayitlar)
    satirlar = [
        f"# {baslik_metni}",
        "",
        aciklama,
        "",
        "## Modeller",
        "",
    ]
    for kayit in kayitlar:
        satirlar.append(
            f"- **{kayit['etiket']}**: `{kayit['embedding_modeli']}` — koleksiyon `{kayit['koleksiyon']}`, "
            f"LLM `{kayit['llm']}`, düşünme: {dusunme_metni(kayit)}, {kayit['tarih']}"
        )

    ozetler = [ozet_hesapla(k) for k in kayitlar]
    satirlar += ["", "## Özet", "", baslik, ayirici]
    satirlar.append("| Kaynak kapsaması | " + " | ".join(
        f"{o['toplam_bulunan']}/{o['toplam_beklenen']} = {o['kapsama']:.0%}" for o in ozetler
    ) + " |")
    satirlar.append("| Yanıtta atıf | " + " | ".join(
        f"{o['toplam_yanitta']}/{o['toplam_beklenen']} = {o['yanitta']:.0%}" for o in ozetler
    ) + " |")
    satirlar.append("| Ortalama süre (sn) | " + " | ".join(f"{o['ortalama_sure']:.1f}" for o in ozetler) + " |")
    satirlar.append("| Hatalı deneme | " + " | ".join(str(o["hatali_deneme"]) for o in ozetler) + " |")
    satirlar.append("| Otomatik kontrol uyarısı | " + " | ".join(str(o["otomatik_kontrol"]) for o in ozetler) + " |")
    satirlar.append("| Ek soru (kapsamaya katılmadı) | " + " | ".join(str(o["ek_soru"]) for o in ozetler) + " |")

    satirlar += [
        "",
        "## Soru bazında kaynak kapsaması (deneme 1 / deneme 2 …)",
        "",
        KAPSAMA_ACIKLAMASI,
        "",
        "`*` = sistem netleştirme sorusu sordu, sabit ek bilgiyle yanıtlandı.",
        "",
        baslik,
        ayirici,
    ]
    soru_kimlikleri = list(dict.fromkeys(s["id"] for s in kayitlar[0]["sonuclar"]))
    for kimlik in soru_kimlikleri:
        hucreler = []
        for kayit in kayitlar:
            denemeler = [s for s in kayit["sonuclar"] if s["id"] == kimlik]
            hucre = " / ".join(kapsama_hucresi(s) for s in denemeler)
            eksikler = sorted({
                madde
                for s in denemeler
                if not ek_soru_soruldu(s)
                for madde in sonuc_kapsamasi(s)["eksik"]
            })
            if eksikler:
                hucre += f" (eksik: {', '.join(eksikler)})"
            hucreler.append(hucre)
        satirlar.append(f"| {kimlik} | " + " | ".join(hucreler) + " |")

    cikti = SONUC_KLASORU / rapor_adi
    cikti.write_text("\n".join(satirlar) + "\n", encoding="utf-8")
    print(f"Yazıldı: {cikti}")


def main():
    ayristirici = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    alt = ayristirici.add_subparsers(dest="komut", required=True)

    calistir_komutu = alt.add_parser("calistir", help="Soruları çalışan API'ye gönderip sonuçları kaydeder")
    calistir_komutu.add_argument("--etiket", required=True, help="Sonuç dosyasının adı, ör. e5-base")
    calistir_komutu.add_argument("--api", default=VARSAYILAN_API)
    calistir_komutu.add_argument("--tekrar", type=int, default=VARSAYILAN_TEKRAR)
    calistir_komutu.add_argument("--sorular", default=str(SORU_DOSYASI), help="Soru dosyası, ör. eval/danisma_sorulari.json")

    karsilastir_komutu = alt.add_parser("karsilastir", help="Kayıtlı sonuçlardan KARSILASTIRMA.md üretir")
    karsilastir_komutu.add_argument("etiketler", nargs="+")
    karsilastir_komutu.add_argument("--rapor", default=VARSAYILAN_RAPOR, help="Çıktı dosyasının adı")
    karsilastir_komutu.add_argument("--baslik", default=VARSAYILAN_BASLIK)
    karsilastir_komutu.add_argument("--aciklama", default=VARSAYILAN_ACIKLAMA)

    argumanlar = ayristirici.parse_args()
    if argumanlar.komut == "calistir":
        calistir(argumanlar.etiket, argumanlar.api.rstrip("/"), argumanlar.tekrar, Path(argumanlar.sorular))
    else:
        karsilastir(argumanlar.etiketler, argumanlar.rapor, argumanlar.baslik, argumanlar.aciklama)


if __name__ == "__main__":
    main()
