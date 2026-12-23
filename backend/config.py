"""Uygulama ayarlari. Degerler .env dosyasindan (veya ortam degiskenlerinden) okunur."""

import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

VERI_KLASORU = Path(__file__).resolve().parent.parent / "data"

CHROMA_YOLU = os.getenv("CHROMA_DB_PATH")
KOLEKSIYON_ADI = os.getenv("COLLECTION_NAME")
EMBEDDING_MODELI = os.getenv("EMBEDDING_MODEL_NAME")
ONTOLOJI_YOLU = os.getenv("ONTOLOGY_PATH")
KAYNAK_SAYISI = int(os.getenv("N_RESULTS", "8"))

VERI_DOSYALARI = [yol.strip() for yol in os.getenv("DATASETS_PATHS", "").split(",") if yol.strip()]
MEVZUAT_DURUMU_YOLU = os.getenv("LEGISLATION_STATUS_PATH", str(VERI_KLASORU / "mevzuat_durumu.json"))
PANEL_VERITABANI_YOLU = os.getenv("PANEL_DB_PATH", str(VERI_KLASORU / "panel.db"))
IZINLI_ADRESLER = [ad.strip() for ad in os.getenv("ALLOWED_HOSTS", "localhost,127.0.0.1").split(",") if ad.strip()]

LM_STUDIO_ADRESI = os.getenv("LM_STUDIO_BASE_URL")
LM_STUDIO_ANAHTARI = os.getenv("LM_STUDIO_API_KEY")
MODEL_ADI = os.getenv("LM_MODEL_NAME")

ZORUNLU_AYARLAR = {
    "CHROMA_DB_PATH": CHROMA_YOLU,
    "COLLECTION_NAME": KOLEKSIYON_ADI,
    "EMBEDDING_MODEL_NAME": EMBEDDING_MODELI,
    "LM_STUDIO_BASE_URL": LM_STUDIO_ADRESI,
    "LM_STUDIO_API_KEY": LM_STUDIO_ANAHTARI,
    "LM_MODEL_NAME": MODEL_ADI,
}

eksik_ayarlar = [ad for ad, deger in ZORUNLU_AYARLAR.items() if not deger]
if eksik_ayarlar:
    raise RuntimeError(f"Eksik .env değişkenleri: {', '.join(eksik_ayarlar)}")
