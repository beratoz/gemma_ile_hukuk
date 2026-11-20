"""Docker ilk kurulumu: yalnizca E5 embedding modelini indirir (Gemma indirilmez) ve indeksler."""

import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

MODEL_ID = "intfloat/multilingual-e5-base"
MODEL_SURUMU = "d128750597153bb5987e10b1c3493a34e5a4502a"
MODEL_DOSYALARI = [
    "1_Pooling/config.json",
    "config.json",
    "model.safetensors",
    "modules.json",
    "sentence_bert_config.json",
    "sentencepiece.bpe.model",
    "special_tokens_map.json",
    "tokenizer.json",
    "tokenizer_config.json",
]


def veri_imzasi_hesapla() -> str:
    """Model surumu ve veri dosyalarindan bir imza uretir; veri degisirse imza da degisir."""
    imza = hashlib.sha256(MODEL_SURUMU.encode())
    for yol_metni in os.environ["DATASETS_PATHS"].split(","):
        yol = Path(yol_metni.strip())
        icerik = yol.read_bytes()
        kayitlar = json.loads(icerik)
        if not isinstance(kayitlar, list) or not kayitlar:
            raise RuntimeError("Kaynak veri boş veya geçersiz.")
        imza.update(yol.name.encode())
        imza.update(icerik)
    return imza.hexdigest()


def e5_modelini_hazirla():
    from huggingface_hub import snapshot_download

    print("E5 önbelleği hazırlanıyor (ilk kurulum yaklaşık 1,13 GB). Gemma indirilmez.", flush=True)
    try:
        model_klasoru = snapshot_download(MODEL_ID, revision=MODEL_SURUMU, local_files_only=True)
        eksik_dosya_var = not all((Path(model_klasoru) / dosya).is_file() for dosya in MODEL_DOSYALARI)
        if eksik_dosya_var:
            raise FileNotFoundError("Eksik E5 dosyaları")
    except (OSError, ValueError):
        model_klasoru = snapshot_download(MODEL_ID, revision=MODEL_SURUMU, allow_patterns=MODEL_DOSYALARI)

    beklenen_klasor = Path(os.environ["EMBEDDING_MODEL_NAME"]).resolve()
    if Path(model_klasoru).resolve() != beklenen_klasor:
        raise RuntimeError("E5 model yolu yapılandırmayla eşleşmiyor.")


def main():
    import chromadb

    veritabani = Path(os.environ["CHROMA_DB_PATH"])
    tamamlandi_dosyasi = veritabani / ".docker-setup-complete"
    istemci = chromadb.PersistentClient(path=str(veritabani))
    koleksiyon_adi = os.environ["COLLECTION_NAME"]
    mevcut_koleksiyonlar = {koleksiyon.name for koleksiyon in istemci.list_collections()}
    imza = veri_imzasi_hesapla()

    if koleksiyon_adi in mevcut_koleksiyonlar:
        belge_sayisi = istemci.get_collection(koleksiyon_adi).count()
        imza_uyuyor = tamamlandi_dosyasi.exists() and tamamlandi_dosyasi.read_text().strip() == imza
        if not imza_uyuyor or not belge_sayisi:
            raise RuntimeError(
                "Mevcut/yarım veya farklı kaynaklara ait indeks korunuyor. "
                "Temiz bir Docker volume ile hazırlayın."
            )
        print(f"İndeks hazır: {belge_sayisi} kayıt. Yeniden indeksleme yapılmadı.", flush=True)

    e5_modelini_hazirla()

    if koleksiyon_adi not in mevcut_koleksiyonlar:
        ortam = dict(os.environ, HF_HUB_OFFLINE="1")
        subprocess.run([sys.executable, "tck_indeksleme.py"], env=ortam, check=True)
        if istemci.get_collection(koleksiyon_adi).count() == 0:
            raise RuntimeError("İndeksleme tamamlandı fakat koleksiyon boş.")
        tamamlandi_dosyasi.write_text(imza + "\n", encoding="utf-8")

    print("Hazır. docker compose up -d komutunu çalıştırabilirsiniz.", flush=True)


if __name__ == "__main__":
    main()
