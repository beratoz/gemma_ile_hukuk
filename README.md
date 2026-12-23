# ⚖️ TCK Hukuk Asistanı — Multi-Corpus RAG Sistemi

> **Tamamen yerel** çalışan, **Türk Ceza Hukuku** alanında uzmanlaşmış bir RAG (Retrieval-Augmented Generation) tabanlı hukuki danışma asistanı.

Halk ağzıyla yazılmış olayları analiz eder, **5 farklı hukuki kaynaktan** (TCK, TCK Gerekçeleri, CMK, CGTİK, Genel Hükümler Doktrini) ilgili kanun maddelerini otomatik bulur ve profesyonel hukukçu metodolojisiyle **mütalaa** üretir. Tüm pipeline tamamen yereldir — veri internete çıkmaz.

---

## 🎯 Temel Özellikler

| Özellik | Açıklama |
|---|---|
| 🔒 **%100 Yerel** | Hiçbir veri internete çıkmaz |
| 📚 **Multi-Corpus** | 5 farklı kaynak, 1695+ doküman |
| 🧠 **Halk Dili Anlama** | 120 hukuki kavram, 594 halk dili eşlemesi (kök eşleşmesiyle: "çaldı*" → çaldılar) |
| ⚖️ **Ceza Tablosu ve Kontrol** | Fıkra bazında ceza/şikâyet tablosu; yanıttaki kaynaksız ceza aralıkları otomatik işaretlenir |
| 🔍 **4 Aşamalı Pipeline** | Tercüman → Multi-Query Retrieval → Eksik Suç Kontrolü → Mütalaa |
| 📐 **Hukuk Metodolojisi** | 5-adımlı per-suç analiz şablonu |
| ⚡ **Halüsinasyon Koruması** | Resmi başlıklar + hukuka aykırılık kontrolü + sıkı prompt mühendisliği |
| 🔎 **Hibrit Arama** | CPU üzerinde BM25 + çoklu vektör araması, RRF ile birleştirme |
| ⏳ **İlerleme ve Akan Yanıt** | Gerçek analiz aşamaları, geçen süre ve üretilen metnin anlık gösterimi |
| 🔗 **Atıf Denetimi** | Mütalaadaki her madde kanun verisiyle karşılaştırılır; olmayan madde/fıkra ve yanlış suç adı işaretlenir |
| 📋 **Usul Tablosu** | Ceza, şikâyet, uzlaştırma, önödeme ve zamanaşımı dil modeli kullanılmadan çıkarılır |
| 🗂️ **Dosya, Süre ve Mevzuat** | Dosya takibi, CMK süre hesaplayıcısı, beş kaynakta arama; kayıtlar bu bilgisayardaki SQLite dosyasında |
| ❓ **Sınırlı Ek Soru** | Kritik belirsizlikte olay başına en fazla bir soru; atlayarak devam edilebilir |

---

## 🏗️ Sistem Mimarisi

```
React Frontend (5173) → FastAPI RAG Engine (8000) → LM Studio / Gemma 4B (1234)
                                ↕
             ChromaDB (1695 doc) + SQLite (panel kayıtları)
```

| Katman | Teknoloji | Görev |
|---|---|---|
| **Frontend** | React 19, Vite, Tailwind CSS | Hukukçu paneli: analiz, dosya, mevzuat, süre |
| **RAG Engine** | Python, FastAPI, ChromaDB | 4-aşamalı hukuki analiz pipeline |
| **LLM** | LM Studio, Gemma 4 E2B | Yerel dil modeli (OpenAI-uyumlu API) |

> Ayrı bir API gateway yoktur: doğrulama (Pydantic), CORS ve SSE doğrudan FastAPI'dedir. Docker'da Nginx arayüzü sunar ve `/api/` isteklerini FastAPI'ye iletir. Önceki Java ve .NET gateway'leri yalnızca proxy görevi gördüğü için kaldırılmıştır.

---

## 🔧 4-Aşamalı RAG Pipeline

**Aşama 1 — Tercüman:** Halk ağzındaki soruyu hukuki kavramlara çevirir. Özel ontoloji ile zenginleştirir (`"küfür"` → `"hakaret"`, `"ofisime daldı"` → `"işyeri dokunulmazlığı"`). Aynı model çağrısında, yalnızca kritik belirsizlik varsa tek kısa ek soru önerebilir. Yanıt veya atlama sonrasında tekrar soru sorulmaz.

Kısa, açık madde sorularında modelden suç adı tahmin etmesi istenmez; orijinal madde referansı aramaya aktarılır. Kavram çıkarma ve eksik suç kontrolünde `reasoning_effort=none` kullanılır; nihai mütalaanın düşünme ayarı korunur.

**Aşama 2 — Hibrit Multi-Query Retrieval:** Orijinal soru ve kavramlar için ChromaDB vektör araması ile BM25 kelime aramasını RRF üzerinden birleştirir. Mülga maddeler iki kanalda da dışlanır. Açık madde referansları önceliklendirilir; aynı maddenin parçaları aynı sıralamada fazladan oy almaz. BM25 mevcut veritabanından açılışta oluşturulur; ek paket/model veya yeniden indeksleme gerektirmez. Veri değiştirildiğinde API yeniden başlatılmalıdır.

BM25 başlık alanına ek ağırlık verir ve sonuç sınırını parçalara değil farklı maddelere uygular; uzun gerekçe metinleri diğer maddelerin bütün sıralarını tüketmez.

**Aşama 2.5 — Eksik Suç Kontrolü:** Mini LLM çağrısı ile gözden kaçan suç tiplerini tespit eder, gerekirse ek retrieval yapar.

**Aşama 3 — Mütalaa:** 5-adımlı per-suç metodoloji: Fiil → Hukuki Nitelendirme → Maddi Unsur → Hukuka Aykırılık Kontrolü → Ceza ve Sonuç. İçtima değerlendirmesi ve pratik sonuç ekler. Yanıt SSE ile FastAPI → tarayıcı boyunca parça parça aktarılır. Durdurma veya sohbet silme, istemci bağlantısını ve model akışını kapatır; yarıda kalan yanıt etiketlenir.

---

## 📚 Veri Kaynakları

| Kaynak | Doküman | Açıklama |
|---|---|---|
| **TCK** | 364 | Türk Ceza Kanunu (5237 sayılı) |
| **TCK_GEREKCE** | 487 | TCK madde gerekçeleri |
| **CMK** | 407 | Ceza Muhakemesi Kanunu (5271 sayılı) |
| **CGTİK** | 231 | Ceza ve Güvenlik Tedbirlerinin İnfazı Hakkında Tüzük |
| **TCK_DOKTRİN** | 206 | Genel Hükümler Doktrini |
| **TOPLAM** | **1695** | Tek ChromaDB koleksiyonunda |

> Docker kurulumu yerel sistemle aynı beş JSON kaynağını ve ontolojiyi kullanır. Toplam 1259 ham kayıt, uzun metinler parçalandığında 1695 RAG belgesine dönüşür. PDF'ler, ham kaynaklar ve mevcut yerel ChromaDB repoya/imaja alınmaz; indeks JSON'lardan ayrı Docker volume'unda oluşturulur.

---

## 🔧 Teknoloji Stack

| Katman | Teknolojiler |
|---|---|
| **RAG Engine** | Python 3.11, FastAPI, ChromaDB, sentence-transformers (multilingual-e5-base), OpenAI SDK |
| **Frontend** | React 19, Vite, Tailwind CSS, Fetch / SSE |
| **LLM** | LM Studio, Gemma 4 E2B (Q4_K_M, yerel dosya yaklaşık 4,41 GB) |

---

## 📋 Gereksinimler

| Bileşen | Sürüm |
|---|---|
| **Python** | 3.11+ |
| **Node.js** | 20+ |
| **LM Studio** | En güncel |
| **GPU (önerilen)** | NVIDIA 4 GB+ VRAM |

---

## 🚀 Kurulum ve Çalıştırma

### Docker ile (Gemma kullanıcı bilgisayarında)

Docker Desktop'ı **Linux containers** modunda açın. Bu kurulum Windows/Linux x64 içindir; Python embedding servisi CPU kullanır. Python veya Node'u bilgisayara ayrıca kurmanız gerekmez.

1. LM Studio'yu kurun, Gemma modelini kendiniz indirin/yükleyin ve **Developer → Local Server** üzerinden sunucuyu 1234 portunda açın. Docker'dan erişim için LM Studio'da **Serve on Local Network** seçeneğini açmanız gerekebilir. Güvenlik duvarında erişimi yerel bilgisayar/Docker ile sınırlayın.
2. Bu repoyu indirin ve kök klasörde aşağıdaki ilk hazırlık komutunu çalıştırın:

```bash
docker compose run --build --rm setup
docker compose up --build -d
```

Tarayıcıda **http://localhost:8088** adresini açın. Gemma'nın LM Studio API model kimliği farklıysa `.env` dosyasında `DOCKER_LM_MODEL_NAME` değerini düzenleyin (örnekler `.env.example` içinde). Docker varsayılanlarıyla `.env` oluşturmak zorunlu değildir; mevcut yerel `.env` dosyanızı değiştirmeyin. İsteğe bağlı `DOCKER_WEB_PORT` arayüz portunu değiştirir.

İlk `setup` komutu yalnızca **E5 arama modelini (~1,13 GB)** indirir ve beş JSON kaynağının tamamını indeksler. Gemma indirilmez, hiçbir model imaja gömülmez. E5 ve oluşturulan ChromaDB ayrı Docker volume'larında kalır; tekrar hazırlıkta tamamlanmış indeks korunur ve tam E5 önbelleği varsa internet gerekmez. Normal API çalışması model indirmez. Yerel `data/chromadb` klasörüne dokunulmaz; Docker aynı kaynaklardan kendi **1695 kayıtlık koleksiyonunu** oluşturur. JSON içerikleri değişirse hazırlık eski indeksin üzerine yazmaz; kaynak değişikliğinde yeni bir indeks volume'u hazırlanmalıdır.

Sonraki açılışlarda `docker compose up -d`, kapatmak için `docker compose down` yeterlidir. `down` kayıtlı E5 ve indeks volume'larını korur. Dosya, analiz ve süre kayıtları da ayrı bir volume'dadır. **`docker compose down -v` üçünü de siler, kayıtlar geri getirilemez** ve ilk hazırlığın yeniden yapılmasını gerektirir.

`docker compose logs --tail 50 api web` hata ayıklama içindir. API model/koleksiyon bulunamadığı için açılmazsa önce `setup` komutunu tamamlayın. LM Studio erişilemiyorsa sunucuyu, model kimliğini ve ağ iznini kontrol edin. Konteyner içinden bilgisayara erişim adresi `host.docker.internal` olarak ayarlanmıştır; Linux'ta bunun için Compose `host-gateway` eşlemesi kullanır.

Docker imajları Linux üzerinde başarıyla derlendi. Kod/veri klasörünün boyutu Python çalışma ortamını, E5 önbelleğini ve Docker derleme önbelleğini kapsamaz. Docker Windows'ta kullanıcı dizininde kuruluysa terminali yeniden açmanız veya Docker'ın `resources/bin` dizinini PATH'e eklemeniz gerekebilir.

16 Kasım 2026 tarihli temiz kurulum ölçümü (`docker system df -v`, .NET gateway kaldırıldıktan sonra):

| Bileşen | Docker'ın bildirdiği disk kullanımı |
|---|---:|
| Python / RAG imajı (CPU kütüphaneleri + beş JSON kaynak) | 2,57 GB |
| Arayüz / Nginx imajı | 93 MB |
| E5 model volume'u | 1,13 GB |
| ChromaDB indeks volume'u | 25 MB |

Çalışma bileşenleri yaklaşık **3,8 GB** tutar (30 Ekim'de .NET imajıyla birlikte yaklaşık 4,2 GB idi). Gemma ve Docker Desktop/WSL bu toplamın dışındadır. Derleme sırasında ayrıca Docker build cache oluşur (bu kurulumda yaklaşık 3,1 GB); `docker builder prune` ile silinebilir. İmajlarla paylaşılan katmanlar içerdiği için bu rakam doğrudan toplamın üzerine eklenmez. Bunlar disk ölçümleridir, internet aktarım miktarı değildir.

> Docker imajları Git reposuna konmaz (GitHub dosya sınırı 100 MB). Repodaki `Dockerfile`, `compose.yaml`, `docker/nginx.conf`, `backend/docker_setup.py` ve `.dockerignore` aynı imajları herhangi bir bilgisayarda yeniden üretmek için yeterlidir.

Docker davranışı için başvurular: [Compose başlangıç sırası](https://docs.docker.com/compose/how-tos/startup-order/), [Docker build context ve ignore kuralları](https://docs.docker.com/build/concepts/context/).

Docker ile doğrulananlar (30 Ekim 2026): beş JSON kaynağının SHA256 değerleri yerel dosyalarla eşleşti; indeks TCK 364, TCK_GEREKCE 487, CMK 407, CGTIK 231 ve TCK_DOKTRIN 206 parça içerdi. `/health` sonucu `ok`, LM Studio erişimi başarılı. Nginx → .NET → FastAPI → E5/ChromaDB → Gemma zincirinde gerçek yanıt 180 SSE parçasıyla tamamlandı; örnek denemede ilk metin 34,7 saniye, tamamlanma 41,2 saniyeydi. Bu tek örnek genel hız veya hukuki doğruluk puanı değildir. Çevrimdışı `setup` tekrarında indeksleme yapılmadı; Python bağımlılık kontrolü temiz çıktı. İmajda PDF veya `.env` bulunmadığı doğrulandı.

Konteynerler silinip yeniden oluşturulduğunda E5 ve 1695 kayıt korundu. SSE istemcisi ilk metinden sonra bağlantıyı kapattığında üretim iptal edildi; sonraki ek soru isteği 3,2 saniyede tamamlandı.

Docker ile doğrulananlar (16 Kasım 2026, temiz kurulum, gateway'siz): Docker tamamen boşken `setup` E5'i indirdi ve beş kaynaktan **1695 kayıtlık** indeksi oluşturdu; indeksleme doğrulama sorularının hepsi ✓. `docker compose up --build -d` ile `api` (healthy) ve `web` başladı. API açılışta 1692 aktif BM25 parçası ve 300 maddelik ceza tablosu yükledi. `/health` sonucu `ok`, LM Studio'ya `host.docker.internal` üzerinden erişildi. Nginx → FastAPI zincirinde boş soru 422 döndü. Arayüz `http://localhost:8088`'de açıldı ve paket `/api/v1/analyze` adresiyle derlendi. Gerçek Gemma 4 E2B ile "ofise zorla girme, bilgisayar kırma, hakaret" sorusu **82 saniyede** tamamlandı: TCK 116, 151 ve 125 bulundu, ceza aralıkları tablodan doğru aktarıldı, 116/4 nitelikli hali de belirtildi. Zayıf yön: işyeri için 116/2 yerine 116/1 aralığı uygulandı.

### Docker olmadan mevcut kurulum

### 1. Repoyu Klonla
```bash
git clone https://github.com/beratoz/gemma_ile_hukuk.git
cd gemma_ile_hukuk
```

### 2. Python Ortamı
```bash
conda create -n hukuk python=3.11 -y
conda activate hukuk
pip install -r backend/requirements.txt
```

Python paketleri yalnızca `hukuk` ortamına kurulmalıdır. Embedding modeli CPU üzerinde ve `local_files_only=True` ile açılır: **model dosyası otomatik indirilmez**. `intfloat/multilingual-e5-base` dosyalarının daha önce yerel Hugging Face önbelleğine konmuş olması veya `EMBEDDING_MODEL_NAME` ayarının mevcut yerel model klasörünü göstermesi gerekir. Bu dosyalar yoksa API açılışı durur; paket kurmak model ağırlıklarını sağlamaz.

Bu bilgisayardaki `hukuk` ortamında `HF_HUB_OFFLINE=1`, `HF_HUB_DISABLE_TELEMETRY=1` ve `ANONYMIZED_TELEMETRY=False` kalıcı ortam değişkenleri olarak ayarlanmıştır. Ortam `conda activate hukuk` ile etkinleştirildiğinde uygulanırlar. `backend/requirements.txt`, CPU PyTorch ve kontrol edilen ana paket sürümlerini sabitler.

E5 modeli 29 Ekim 2026 tarihinde kullanıcı izniyle yerel önbelleğe kuruldu. `EMBEDDING_MODEL_NAME=intfloat/multilingual-e5-base` ayarıyla çevrimdışı açılır; normal kullanımda tekrar indirme gerekmez.

### 3. Konfigürasyon
```bash
cp .env.example .env
# .env dosyasındaki path'leri kendi sisteminize göre düzenleyin
```

### 4. ChromaDB İndeksleme (Tek seferlik)
```bash
python backend/tck_indeksleme.py
```

### 5. Frontend Bağımlılıkları
```bash
cd frontend && npm install && cd ..
```

### 6. LM Studio
Bu bilgisayarda mevcut **Gemma 4 E2B, Q4_K_M** modeli kullanılır (`google/gemma-4-e2b`). Başka model indirmek gerekmez. Yerel API sunucusu açık ve port 1234 olmalıdır. Bağlam ve çıktı toplamı yüklenmiş bağlam sınırına sığmalıdır.

Önerilen yükleme: **9216 token bağlam, tek paralel slot** (ceza tablosu için bağlam 8500'den artırıldı; 16 Kasım 2026'da bu ayarla test edildi). 28 Ekim 2026 tarihinde mevcut model için tek eşzamanlı üretim ve 8500 token bağlam isteğiyle yükleme yapılmıştı. LM Studio bunu 8704 token olarak uyguladı; görünen GPU kullanımı yaklaşık 2,6 GB idi. Aynı oturum ayarını mevcut yerel dosyayla yeniden uygulamak için:

```powershell
lms unload google/gemma-4-e2b
lms load google/gemma-4-e2b --context-length 9216 --parallel 1 --yes
lms server start --port 1234
```

Bu komutlar yeni model indirmez. GPU offload otomatik seçimde bırakılmıştır; toplam fiziksel belleğin yeterliliği ve hız farklı cihazlarda ayrıca kontrol edilmelidir.

### 7. Servisleri Başlat (3 terminal)

FastAPI terminalinde önce `conda activate hukuk` çalıştırın.

| Terminal | Komut | Port |
|---|---|---|
| LM Studio | GUI'den başlat | 1234 |
| FastAPI | `uvicorn main:app --app-dir backend --port 8000` | 8000 |
| React | `cd frontend && npm run dev` | 5173 |

Tarayıcıda aç: **http://localhost:5173**

8000 portu doluysa (PowerShell):

```powershell
uvicorn main:app --app-dir backend --port 8001
```

```powershell
$env:VITE_API_URL="http://localhost:8001/api/v1/analyze"; npm --prefix frontend run dev
```

Panel kayıtları `data/panel.db` dosyasındadır; yedeklemek için bu dosyayı kopyalamak yeterlidir. LM Studio kapalıyken analiz dışındaki sayfalar çalışır.

Testler:

```powershell
python -m unittest backend.test_main backend.test_panel
```

```powershell
npm --prefix frontend test
```

---

## 🖥️ Hukukçu Paneli — 23 Aralık 2026

Sohbet ekranı, hukukçunun çalışma biçimine göre bir panele dönüştü. Gerekçesi ve kaynakları: [docs/gereksinim-analizi.md](docs/gereksinim-analizi.md). Panel çalışması promptları, model ayarlarını ve arama yöntemini değiştirmedi.

### ➕ Neler eklendi

| Ne | Nerede |
|---|---|
| Atıf denetimi: madde ve fıkra var mı, modele verildi mi, yazılan suç adı doğru mu | `backend/atiflar.py` |
| Usul tablosu: ceza, şikâyet, uzlaştırma (CMK 253), önödeme (TCK 75), zamanaşımı (TCK 66) | `backend/usul.py` |
| Süre hesaplayıcı: 12 işlem, resmî tatil, adli tatil, e-Tebligat; hesap adımları gösterilir | `backend/sureler.py` |
| Mevzuat okuma ve arama, veri setinden sonra değişen maddeler için uyarı | `backend/mevzuat.py`, `backend/mevzuat_arama.py`, `data/mevzuat_durumu.json` |
| Dosya, analiz, süre ve not kayıtları (SQLite, `data/panel.db`, gitignore'da) | `backend/veritabani.py`, `backend/panel_api.py` |
| Sayfalar: ana sayfa, analizler, dosyalar, mevzuat, süreler; `Ctrl+K` ile madde arama | `frontend/src/sayfalar/` |
| Analiz adımları: her adımı dil modeli mi, arama mı, kural mı yaptı | `AsamaCizelgesi.jsx` |
| Word belgesi, kopyalama ve yazdırma görünümü | `frontend/src/lib/disaAktar.js` |
| Yalnızca izinli adreslerden gelen istekleri kabul etme (`ALLOWED_HOSTS`) | `backend/main.py` |
| Ontolojiye 7 halk dili karşılığı (`küfret*`, `yaşatmam`, `kırarak` ...) | `data/ontoloji/` |
| Yeni paketler: `react-router`, `docx`, Source Sans/Serif yazı tipleri (yerelden sunulur) | `frontend/package.json` |

### ➖ Neler çıktı

| Ne | Yerine |
|---|---|
| `Chat.jsx`, `EmptyState`, `MessageBubble`, `MessageContent`, `TypingIndicator` | Panel sayfaları ve bileşenleri |
| `lib/history.js` (tarayıcıda son 100 mesaj) | SQLite kayıtları. Eski sohbetler Analizler sayfasından aktarılabilir, tarayıcıdaki kayıt silinmez |
| `lib/legalRefs.js` | `lib/atif.js` |

### 🐛 Düzeltilen hata

`penalties.py` bitişik yazılan sayıları yanlış okuyordu: "beş yıldan oniki yıla kadar" aralığında "oniki", "iki" sayılıyordu. Mütalaadaki ceza aralığı kontrolü de bundan etkileniyordu.

### ✅ Doğrulama

- 4 Aralık iyileştirmeleriyle birleştirilmiş kodda 77 Python testi (39'u yeni) ve 8 JS testi geçti; lint ve üretim derlemesi hatasız.
- Arama ölçümü (birleştirilmiş kod, LLM'siz): zorunlu 20/21 (%95), ek 5/5 (%100).
- Panel, 4 Aralık iyileştirmeleriyle birleştirilmeden önce gerçek ChromaDB ve LM Studio ile tarayıcıda denendi: analiz, ek soru, durdurma, Word çıktısı, dosya, süre, madde arama, mobil görünüm.
- Denemeler bu bilgisayarda yüklü olan **`google/gemma-3-1b`** ile yapıldı; bu model 86/2'yi "Hakaret", 125/1'i "Şantaj" diye yazdı, atıf denetimi ikisini de işaretledi. **Gemma 4 E2B ve 12B yüklü olmadığı için panel onlarla denenmedi.**
- Docker dosyaları güncellendi ve `docker compose config` ile denetlendi; imajlar yeniden derlenmedi.

### ⚠️ Bilinen sınırlar

- Mevzuat metinleri 7571 sayılı Kanun'a (24/12/2025) kadar günceldir. Panel sonradan değişen maddeleri işaretler, yeni metni göstermez.
- İnfaz kaynağı yürürlükten kalkmış 2006 Tüzüğü'dür.
- TCK 61 ve 328'in metni veri setinde yoktur.

---

## 🛠️ İyileştirme Adımları — 4 Aralık 2026

12B karşılaştırmasından sonra kod, arama ve ayarlar ölçerek incelendi; bulunan sorunlar adım adım düzeltiliyor. **Her adım GitHub'da ayrı bir etiket (tag)**; ayrıntılar, değişen dosyalar ve geri alma komutları [`DEGISIKLIKLER.md`](DEGISIKLIKLER.md) dosyasında.

| Adım | Etiket | Ne değişti | Kaynak kapsaması | Yanıtta atıf | Arama (LLM'siz, 18 vaka) |
|---|---|---|---|---|---|
| 0 | `adim-0-baslangic` | Başlangıç (12B, E5) | %65 | %70 | %90 |
| 1 | `adim-1-hizli-duzeltmeler` | Çıktı sınırı 7000, ontoloji düzeltmeleri, ceza tablosunda şikâyet satırları, ölçüm düzeltmesi | %70 | %68 | %95 |
| 2 | `adim-2-arama` | Kavram kotası, kanun metni önceliği (gerekçe/doktrin en fazla 3), ilişkili maddeler (25→27, 86→87, 141→142/143, CMK 231→TCK 50/51 …) | **%100** | **%98** | %95 (ek maddeler %100) |
| 3 | `adim-3-kavram` | Kavram çıkarma: suçlar (5) ve genel hüküm/usul kurumları (3) ayrı; kamu görevlisi yoksa irtikap/rüşvet yok; ontolojide "şantaj → irtikap", "rüşvet → yolsuzluk" eşlemeleri kaldırıldı | %100 | %92 | %95 (LLM'li %100) |
| 4 | `adim-4-mutalaa` | Mütalaa: şikâyet yalnızca tablodan/kaynaktan ve suç bazında, tabloda şikâyet maddesinin kapsamı ("139/1 yalnızca 132–138 için"); otomatik kontrol tek sınırlı/rakamlı/türetilmiş aralıkları da görüyor; kusurluluk, teşebbüs, iştirak; sıcaklık 1.0 denendi, 0.1 kaldı | %100 | %95 | %95 |
| 5 | `adim-5-danisma-duzeltmeleri` | Danışma testinin bulduğu 3 hata: TCK 139'un şikâyet kapsamından 135/136/138 çıkarıldı (liste: "yalnızca 132, 133, 134"); HAGB/paraya çevirme yalnızca kanuni eşik uygunsa ve koşullu; aralık kontrolü bitişik sayıları ("onbeş") ve oranla hesaplanan aralıkları (yarı oranında artırım, ½ indirim) tanıyor | %100 | %92 | %95 |

Ölçümler: Gemma 4 12B, aynı 6 soru × 2 (`eval/sonuclar/ADIMLAR_KARSILASTIRMA.md`). İlişkili madde tablosu bu 6 sorudaki eksikler görülerek yazıldığı için adım 2 sonucu bu sorulara kısmen uyumlanmış olabilir; asıl ölçüm aşağıdaki 30 soruluk danışma testinde yapıldı.

**Adım 1'de hukuki içerikte görülen düzelmeler:** hakaretin şikâyete bağlılığı artık TCK 131'den aktarılıyor (önceden tabloda yoktu); gece hırsızlığında 142/4 ("şikâyet aranmaz") iki denemede de doğru uygulandı; "Fotoğraflarımı yaymakla tehdit ediyor" gibi cümlelerden sözlük artık tehdit ve şantaj çıkarıyor.

**Adım 2'de:** kaynaklar artık önce kanun metnini getiriyor; meşru savunmada kol kırığı için 87/3 ve sınırın aşılması (27), gece hırsızlığında 143, kavgada 29 ve 129, HAGB'de TCK 50/51 değerlendirildi.

**Adım 3'te:** şantaj sorusunda kaynakların ilk sırasına giren yanlış TCK 250 (irtikap) ve "müstehcenlik" kavramı tamamen kalktı. Asıl neden ontolojideydi: "şantaj" kelimesi irtikap'ın halk dili listesindeydi, bu yüzden LLM doğru yazsa bile kavram irtikap'a çevriliyordu. Kavgada "haksız tahrik" artık kavram olarak çıkıyor. Yanıtta atıftaki 3 maddelik düşüş (129 ve 141'in anılmaması) mütalaa değişkenliği; kaynaklar aynı. Prompt örneklerinden bazıları test sorularına benzediği için bu sonuç da 30 soruluk testle doğrulanacak.

**Adım 4'te:** şikâyet bilgisi 12 denemenin hepsinde doğru ve dayanaklı (adım 3'te bir yanıt "bu suçların tamamı şikâyete bağlı" demişti); otomatik kontrolün yanlış alarmları (158/1-f'den doğru türetilen aralık) kalktı. Google'ın Gemma 4 önerisi olan sıcaklık 1.0 / top_p 0.95 / top_k 64 denendi: atıf biraz arttı (%98) ama hukuki hata ve çelişki de arttı, süre uzadı; bu yüzden 0.1 kaldı (`.env`'den değiştirilebilir). Denenip geri alınan bir prompt satırı ve ayrıntılar `DEGISIKLIKLER.md`'de.

**Adım 5'te:** 30 danışma sorusunda kanunen mümkün olmayan HAGB/paraya çevirme iddiası **5'ten 0'a** indi (önceden 10–15 yıllık yağmada bile HAGB yazılıyordu); 136 (verileri ele geçirme) artık resen; otomatik kontrolün 4 yanlış alarmı kalktı ve gerçek bir hatayı yakaladı (86/1 "altı aydan üç yıla" — kanunda "bir yıl altı aydan"). 30 soruda kaynak %85, yanıtta atıf %77. Ontoloji eksikleri (165, 245, 154 …) bilerek eklenmedi; yeni bir soru setiyle ölçülecek. Ayrıntı ve kalan sorunlar (CMK 231 verisinin 7589 sayılı Kanundan önceki hali gibi) `DEGISIKLIKLER.md`'de.

### 🧪 Danışma Testi — 30 yeni soru (`danisma-testi-1`)

Adım 4'ün kurulumu, bir kişinin hukuk bürosuna danışırken soracağı gibi yazılmış **30 yeni soruyla** denendi (`eval/danisma_sorulari.json`: 39 beklenen madde; her soruda beklenen fıkra, şikâyet durumu ve sık yapılan yanlış not edildi). Kod değişmedi; bu yalnızca ölçüm. Tam rapor: [`eval/sonuclar/DANISMA_TESTI.md`](eval/sonuclar/DANISMA_TESTI.md).

| | 6 soru × 2 (adım 4) | 30 danışma sorusu |
|---|---:|---:|
| Kaynak kapsaması | %100 | **%82** |
| Yanıtta atıf | %95 | **%77** |
| Elle hukuki inceleme | – | **19 doğru · 7 kısmen · 4 yanlış** |
| Ortalama süre | 66,6 sn | 58,0 sn |

- 6 soruluk setteki %100 yeni sorularda %82'ye indi; önceki sonuç o sorulara kısmen uyumlanmıştı.
- **4 yanlış yanıtın dördünde de doğru madde kaynaklara hiç gelmedi** (165 suç eşyasını satın alma, 245 kredi kartı, 170 havaya ateş, 154 sınır taşı); bu suçlar ontolojide yok. Doğru madde geldiğinde nitelendirme genelde doğru.
- Bulunan sorunlar: ceza tablosu TCK 139'un şikâyet kapsamına 135/136/138'i de katıyor (kanun bunları hariç tutar); "HAGB / paraya çevirme ihtimali" cümlesi 30 yanıtın 24'ünde, kanunen mümkün olmayan yerlerde de var; otomatik aralık kontrolünün 4 uyarısı da yanlış alarm ("onbeş" gibi bitişik sayılar, artırım/indirimle türetilen aralıklar); gözaltında avukat görüşmesi için yanlış kaynak (CMK 154 yerine infaz kurumu kuralı).
- İyi gidenler: "hepsi şikâyete bağlı" genellemesi hiç yok; eşe karşı yaralamada şikâyetten vazgeçme, 155/2 resen, 252/4, 191/2 erteleme doğru; karşılıksız çekte kaynakta olmayan ceza uydurulmadı.
- Şikâyet kapsamı, HAGB kalıbı ve aralık kontrolü sorunları **adım 5'te düzeltildi** (yukarıdaki tablo); test aynı 30 soruyla tekrarlandı, sonuç raporun "Adım 5 sonrası" bölümünde.

### 🧠 12B gerekli miydi? — aynı kodla E2B (`danisma-testi-2-e2b`)

Adım 5 kodu değiştirilmeden 30 soru **Gemma 4 E2B** ile de çalıştırıldı. E2B 2 soruda gereksiz netleştirme sorusu sorup yanıt vermedi; sayılar iki modelin de yanıt verdiği 28 soru üzerinden. Soru soru inceleme: [`eval/sonuclar/DANISMA_TESTI.md`](eval/sonuclar/DANISMA_TESTI.md#gemma-4-e2b-ile-karşılaştırma-danisma-testi-2-e2b).

| | Gemma 4 12B | Gemma 4 E2B |
|---|---:|---:|
| Kaynak kapsaması | **%86** | %64 |
| Yanıtta atıf | **%78** | %61 |
| Elle (30 soru): doğru / kısmen / yanlış / yanıtsız | **14 / 12 / 4 / 0** | 0 / 13 / 15 / 2 |
| Ortalama süre | 61 sn | **18 sn** |

- **12B'nin çözdüğü:** Olayı doğru adlandırmak (E2B taksiri "kasten yaralama", gaspı "hırsızlık", iftirayı "hırsızlık", kasadan para almayı "rüşvet/zimmet" saydı; arama da bu yüzden yanlış maddeleri getirdi). Prompt kurallarına uymak (E2B kamu görevlisi yokken zimmet yazdı, şikâyette çelişti). Nitelikli hal ve indirimleri görmek (252/4, 234/2, 191/2, 123/A).
- **12B'nin çözmediği:** Ontolojide olmayan suçlar (165, 245, 154). Eşe karşı yaralamada 86/3-a; asıl nedeni ceza tablosunda kısaltılan bent listesi.
- **Sonuç:** 12B gerekli; yanlış yanıt 15'ten 4'e iniyor. Bedeli soru başına ~43 sn.
- Aynı incelemede adım 5'in 12B sonuçları da yeniden puanlandı: 19/7/4 yerine 14/12/4. Sorunlu sorular eski ve yeni kodla 2–3'er kez tekrarlandı: eşe karşı yaralama hatası ve dayanaksız ek suç başlıkları iki kodda da aynı sıklıkta. Fark adım 5'ten değil, modelin denemeden denemeye değişmesinden; ayrıntı raporda.

---

## 🧠 LLM Karşılaştırması — Gemma 4 E2B vs Gemma 4 12B — 4 Aralık 2026

Aynı 6 soru ve aynı embedding (E5) ile yalnızca LLM değiştirildi: **Gemma 4 E2B** (mevcut) ve **Gemma 4 12B** (`gemma-4-12b-it-qat`, Q4_0, 7,15 GB). Her soru 2'şer kez çalıştırıldı. İki modelde de **mütalaa düşünerek** üretildi (LM Studio'da Gemma 4 varsayılan olarak düşünür); kavram çıkarma her ikisinde de düşünmesiz.

| | Gemma 4 E2B | Gemma 4 12B |
|---|---|---|
| Kaynak kapsaması (gerekçe/doktrin dahil)* | 27/40 = %68 | 26/40 = %65 |
| Yanıtta atıf (beklenen maddeye atıf yapıldı mı)* | 26/40 = %65 | 28/40 = **%70** |
| Ortalama süre | 19,5 sn | 56,7 sn |
| VRAM (16384 bağlam) | ~4 GB | ~9,1 GB |
| Kesilen / hatalı yanıt | 0 | 0 |

\* *Düzeltilmiş ölçü (adım 1).* İlk raporda kapsama %65 / %55 görünüyordu, çünkü eski ölçü yalnızca kaynaklara bakıyor ve `TCK_DOKTRIN 29` gibi kayıtları TCK 29'a saymıyordu. Düzeltilmiş ölçüyle 12B, beklenen maddelere yanıtında en çok atıf yapan model. 12B'nin Aşama 1'de daha az kavram çıkarması yine de bazı maddeleri kaçırtıyor (örn. şantaj sorusunda TCK 107).

**Yanıt kalitesi (ceza aralıkları `tck_rag.json` ile kontrol edildi):**

| Soru | Gemma 4 E2B | Gemma 4 12B |
|---|---|---|
| Kavga + küfür + tokat | 86/2 doğru; "hakarette şikâyet aranmaz" (yanlış) | 86/2 ve 125/1 doğru, TCK 29 (haksız tahrik) ele alındı, şikâyet bilgisi doğru |
| Gece kapı kırıp TV çalma | 116/4 yerine 116/1, 142 yerine 141; şikâyet bilgisi karışık | 116/4, 142/2-h (5–10 yıl), 151/1 ve 142/4 (şikâyet aranmaz) **hepsi doğru** |
| Fotoğraf şantajı | 106, 107, 134 bulundu | 134/2, 136 ve 139 (resen takip) doğru; 107 kaynakta olmadığı için aralık uydurmadı. **Hata:** TCK 226 (müstehcenlik) yanlış uygulandı |
| İnternet dolandırıcılığı | "Şikâyete tabi" (yanlış) | 157/1 aralığı ve resen takip doğru |
| Meşru savunma | Ev sahibine TCK 116 ve 29 uygulandı, aralık yok | TCK 25: orantılıysa ceza verilmez (doğru); TCK 27/2 eksik |
| HAGB | Genel, belirsiz | CMK 231 (2 yıl sınırı, 5 yıl denetim) ve CGTİK 16/3 doğru; zararın giderilmesi şartı eksik |

> **Güncelleme:** Adım 1–5'ten sonra aynı kodla 30 soruda yapılan karşılaştırmada fark çok daha büyük çıktı (kaynak %86'ya karşı %64; yanlış yanıt 4'e karşı 15). Bkz. yukarıdaki "12B gerekli miydi?" bölümü.

**Sonuç:** 12B, E2B'nin her soruda yaptığı usul hatalarını (şikâyet, yanlış fıkra) büyük ölçüde gidermiş; kaynakta olmayan bilgiyi uydurmak yerine yazmamayı seçiyor. Bedeli ~3 kat süre ve ~2 kat VRAM. Zayıf nokta artık LLM değil, Aşama 1'in kavram çıkarması ve arama.

**Eklenenler / değişenler:**
- `backend/pipeline.py`: düşünme seviyesi `.env`'den ayarlanabilir: `CONCEPT_REASONING_EFFORT` (kavram çıkarma ve eksik suç kontrolü, varsayılan `none`) ve `ANSWER_REASONING_EFFORT` (mütalaa, varsayılan boş = modelin varsayılanı). Düşünme açılırsa yanıt sınırına 2048 token pay eklenir. Varsayılanlarla davranış değişmedi.
- `eval/embedding_karsilastirma.py`: kayıtlara düşünme ayarı eklendi; `karsilastir` komutuna `--rapor`, `--baslik`, `--aciklama` seçenekleri eklendi.
- `eval/sonuclar/gemma4-12b.md` / `.json` (tüm mütalaalar) ve `LLM_KARSILASTIRMA.md`.

**12B'ye geçmek için:**
```powershell
~/.lmstudio/bin/lms unload --all
~/.lmstudio/bin/lms load gemma-4-12b-it-qat --context-length 16384 --parallel 1 --yes
```
ardından `.env`'de `LM_MODEL_NAME=gemma-4-12b-it-qat`. (`baslat.bat` şimdilik E2B yükler.)

```bash
python eval/embedding_karsilastirma.py calistir --etiket gemma4-12b
python eval/embedding_karsilastirma.py karsilastir e5-base gemma4-12b --rapor LLM_KARSILASTIRMA.md --baslik "LLM karşılaştırması"
```

---

## 🔬 Embedding Modeli Karşılaştırması — 4 Aralık 2026

Şu anki `intfloat/multilingual-e5-base` ile Google'ın `google/embeddinggemma-2` modeli uçtan uca karşılaştırıldı. Aynı 6 soru (kavga, gece hırsızlık, şantaj, internet dolandırıcılığı, meşru savunma, HAGB) her modelle **2'şer kez** çalıştırıldı. LLM her iki testte de **Gemma 4 E2B** idi; değişen tek şey embedding modeli ve koleksiyondu.

| | E5-base (mevcut) | EmbeddingGemma 2 |
|---|---|---|
| Kapsama (beklenen maddelerden bulunan) | 26/40 = **%65** | 28/40 = **%70** |
| Ortalama süre | 19,5 sn | 19,4 sn |
| Hatalı / kesilen yanıt | 0 | 0 |
| İndirme boyutu | ~1,1 GB | ~1,5 GB |

**Farklar kısaca:**
- **Tek fark kavga sorusunda:** EmbeddingGemma 2 TCK 129'u (karşılıklı hakaret) iki denemede de buldu ve yanıtta kullandı; E5 bulamadı. Diğer 5 soruda iki model aynı maddeleri buldu.
- **İkisinin de kaçırdıkları:** TCK 29 (haksız tahrik), 143 (gece vakti), meşru savunma sorusunda 27/86/87, HAGB'de TCK 51. Bunların sebebi embedding değil, Aşama 1'in kavramları eksik çıkarması.
- **Sonuç:** Yön EmbeddingGemma 2'den yana, ama 12 denemede tek soruluk fark kesin bir üstünlük için yetersiz. Proje şimdilik **E5 ile çalışmaya devam ediyor.**

**Eklenenler:**
- `eval/karsilastirma_sorulari.json`: 6 soru ve beklenen maddeler (veriden doğrulandı).
- `eval/embedding_karsilastirma.py`: soruları çalışan API'ye gönderir (`calistir`) ve sonuçları karşılaştırır (`karsilastir`). Sistem netleştirme sorusu sorarsa sabit bir ek bilgiyle yanıtlar.
- `eval/sonuclar/`: her model için ayrıntılı rapor (`e5-base.md`, `embeddinggemma-2.md`; tüm mütalaalar dahil), ham `.json` ve `KARSILASTIRMA.md`.
- Embedding önekleri artık `.env`'den ayarlanabiliyor: `EMBEDDING_QUERY_PREFIX`, `EMBEDDING_DOCUMENT_PREFIX`. Varsayılan E5 (`query: ` / `passage: `), mevcut davranış değişmedi.

**EmbeddingGemma 2'ye geçmek için:** `.env`'de `EMBEDDING_MODEL_NAME=google/embeddinggemma-2`, yeni bir `COLLECTION_NAME`, `EMBEDDING_QUERY_PREFIX="task: search result | query: "` ve `EMBEDDING_DOCUMENT_PREFIX="title: none | text: "` ayarlanır, ardından `backend/tck_indeksleme.py` bir kez çalıştırılır (~5 dk). Model sadece metin için kullanılsa bile `pillow` ve `torchvision` (CPU) paketlerini istiyor. `google/embeddinggemma-300m` Hugging Face'te lisans onayı gerektirdiği için bu testte yer almadı.

```bash
# API ve LM Studio açıkken, proje kökünden
python eval/embedding_karsilastirma.py calistir --etiket e5-base
python eval/embedding_karsilastirma.py karsilastir e5-base embeddinggemma-2
```

---

## 🧾 Okunabilir Kod — 20 Kasım 2026

Kodun sunulabilir ve kolay okunur olması için yapılan düzenleme. **Davranış değişmedi**: aynı promptlar, aynı arama ve ceza tablosu, aynı API.

### 🔁 Değişenler
| Konu | Önce | Sonra |
|---|---|---|
| Dosya düzeni | `main.py` hem API hem analiz akışı (~480 satır) | `main.py` yalnızca API (~150), `pipeline.py` analiz akışı, `config.py` ayarlar |
| İsimler | Türkçe/İngilizce karışık (`_retrieve_articles`, `basliklar_listesi`) | Türkçe karakter içermeyen Türkçe isimler (`maddeleri_bul`, `kavramlari_cikar`, `BM25Indeksi`) |
| Sabit sayılar | Kod içine gömülü (`0.1`, `4000`, `60`, `2.5`) | İsimli sabitler: `MUTALAA_SICAKLIGI`, `MUTALAA_MAKS_TOKEN`, `RRF_K`, `BM25_K1`, `BM25_B` |
| Uzun fonksiyonlar | Tek parça ~100 satırlık analiz fonksiyonu | Adım adım okunan `analiz_olaylari` + küçük yardımcılar (`kaynaklari_ara`, `belirsiz_olay_mi` ...) |
| LLM çağrıları | Her yerde `chat.completions.create` | `DilModeli.yanit_al` ve `DilModeli.yanit_akisi` |
| Hibrit arama | RRF birleştirme iç fonksiyonda | `anlamsal_ara` + `BM25Indeksi.ara` + `RRFBirlestirici` |
| İndeksleme | Fonksiyonsuz 240 satırlık script | `kayitlari_oku` → `belgeleri_hazirla` → `koleksiyona_yaz` → `kontrol_aramasi_yap` |
| Testler | `main.py`'yi AST ile parçalayan yükleyici | Modüller doğrudan içe aktarılır (`pipeline.py` yalnızca standart kütüphane kullanır) |
| Frontend | Değişken adları İngilizce, `Chat.jsx` içinde fetch + SSE | Türkçe değişken adları; istek gönderme `lib/sse.js` → `analizIstegiGonder` |
| Yorumlar | Tarihçe ve tekrar eden açıklamalar | Gereksiz yorumlar silindi, kısa docstring'ler kaldı |

API alan adları (`soru`, `mutalaa`, `bulunan_madde_numaralari` ...), `.env` anahtarları ve tarayıcıdaki sohbet kaydı biçimi değişmedi; eski kayıtlar okunmaya devam eder.

### ✅ Doğrulama
- 23 test geçti (tam ortam, bağımlılıksız ortam ve `backend/` içinden).
- Arama ölçümü değişmedi (LLM'siz %90, ek %60); eski ve yeni arama kodu aynı süreçte birebir aynı madde listesini döndürdü.
- Ceza tablosu indeksi eski kodla bayt bayt aynı.
- Yeni indeksleme scripti mevcut ChromaDB ile birebir aynı 1695 kaydı (kimlik, metin, metadata) üretiyor.
- Frontend lint ve build hatasız.

---

## 🗂️ Klasör Düzeni — 20 Kasım 2026

Kök dizindeki dağınıklık giderildi; kod ve davranış değişmedi.

| Önce | Sonra |
|---|---|
| Kökte 8 Python dosyası + `requirements.txt` | `backend/` |
| `ceza_kanunu_duzeltilmis_2/tck_rag.json`, `eklenebilir_hukuk/*_rag.json` | `data/rag/` |
| `hukuk_sozlugu/ceza_hukuku_ontolojisi.json` | `data/ontoloji/` |
| `tck_chromadb/` | `data/chromadb/` (yerel, gitignore) |
| PDF'ler, ara JSON'lar, `hukuk_gerekceleri.txt` (üç farklı klasörde) | `data/ham/` altında özgün klasör adlarıyla (yerel, gitignore) |
| `nginx.conf` | `docker/nginx.conf` |

Güncellenen komutlar (proje kökünden):

```bash
uvicorn main:app --app-dir backend --port 8000
python -m unittest backend.test_main
python backend/tck_indeksleme.py
python eval/arama_degerlendir.py
```

Mevcut kurulumlarda `.env` içindeki yollar `data/chromadb`, `data/rag/...` ve `data/ontoloji/...` olarak değiştirilmelidir (`.env.example` güncel). Doğrulama: 23 test hem kökten hem `backend/` içinden geçti; ölçüm sonucu değişmedi (LLM'siz %90); API iki başlatma şekliyle de açıldı (1695 kayıt); frontend lint ve build hatasız; Docker `COPY` yolları küçük bir kontrol imajıyla doğrulandı (`.env` ve PDF imaja girmiyor).

---

## 📈 Hukuki Kalite İyileştirmeleri — 16 Kasım 2026

Model değiştirilmeden (Gemma 4 E2B) modele giden kaynakların doğruluğu ve ceza bilgisinin kaynağa bağlılığı artırıldı.

### ➕ Eklenenler

| Ne | Ne işe yarar |
|---|---|
| `eval/vakalar.json` + `eval/arama_degerlendir.py` | 18 vakalık ölçüm seti. Her vakada bulunması zorunlu ve "olması iyi" maddeler var. `python eval/arama_degerlendir.py` LLM'siz, `--llm` ile Aşama 1 LM Studio'da çalışır. Hukuki doğruluğu değil, modele doğru kaynağın gidip gitmediğini ölçer. |
| `penalties.py` — ceza tablosu | Bulunan TCK maddelerinin fıkralarından ceza ve şikâyet cümleleri çıkarılır ve mütalaa çağrısına kısa bir "CEZA VE ŞİKÂYET TABLOSU" olarak eklenir (en çok ~1800 karakter, madde başına 5 satır). Model temel fıkranın yanında hafif/nitelikli halleri (ör. 86/2, 116/4) ayrı satırlar olarak görür. |
| `penalties.py` — aralık doğrulaması | Yanıttaki "X'den Y'ye kadar" aralıkları sayıya çevrilir ("bir yıl altı ay" = "18 ay") ve kaynak metinlerle karşılaştırılır. Kaynakta karşılığı olmayan aralık varsa yanıtın sonuna "⚠️ Otomatik kontrol" notu eklenir. |
| Ontoloji: 11 temel suç | Hırsızlık, kasten yaralama, tehdit, konut dokunulmazlığı (işyeri dahil), mala zarar verme, yağma, şantaj, dolandırıcılık, konuşmaların kayda alınması, özel hayatın gizliliği, meşru savunma. Önceki 107 kavramda bu temel suçlar yoktu. |
| Kök eşleşmesi | Sonu `*` olan halk dili karşılıkları kelime başından eşleşir: `çaldı*` → "çaldılar"; "çalıştım" eşleşmez. |
| Başlık eşleşmesi (`retrieval.py`) | Kavram bir TCK/CMK maddesinin başlığında bütün olarak geçiyorsa o maddeye aramada ek oy verilir (ör. "meşru savunma" → TCK 25). |
| 6 yeni test | Ceza tablosu, aralık ayrıştırma, kaynaksız aralık uyarısı, başlık ve kök eşleşmesi. Toplam 23 test. |

### 🔁 Değişenler

- **Mütalaa promptu (`prompts.py`):** "Temel ceza aralığını kategorik bilgi olarak ver" izni kaldırıldı. Aralık tablodan veya kaynaktan AYNEN alınır, kaynakta yoksa yazılmaz. Model olaya uyan fıkrayı seçip gerekçelendirir. Yaygın yanlışlara iki madde eklendi: kavgada haksız tahrik (TCK 29) ve karşılıklı hakaret (TCK 129) ihtimali, hafif/nitelikli fıkrayı atlamak.
- **LM Studio önerisi:** 9216 token bağlam ve tek paralel slot. Ceza tablosu yaklaşık 500 token ekler.

### 📊 Ölçüm sonuçları (18 vaka, 21 zorunlu madde, N_RESULTS=8)

| Mod | Önce | Sonra |
|---|---:|---:|
| Kavramlar LM Studio ile (`--llm`, gerçek pipeline'a yakın) | 16/21 = %76 | **21/21 = %100** |
| LLM'siz (soru + ontoloji) | 9/21 = %43 | **19/21 = %90** |
| "Olması iyi" maddeler (`--llm`) | 1/5 = %20 | 3/5 = %60 |

Aşama 1'de sıcaklık 0,3 olduğu için `--llm` sonuçları çalıştırmadan çalıştırmaya biraz değişebilir.

### 🧪 Gerçek Gemma 4 E2B ile kontrol (9216 bağlam, tek slot)

- **Kavga, küfür ve tokat (81 sn):** TCK 125/1, 125/4 ve 86/1 doğru aktarıldı. **86/2 hafif yaralama ve şikâyet şartı ayrıca değerlendirildi**; önceki sürümde bu yoktu. Otomatik kontrol, yanıtın bir yerinde 86/2 için yanlış yazılan "altı aydan bir yıla kadar" aralığını doğru şekilde işaretledi. Zayıf yönler: haksız tahrik ele alınmadı (TCK 29 bu çalıştırmada kaynaklara girmedi). Hakaretin şikâyete bağlılığı TCK 131'de düzenlendiği ve kaynaklarda olmadığı için bu kısım belirsiz/hatalı anlatıldı.
- **Gece kapıyı kırıp eve girme ve tehdit (107 sn):** Avukat değerlendirmesinde önceden kaçırılan **TCK 116/4 (gece vakti, cebir/tehdit) nitelikli hali doğru tespit edildi**. TCK 151 mala zarar verme ve TCK 106 tehdit de bulundu. Zayıf yön: "Bu suçların tamamı şikâyete bağlıdır" genellemesi hatalı; 116/4 ve tehdidin temel hali şikâyete bağlı değildir.

Sonuç: Kaynak bulma ve fıkra seçimi belirgin şekilde iyileşti. Küçük modelin usul bilgisi (şikâyet, HAGB) ve genellemeleri hâlâ avukat kontrolü gerektirir.

---

## 🧹 Sadeleştirme — 16 Kasım 2026

Amaç, hukuki çıktıyı (promptlar, arama, model ayarları) değiştirmeden projedeki katman ve dosya sayısını azaltmaktı. Promptlar yeni dosyaya karakteri karakterine aynı taşındı; bu otomatik karşılaştırmayla doğrulandı.

### ➖ Çıkarılanlar

| Ne | Neden |
|---|---|
| `dotnet-gateway/` (ASP.NET Core, 14 dosya) | Yalnızca isteği FastAPI'ye iletiyordu. Doğrulama (Pydantic), CORS ve SSE zaten FastAPI'de. Zincir artık **React → FastAPI → LM Studio**. |
| Docker `gateway` servisi ve .NET derleme aşamaları | Compose servisleri `setup`, `api`, `web`'e indi. Nginx `/api/` isteklerini doğrudan `api:8000`'e iletir. |
| `POST /api/v1/analyze` (JSON, akışsız uç) | Arayüz yalnızca SSE ucunu kullanıyordu. Bu uç ve ona ait test kaldırıldı. |
| `DOCKER_YAPILACAKLAR.md` | Tüm maddeleri tamamlanmıştı; içerik bu README'de zaten var. |
| Yerel kalıntılar: `target/`, `src/` (eski Spring Boot), `__pycache__/`, `frontend/dist/` | Derleme çıktıları ve boş klasörler; gerektiğinde yeniden oluşur. Repoda zaten yoktu. |

### ➕ Eklenenler / Bölünenler

| Ne | İçerik |
|---|---|
| `prompts.py` | `TERCUMAN_PROMPTU`, `SISTEM_PROMPTU`, `MISSING_CHECK_PROMPT` (birebir taşındı) |
| `retrieval.py` | `BM25Index`, `_retrieve_articles` ve yardımcıları: E5 + BM25 hibrit arama, RRF |
| `main.py` | 781 satırdan 468 satıra indi: yalnızca pipeline, SSE ucu, `/health` |
| `frontend/src/components/` | `Chat.jsx` 474 satırdan 262 satıra indi; `MessageBubble`, `EmptyState`, `TypingIndicator` ayrı bileşenler |
| `frontend/src/lib/` | `sse.js` (SSE okuyucu), `history.js` (yerel sohbet kaydı), `legalRefs.js` (kaynak referansı ayrıştırma) |
| `.gitignore` | Genel `*.pdf` kuralı: ham kaynaklar (PDF, ara JSON, txt) yerelde kalır; repoda yalnızca 5 RAG JSON ve ontoloji bulunur |

### 🔁 Davranış değişiklikleri

- Arayüzün varsayılan API adresi `http://localhost:8080/api/chat` yerine `http://localhost:8000/api/v1/analyze` oldu (Docker'da `/api/v1/analyze`).
- Yerel çalıştırma için LM Studio dışında 2 terminal yeterli: FastAPI ve React.
- 8000 portu başka bir uygulama tarafından kullanılıyorsa API'yi `uvicorn main:app --app-dir backend --port 8001` ile başlatın ve frontend'i `VITE_API_URL=http://localhost:8001/api/v1/analyze` ile çalıştırın.

### ✅ Doğrulama

- 17 regresyon testi geçti; hem tam bağımlılıklarla (`hukuk` ortamı) hem bağımlılıksız AST modunda çalıştırıldı.
- Frontend lint ve üretim derlemesi hatasız.
- API gerçek ChromaDB ile açıldı: `/health` → `ok`, 1695 kayıt, LM Studio erişilebilir. Boş soru 422 dönüyor, `localhost:5173` için CORS izinli.
- Gerçek Gemma 4 E2B ile iki soru uçtan uca tamamlandı: çok fiilli olay (küfür + tokat) 104 sn, doğrudan madde sorusu (`TCK 116 neyi düzenler?`) 73 sn. Teknik akışı doğrular; hukuki doğruluk ayrıca değerlendirilmelidir. İlk yanıtta TCK 86/1 aralığı kaynakla uyumluydu (güncel metin: bir yıl altı aydan üç yıla); ancak tokat için 86/2 (hafif yaralama) ve kavgada haksız tahrik (TCK 29) / karşılıklı hakaret (TCK 129) değerlendirilmedi. Bu eksikler aşağıdaki iyileştirmelerin konusu oldu.
- Docker imajları bu değişiklikten sonra yeniden derlenmedi.

---

## 📊 Test Sonuçları

### 29 Ekim 2026 — gerçek E5 / ChromaDB / .NET / arayüz akışı

- Kullanıcının izniyle `intfloat/multilingual-e5-base` kuruldu. Gerekli model dosyaları toplam **1.134.355.035 bayt (yaklaşık 1,13 GB)**; model revision'ı `d128750597153bb5987e10b1c3493a34e5a4502a`. Safetensors ağırlığının SHA256 değeri doğrulandı. Yinelenen PyTorch ve ONNX ağırlıkları indirilmedi.
- İlk indirme yeniden başlatılırken yaklaşık 199 MB tekrar aktarım oldu; eski 765 MB'lık kısım HTTP Range ile tamamlandı. Gereksiz yarım kopya temizlendi. Model önbelleğinde ikinci fiziksel ağırlık kopyası oluşturulmadı.
- API `HF_HUB_OFFLINE=1` ile açıldı. E5 CPU üzerinde, Gemma LM Studio'da çalıştı. `/health` sonucu `ok`, kayıt sayısı **1695**, BM25 aktif parça sayısı **1692**. GPU kullanımı yaklaşık **2,6 GB** kaldı.
- Veritabanı test öncesi yedeklendi. Test sonrasında kayıt ve metadata karşılaştırması yapıldı; veri kaybı veya yeniden indeksleme olmadı, migration sayısı **18** kaldı.
- Tarayıcı → ASP.NET Core → FastAPI → gerçek E5 / ChromaDB → gerçek Gemma → SSE → tarayıcı zinciri çalıştırıldı. Basit örnek olayın yanıtı tamamlandı; çok fiilli örnekte kaynak araması ve kontrollü iptal denendi.
- Gerçek arayüzde ilerleme aşamaları, akan metin, durdurma, kısmi yanıt işareti, yenileme sonrası kayıt, tek düğmeyle silme, kayıt kapatma ve aktif işlem sırasında silinen mesajların geri gelmemesi doğrulandı.
- Belirsiz olayda tek ek soru ve atlama seçeneği denendi. Soru atlandığında somut fiil hâlâ belirlenemiyorsa suç/ceza tahmini yapılmadan kısa açıklama döndürülür; ikinci soru sorulmaz.
- **18 kod/API regresyon testi geçti.** .NET derlemesi hatasız tamamlandı. Bu kontroller teknik akışı doğrular; küçük yerel modelin hukuki değerlendirmeleri ayrıca uzman ve örnek vaka kontrolü gerektirir.
- Bu oturumda arayüz `http://localhost:15173`, gateway `http://localhost:8080`, FastAPI `http://127.0.0.1:8000` adreslerinde çalıştırıldı. Normal frontend başlangıcı için yukarıdaki varsayılan 5173 portu kullanılabilir.

### 29 Ekim 2026 — izole Python ortamı

- `hukuk` adlı Conda ortamı Python 3.11.17 ile yerel Conda önbelleğinden oluşturuldu; diğer ortamların paketleri değiştirilmedi.
- CPU PyTorch dahil 105 Python kütüphanesi/paket dosyası indirildi; wheel dosyalarının toplamı **281.481.941 bayt (281,5 MB)**. Çözümleme önbelleği yaklaşık 18 MB idi; metadata ile toplam indirme yaklaşık 300 MB düzeyindedir. Model dosyası indirilmedi.
- Paketlerin SHA256 değerleri doğrulanıp kurulum tamamen yerel wheel dosyalarından yapıldı. `pip check` bağımlılık sorunu bulmadı. PyTorch sürümü `2.15.0+cpu`; CUDA derlemesi yok.
- Gerçek FastAPI/Pydantic/Starlette kütüphaneleriyle JSON ve SSE uçları dahil ilk aşamada **17 test geçti**: `conda activate hukuk` ardından `python -m unittest -v test_main`. Ek soru atlama kontrolüyle sayı 18'e çıktı. Testlerde LM Studio ve veri arama sınırları sahte nesnelerle temsil edilir; model indirilmez.
- Paketlerin import kontrolü geçti. Bu ilk aşamada E5 dosyaları yoktu; sonraki kullanıcı izniyle model kurulup yukarıdaki gerçek uçtan uca kontrol tamamlandı.

### 28 Ekim 2026 — çevrimdışı kontrol

- İnternetten paket, model veya başka dosya indirilmedi.
- Mevcut Gemma 4 E2B ile açık olayda kavram çıkarma, belirsiz olayda tek ek soru ve atlama sonrası ikinci sorunun kod tarafından engellenmesi kontrol edildi.
- Kavram çıkarma için düşünme açık benzer denemeler yaklaşık 11–12 saniye, `reasoning_effort=none` ile kısa denemeler yaklaşık 0,9–1,3 saniye sürdü. Bunlar küçük örneklerdir; genel hız/kalite ölçümü sayılmaz.
- Mevcut Chroma SQLite verisi salt okunur açılarak BM25, 1692 aktif parça üzerinde kontrol edildi. Başlık ağırlığı sonrası `hakaret` ve `hırsızlık` sorgularında ilgili temel madde ilk sıraya geldi. Bu kontrol dense arama kanalını çalıştırmaz.
- Gerçek modelle **önceden seçilmiş üç kaynak metni** üzerinden mütalaa akışı kontrol edildi: ilk içerik yaklaşık 24,7 saniye, tamamlanma yaklaşık 71,6 saniye; bitiş nedeni `stop`. Bu süre tüm RAG pipeline'ının süresi değildir.
- Yanıtta olayda verilmeyen bir ayrıntının varsayıldığı görüldü. Akışın tamamlanması hukuki doğruluğun doğrulandığı anlamına gelmez; gerçek vakalarla uzman değerlendirmesi hâlâ gerekir.
- FastAPI, Pydantic ve Starlette ile JSON/SSE API testleri dahil **18 regresyon testi geçti** (`conda activate hukuk` ardından `python -m unittest -v test_main`). LM Studio ve arama sınırları testlerde sahte nesnelerle temsil edilir.
- Gerçek E5 → ChromaDB → Gemma akışı .NET gateway ve tarayıcı arayüzüyle denendi: yanıt akışı, kaynaklar, iptal, sohbet kaydı, silme ve kaydı kapatma doğrulandı. ChromaDB'deki **1695 kayıt** ve indeks verisi test öncesi/sonrası karşılaştırılarak korundu.

Aşağıdaki puanlar önceki sürümün tarihsel sonuçlarıdır; yeni model/aramaya ait kalite puanı değildir.

| Vaka | Puan |
|---|---|
| WhatsApp grup hakaret | 4/10 |
| Eski sevgili şantaj | 4/10 |
| Trafik tartışması (Multi-Query + Ontoloji sonrası) | 6/10 |
| Ofis saldırı (5 suç tespiti) | 6/10 |

Doğruluk oranı **%60-80** aralığında. Çoklu suç tespiti, içtima değerlendirmesi, temel nitelendirmeler doğru çalışıyor. Nitelikli hallerin tespiti ve içtima derinliği geliştirilmeye devam ediyor.

---

## 🎯 Roadmap

- [x] Hybrid Search (BM25 + Dense embedding)
- [x] Gerçek ilerleme aşamaları ve streamed response
- [x] Silinebilir, kapatılabilir yerel sohbet kaydı
- [x] Olay başına en fazla bir ek soru ve atlama seçeneği
- [x] Arama kalitesini örnek vakalarla ölçme (`eval/`, 18 vaka)
- [x] Fıkra bazında ceza tablosu ve ceza aralığı doğrulaması
- [x] Şikâyet, uzlaştırma, önödeme ve zamanaşımı için kurallı usul tablosu
- [x] Atıf denetimi, dosya ve süre takibi
- [ ] Mevzuat verisini 7589 ve 7593 sayılı Kanunlara göre güncelleyip yeniden indeksleme
- [ ] Ölçüm setini genişletme ve yanıt kalitesini (LLM çıktısı) otomatik puanlama
- [ ] Her suç için ayrı mütalaa çağrısı ve cross-encoder re-ranker (gerekirse)
- [ ] Sınırlı konuşma bağlamı (mevcut kayıt özelliği modele geçmişi göndermez)
- [ ] Ek kanunlar (TMK, İİK)

---

## ⚠️ Sınırlamalar

- 🚫 **Hukuki danışmanlık yerine geçmez.** Eğitim ve araştırma amaçlıdır.
- 🚫 Üretilen mütalaalar bir avukat tarafından mutlaka doğrulanmalıdır.
- 🚫 Halüsinasyon riski mevcuttur.
- 🚫 Önceki ölçümlerde tek cevap 4-7 dakika sürüyordu. Akan yanıt beklemeyi görünür kılar; toplam süreyi tek başına azaltmaz. Yeni sürümün gerçek Gemma hız ve kalite ölçümü ayrıca yapılmalıdır.
- Embedding modeli CPU üzerinde çalışır; 4 GB VRAM üzerinde Gemma'ya alan bırakılır. Analizler API süreci içinde sırayla işlenir; tek worker ile çalıştırın. Ek reranker veya büyük model eklenmemiştir.

### Sohbet kaydı ve silme

Son 100 mesaj aynı tarayıcı profilinin `localStorage` alanında saklanır; backend sohbet veritabanı oluşturmaz. **Sohbeti sil** hem ekrandaki hem kalıcı kaydı kaldırır ve devam eden isteği iptal eder. **Sohbeti bu tarayıcıda kaydet** kapatılırsa önceki kalıcı kayıt silinir; mevcut mesajlar sayfa kapanana kadar ekranda kalır. Kayıt şifreli değildir; tarayıcı profilini kullanan kişi erişebilir. API soru metnini ve cevap gövdesini loglamaz.

Ek soru önerildiğinde kısa bilgi yazılabilir veya **Mevcut bilgilerle yanıtla** seçilebilir. Normal sorular birbirinden bağımsızdır; yalnızca bu tek netleştirme yanıtı asıl olayla birlikte modele gönderilir.

Arayüz API adresi isteğe bağlı `VITE_API_URL` ile değiştirilebilir (varsayılan `http://localhost:8000/api/v1/analyze`). Tek analiz ucu SSE akışıdır: `POST /api/v1/analyze/stream`. Sağlık kontrolü: `GET /health`. İstek alanları: `soru`, isteğe bağlı `ek_bilgi` (en çok 1200 karakter), `ek_soru` ve `ek_soru_yanitlandi`.

---

## 📁 Proje Yapısı

```
├── backend/                        # Python API (FastAPI) ve araçları
│   ├── main.py                     # FastAPI: açılışta yükleme, SSE ucu, /health
│   ├── config.py                   # .env ayarları
│   ├── pipeline.py                 # Analiz akışı: Aşama 1 → 2 → 2.5 → 3, SSE
│   ├── prompts.py                  # LLM promptları (tercüman, mütalaa, eksik suç)
│   ├── retrieval.py                # Hibrit arama: E5 + BM25 + başlık eşleşmesi, RRF
│   ├── penalties.py                # Fıkra bazında ceza tablosu ve ceza aralığı doğrulaması
│   ├── tck_indeksleme.py           # ChromaDB indeksleme scripti
│   ├── docker_setup.py             # Docker setup: E5 önbelleği + indeksleme
│   ├── test_main.py                # Model/GPU gerektirmeyen regresyon testleri (23)
│   └── requirements.txt            # Python bağımlılıkları
│
├── frontend/                       # React + Vite + Tailwind UI
│   └── src/
│       ├── components/             # Chat, MessageBubble, MessageContent, EmptyState, TypingIndicator
│       └── lib/                    # SSE okuyucu, yerel sohbet kaydı, kaynak referansı ayrıştırma
│
├── data/
│   ├── rag/                        # 5 RAG JSON: TCK, gerekçeler, CMK, CGTİK, genel hükümler
│   ├── ontoloji/                   # Hukuk ontolojisi (118 kavram, 578 eşleme)
│   ├── ham/                        # Ham kaynaklar: PDF, ara JSON, txt (yalnızca yerelde, gitignore)
│   └── chromadb/                   # Yerel vektör indeksi (yalnızca yerelde, gitignore)
│
├── eval/                           # Ölçüm seti (vakalar.json) ve arama değerlendirme scripti
├── docker/nginx.conf               # Arayüz sunumu ve FastAPI'ye SSE proxy
├── Dockerfile                      # Python API ve frontend/Nginx derleme hedefleri
├── compose.yaml                    # İlk hazırlık, API ve web servisleri
└── .env.example                    # Konfigürasyon şablonu
```

---

## 📜 Lisans

Bu proje eğitim amaçlıdır. TCK metinleri kamu malıdır (Resmi Gazete).
