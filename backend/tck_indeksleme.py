"""ChromaDB indeksleme (FastAPI kapaliyken calistirin, ~5 dk).

Adimlar:
  1) .env'deki DATASETS_PATHS dosyalarini oku (TCK, gerekce, CMK, CGTIK, doktrin)
  2) Her kaydi ChromaDB belgesine cevir; uzun metinleri parcalara bol
  3) Embedding modeliyle vektorlestir ve tek koleksiyona yaz (kaynak_kodu metadata ile ayrilir)
     Onekler .env'deki EMBEDDING_QUERY_PREFIX / EMBEDDING_DOCUMENT_PREFIX ile degisir (varsayilan E5)
  4) Birkac ornek soruyla kontrol aramasi yap
"""

import json
import os

import chromadb
from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer

load_dotenv()

VERI_DOSYALARI = [yol.strip() for yol in os.getenv("DATASETS_PATHS", "").split(",") if yol.strip()]
CHROMA_YOLU = os.getenv("CHROMA_DB_PATH")
KOLEKSIYON_ADI = os.getenv("COLLECTION_NAME")
EMBEDDING_MODELI = os.getenv("EMBEDDING_MODEL_NAME", "intfloat/multilingual-e5-base")
SORGU_ONEKI = os.getenv("EMBEDDING_QUERY_PREFIX", "query: ")
BELGE_ONEKI = os.getenv("EMBEDDING_DOCUMENT_PREFIX", "passage: ")

VEKTOR_GRUP_BOYUTU = 32
YAZMA_GRUP_BOYUTU = 1000

PARCALAMA_ESIGI = 2200
PARCA_UZUNLUGU = 1800
PARCA_ORTUSMESI = 200

BILINEN_KAYNAKLAR = ("TCK", "CMK", "CGTIK", "TCK_GEREKCE", "TCK_DOKTRIN")

KONTROL_SORULARI = [
    ("Hırsızlık suçunun cezası nedir?", "TCK", 141),
    ("Birine hakaret ettim, cezası ne olur?", "TCK", 125),
    ("Şantaj nedir?", "TCK", 107),
    ("Tutuklama nedenleri nelerdir?", "CMK", 100),
    ("Yakalama nasıl yapılır?", "CMK", 90),
    ("Koşullu salıverme şartları?", "CGTIK", None),
]


def ayarlari_kontrol_et():
    zorunlu = {
        "DATASETS_PATHS": VERI_DOSYALARI,
        "CHROMA_DB_PATH": CHROMA_YOLU,
        "COLLECTION_NAME": KOLEKSIYON_ADI,
    }
    eksikler = [ad for ad, deger in zorunlu.items() if not deger]
    if eksikler:
        raise RuntimeError(f"Eksik .env değişkenleri: {', '.join(eksikler)}")


def metni_parcala(metin: str, parca_uzunlugu: int, ortusme: int) -> list[str]:
    """Kayan pencere ile parcalar; mumkunse nokta veya satir sonunda keser."""
    if len(metin) <= parca_uzunlugu:
        return [metin]

    parcalar = []
    baslangic = 0
    toplam = len(metin)
    while baslangic < toplam:
        bitis = min(baslangic + parca_uzunlugu, toplam)

        if bitis < toplam:
            son_nokta = metin.rfind(".", baslangic, bitis)
            son_satir = metin.rfind("\n", baslangic, bitis)
            kesme_yeri = max(son_nokta, son_satir)
            if kesme_yeri > baslangic + parca_uzunlugu // 2:
                bitis = kesme_yeri + 1

        parcalar.append(metin[baslangic:bitis].strip())
        if bitis >= toplam:
            break
        baslangic = bitis - ortusme

    return [parca for parca in parcalar if parca]


def kayitlari_oku() -> list[dict]:
    print("=" * 70)
    print(f"INDEKSLEME — {len(VERI_DOSYALARI)} kaynak yüklenecek")
    print("=" * 70)

    tum_kayitlar = []
    for yol in VERI_DOSYALARI:
        if not os.path.isfile(yol):
            print(f"  UYARI: {yol} bulunamadı, atlandı.")
            continue
        with open(yol, "r", encoding="utf-8") as dosya:
            kayitlar = json.load(dosya)
        print(f"  {os.path.basename(yol)}: {len(kayitlar)} kayıt")
        tum_kayitlar.extend(kayitlar)

    print(f"\nToplam {len(tum_kayitlar)} ham kayıt yüklendi.\n")
    return tum_kayitlar


def kaynak_kodunu_bul(kayit: dict) -> str:
    """Yeni semada kaynak_kodu vardir; eski TCK semasinda id onekinden veya kanun_no'dan bulunur."""
    if kayit.get("kaynak_kodu"):
        return str(kayit["kaynak_kodu"])

    kimlik = str(kayit.get("id") or "")
    onek = kimlik.split("-")[0].upper() if "-" in kimlik else ""
    if onek in BILINEN_KAYNAKLAR:
        return onek

    return "TCK"


def metadata_olustur(kayit: dict, metin: str) -> dict:
    """ChromaDB metadata'si. Eski sema (madde_no, kanun) ve yeni sema (birim_no, kaynak_adi) desteklenir."""
    return {
        "kaynak_kodu": kaynak_kodunu_bul(kayit),
        "kaynak_tipi": str(kayit.get("kaynak_tipi") or "kanun"),
        "kaynak_adi": str(kayit.get("kaynak_adi") or kayit.get("kanun") or ""),
        "kaynak_no": str(kayit.get("kaynak_no") or kayit.get("kanun_no") or ""),
        "birim_no": str(kayit.get("birim_no") or kayit.get("madde_no") or ""),
        "baslik": str(kayit.get("baslik") or "")[:200],
        "konu": str(kayit.get("konu") or ""),
        "kitap": str(kayit.get("kitap") or ""),
        "kisim": str(kayit.get("kisim") or ""),
        "bolum": str(kayit.get("bolum") or ""),
        "hiyerarsi": str(kayit.get("hiyerarsi") or "")[:300],
        "mulga": bool(kayit.get("mulga", False)),
        "karakter_sayisi": int(kayit.get("karakter_sayisi") or len(metin)),
    }


def belgeleri_hazirla(kayitlar: list[dict]) -> dict[str, list]:
    """Kayitlari ChromaDB'ye yazilacak kimlik, metin ve metadata listelerine cevirir."""
    belgeler = {"kimlikler": [], "metinler": [], "vektor_metinleri": [], "metadatalar": []}
    bos_kayit = 0
    mulga_kayit = 0
    parcalanan_kayit = 0

    for kayit in kayitlar:
        metin = kayit.get("embedding_text") or kayit.get("metin") or ""
        if not metin.strip():
            bos_kayit += 1
            continue

        if kayit.get("mulga", False):
            mulga_kayit += 1

        kaynak = kayit.get("kaynak_kodu", "UNK")
        numara = kayit.get("birim_no", "?")
        temel_kimlik = kayit.get("id") or f"{kaynak}-m{numara}"
        metadata = metadata_olustur(kayit, metin)

        if len(metin) > PARCALAMA_ESIGI:
            parcalar = metni_parcala(metin, PARCA_UZUNLUGU, PARCA_ORTUSMESI)
        else:
            parcalar = [metin]

        if len(parcalar) > 1:
            parcalanan_kayit += 1

        for sira, parca in enumerate(parcalar, start=1):
            if len(parcalar) == 1:
                kimlik = temel_kimlik
            else:
                kimlik = f"{temel_kimlik}-c{sira}"

            belgeler["kimlikler"].append(kimlik)
            belgeler["metinler"].append(parca)
            belgeler["vektor_metinleri"].append(BELGE_ONEKI + parca)
            belgeler["metadatalar"].append({**metadata, "chunk_no": sira, "chunk_toplam": len(parcalar)})

    print(f"Boş atlanan kayıt: {bos_kayit}")
    print(f"Mülga kayıt (metadata'da işaretli): {mulga_kayit}")
    print(f"Chunking uygulanan kayıt: {parcalanan_kayit}")
    print(f"Indekslenecek toplam doküman: {len(belgeler['kimlikler'])}\n")
    return belgeler


def bos_koleksiyon_olustur():
    istemci = chromadb.PersistentClient(path=CHROMA_YOLU)
    try:
        istemci.delete_collection(name=KOLEKSIYON_ADI)
        print(f"Eski '{KOLEKSIYON_ADI}' koleksiyonu silindi.")
    except Exception:
        print("Yeni koleksiyon oluşturuluyor (eskisi yoktu).")

    koleksiyon = istemci.create_collection(name=KOLEKSIYON_ADI, metadata={"hnsw:space": "cosine"})
    print(f"'{KOLEKSIYON_ADI}' koleksiyonu hazır.\n")
    return koleksiyon


def koleksiyona_yaz(koleksiyon, belgeler: dict, vektorler: list):
    print("Veriler ChromaDB'ye yazılıyor...")
    toplam = len(belgeler["kimlikler"])
    for baslangic in range(0, toplam, YAZMA_GRUP_BOYUTU):
        bitis = min(baslangic + YAZMA_GRUP_BOYUTU, toplam)
        koleksiyon.add(
            ids=belgeler["kimlikler"][baslangic:bitis],
            embeddings=vektorler[baslangic:bitis],
            documents=belgeler["metinler"][baslangic:bitis],
            metadatas=belgeler["metadatalar"][baslangic:bitis],
        )
    print(f"{koleksiyon.count()} doküman başarıyla kaydedildi.\n")


def kontrol_aramasi_yap(model, koleksiyon):
    print("=" * 70)
    print("DOĞRULAMA TESTLERİ (mülga maddeler hariç)")
    print("=" * 70)

    for soru, beklenen_kaynak, beklenen_no in KONTROL_SORULARI:
        vektor = model.encode(SORGU_ONEKI + soru, normalize_embeddings=True).tolist()
        sonuc = koleksiyon.query(query_embeddings=[vektor], n_results=5, where={"mulga": False})

        bulunanlar = []
        for meta in sonuc["metadatas"][0]:
            bulunanlar.append((meta.get("kaynak_kodu"), meta.get("birim_no"), meta.get("baslik", "")[:40]))

        if beklenen_no is None:
            isaret = "?"
        else:
            bulundu = any(
                kaynak == beklenen_kaynak and numara == str(beklenen_no)
                for kaynak, numara, _ in bulunanlar
            )
            isaret = "✓" if bulundu else "✗"

        print(f"\n{isaret} Soru: {soru}")
        print(f"   Beklenen: {beklenen_kaynak} {beklenen_no}")
        for kaynak, numara, baslik in bulunanlar:
            print(f"   {kaynak} m.{numara} — {baslik}")


def main():
    ayarlari_kontrol_et()
    kayitlar = kayitlari_oku()

    print(f"Embedding modeli yükleniyor: {EMBEDDING_MODELI}")
    model = SentenceTransformer(EMBEDDING_MODELI, device="cpu", local_files_only=True)
    print("Model hazır.\n")

    koleksiyon = bos_koleksiyon_olustur()
    belgeler = belgeleri_hazirla(kayitlar)

    print(f"{len(belgeler['vektor_metinleri'])} doküman vektörleştiriliyor...")
    vektorler = model.encode(
        belgeler["vektor_metinleri"],
        batch_size=VEKTOR_GRUP_BOYUTU,
        show_progress_bar=True,
        convert_to_numpy=True,
        normalize_embeddings=True,
    ).tolist()
    print("Vektörleştirme tamamlandı.\n")

    koleksiyona_yaz(koleksiyon, belgeler, vektorler)
    kontrol_aramasi_yap(model, koleksiyon)
    print("\n✓ Multi-corpus indeksleme tamamlandı. FastAPI'yi başlatabilirsin.")


if __name__ == "__main__":
    main()
