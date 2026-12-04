# 🗂️ Değişiklik Günlüğü ve Geri Alma Rehberi

Her iyileştirme adımı GitHub'da bir **etiket (tag)** olarak saklanır. Bilgisayarda her sürüm için ayrı klasör tutulmaz; git aynı dosyaları bir kez saklar ve eski sürüme etiket adıyla dönülür.

- GitHub'daki tüm sürümler: <https://github.com/beratoz/gemma_ile_hukuk/tags> (her biri zip olarak da indirilebilir)
- `.env`, `data/chromadb/`, `data/ham/` ve modeller repoda **yoktur**; sürüm değiştirmek onlara dokunmaz.

## Sürümler

| Etiket | Tarih | Özet | Ölçüm (12B, 6 soru × 2) |
|---|---|---|---|
| `adim-0-baslangic` | 4 Ara 2026 | İyileştirmelerden önceki hal (E5 + Gemma 4) | Kaynak %65 · yanıtta atıf %70 · arama (LLM'siz) %90 |
| `adim-1-hizli-duzeltmeler` | 4 Ara 2026 | Çıktı sınırı, ontoloji düzeltmeleri, ceza tablosu, ölçüm düzeltmesi | Kaynak %70 · yanıtta atıf %68 · arama (LLM'siz) %95 |
| `adim-2-arama` | 4 Ara 2026 | Kavram kotası, kanun metni önceliği, gerekçe/doktrin sınırı, ilişkili maddeler | Kaynak **%100** · yanıtta atıf **%98** · arama (LLM'siz) %95, ek maddeler %100 |
| `adim-3-kavram` | 4 Ara 2026 | Suç/kurum ayrı kavram çıkarma, özgü suç kuralı, ontolojide irtikap/yolsuzluk düzeltmesi | Kaynak %100 · yanıtta atıf %92 · arama (LLM'li) %100 · yanlış irtikap/müstehcenlik **0** |
| `adim-4-mutalaa` | 4 Ara 2026 | Şikâyet kuralı + tabloda şikâyet kapsamı, genişletilmiş aralık kontrolü, kusurluluk/teşebbüs/iştirak, sıcaklık A/B (0.1 kaldı) | Kaynak %100 · yanıtta atıf %95 · şikâyet hatası **0** · otomatik uyarı 0 |
| `danisma-testi-1` | 4 Ara 2026 | 30 yeni danışma sorusuyla ölçüm (backend kodu değişmedi) | *30 soru × 1:* kaynak %82 · yanıtta atıf %77 · elle: 19 doğru / 7 kısmen / 4 yanlış |
| `adim-5-danisma-duzeltmeleri` | 4 Ara 2026 | Danışma testinin bulduğu 3 düzeltme: TCK 139 şikâyet kapsamı (135/136/138 resen), HAGB/paraya çevirme koşullu kuralı, aralık kontrolünde bitişik sayılar ve oranla türetilen aralıklar | Kaynak %100 · yanıtta atıf %92 · otomatik uyarı 0 · *30 soru:* kaynak %85 · atıf %77 · kanunen mümkün olmayan HAGB/paraya çevirme **5 → 0** |
| `danisma-testi-2-e2b` | 4 Ara 2026 | Aynı kodla (adım 5) 30 soru Gemma 4 E2B ile; adım 5'in 12B yanıtlarının elle incelemesi; eski/yeni kodla tekrar testi (backend kodu değişmedi) | *28 ortak soru:* 12B kaynak %86 / atıf %78 · E2B %64 / %61 · elle 12B 14/12/4 · E2B 0/13/15 (+2 yanıtsız) |

## Nasıl geri dönülür?

```powershell
# 1) Eski bir sürüme sadece bakmak (dosyalar o sürüme döner, sonra main'e geri gelinir)
git checkout adim-0-baslangic
git checkout main

# 2) Bir adımı tamamen geri almak (geçmiş silinmez, yeni bir "geri alma" commit'i oluşur)
#    Etiket, o adımın merge commit'ini gösterir.
git revert -m 1 adim-1-hizli-duzeltmeler
git push origin main

# 3) Tek bir dosyayı eski sürümdeki haline getirmek
git checkout adim-0-baslangic -- backend/prompts.py
```

- Sonraki adımlar öncekine dayanıyorsa, eski bir adımı geri almak çakışma çıkarabilir; o durumda en kolayı 1. yolla o sürüme bakmak ya da adımları sondan başa doğru geri almaktır.
- Ontoloji veya backend kodu değiştiyse API'yi yeniden başlatmak yeterlidir (`durdur.bat` → `baslat.bat`). Yeniden indeksleme gerekirse ilgili adımda ayrıca yazılır.

---

## `danisma-testi-2-e2b` — 4 Aralık 2026

**Amaç:** "12B'ye geçmek gerekli miydi?" sorusunu aynı kodla cevaplamak. İlk E2B–12B karşılaştırması 6 soruyla ve adım 1–5'ten önceki kodla yapılmıştı. Yalnızca ölçüm; uygulama kodu değişmedi.

| Dosya | Değişiklik |
|---|---|
| `eval/sonuclar/danisma30-adim5-e2b.{json,md}` | 30 soru, adım 5 kodu, Gemma 4 E2B (`google/gemma-4-e2b`, 16384 bağlam). Ölçüm aracı model adını `.env`'den okuduğu için kayda önce 12B yazılmıştı; elle düzeltildi |
| `eval/sonuclar/LLM_KARSILASTIRMA_DANISMA.md` | 12B ve E2B'nin soru bazında karşılaştırması (`karsilastir` çıktısı) |
| `eval/sonuclar/tekrar-esin-adim{4,5}.{json,md}`, `tekrar-olasi-suc-adim{4,5}.{json,md}` | Sorunlu sorular eski (`danisma-testi-1`) ve yeni (adım 5) kodla 12B'de 2–3'er kez |
| `eval/sonuclar/DANISMA_TESTI.md` | E2B karşılaştırması (soru soru), adım 5 sonuçlarının elle incelemesi ve tekrar testi |
| `README.md` | "12B gerekli miydi?" bölümü; eski LLM karşılaştırmasına güncelleme notu |

**Sonuç (28 ortak soru; E2B 2 soruda yalnızca netleştirme sorusu sordu):**

| | 12B | E2B |
|---|---:|---:|
| Kaynak kapsaması | %86 | %64 |
| Yanıtta atıf | %78 | %61 |
| Elle (30 soru): doğru / kısmen / yanlış / yanıtsız | 14 / 12 / 4 / 0 | 0 / 13 / 15 / 2 |
| Ortalama süre | 61,3 sn | 18,0 sn |

- E2B'nin 15 yanlışının 7'sinde asıl neden kavram çıkarma (taksir → kasten yaralama, gasp → hırsızlık, kasadan para → rüşvet/zimmet). Arama kodu aynı olduğu halde kaynak kapsaması düşüyor.
- E2B prompt kurallarına daha az uyuyor (kamu görevlisi yokken zimmet; şikâyette çelişki), nitelikli hal ve indirimleri kaçırıyor (252/4, 234/2, 191/2, 123/A). HAGB kuralına iki model de uydu (0 hata).
- Karar: 12B kalıyor.

**Adım 5'in elle incelemesi (düzeltme):** Adım 5 sonrası 12B yanıtları soru soru puanlanınca 19/7/4 yerine 14/12/4 çıktı. Bu adımda önce "yeni gerileme yok" denmişti; bu eksik bir incelemeydi. Nedenleri ayırmak için tekrar testi yapıldı:
- Eşe karşı yaralamada 86/3-a: eski kodla 3 denemenin 3'ü yanlış, yeni kodla 1 doğru, 1 kısmen, 1 yanlış. Hata adım 5'ten değil. Asıl neden ceza tablosunda: uzun 86/3 cümlesi kısaltılırken "a) üstsoy, altsoy, eş veya kardeşe karşı" bendi kesiliyor; model "şikâyet aranmaksızın"ı görüyor ama eşe uygulandığını göremiyor.
- Dayanaksız ek suç başlıkları (250, 157, 159, 163): iki kodda da 8 denemenin 5'inde. Adım 5'ten değil, model değişkenliği.
- Çıkarım: tek çalıştırmalı elle puan ±5 yanıt oynayabiliyor; kritik sorular 2–3 kez çalıştırılmalı.

**Yeni açık konular:** bentli fıkralarda tablo kısaltmasının bent listesini koruması; ölçüm aracının model adını çalışan ortamdan da okuyabilmesi.

**Geri alma:** Yalnızca ölçüm ve belge dosyaları; `git revert -m 1 danisma-testi-2-e2b`.

---

## `adim-5-danisma-duzeltmeleri` — 4 Aralık 2026

**Amaç:** 30 soruluk danışma testinin bulduğu üç kod/prompt hatasını düzeltmek (raporda öncelik 1–3). Ontoloji eklemesi (öncelik 4) bilerek yapılmadı: o 30 sorudan bakarak eklenirse set bağımsız ölçüm olmaktan çıkar.

| Dosya | Değişiklik | Neden |
|---|---|---|
| `backend/penalties.py` | `SIKAYET_MADDELERI`'nden TCK 135, 136, 137, 138 çıkarıldı. Tablodaki kapsam artık aralık değil liste: `TCK 139/1 (yalnızca TCK 132, 133, 134 için)`, `TCK 131/1 (yalnızca TCK 125, 127, 129, 130 için)` | TCK 139 kişisel verilerin kaydedilmesini (135), verileri verme/ele geçirmeyi (136) ve yok etmemeyi (138) açıkça hariç tutar; 137 yalnızca nitelikli hal maddesidir. Eski tablo "132–138" yazdığı için bir yanıt 136'yı şikâyete bağlı saydı |
| `backend/penalties.py` | Aralık kontrolü kanundaki bitişik sayıları okuyor ("onbeş yıla" → "on beş yıla") | 35/2 ("onsekiz") ve 149/1 ("onbeş") metinleri okunamıyor, doğru yazılan aralık yanlış alarm veriyordu |
| `backend/penalties.py` | Kaynakta kesin oranlı artırım/indirim ifadesi varsa ("yarı oranında artırılır", "bir kat artırılır", "yarı oranında indirilir" …), kaynaktaki bir aralığın o oranla hesaplanmış hali (±%2, en az 3 gün tolerans) kaynaklı sayılıyor. "Oranına kadar" gibi belirsiz oranlar alınmadı | 89/2-b ile ×1,5 ve 252/4 ile ÷2 doğru hesaplanan aralıklar yanlış alarm veriyordu |
| `backend/prompts.py` | `MUTALAA_PROMPTU`: örnek cümledeki "İlk suç ise HAGB veya paraya çevirme ihtimali var" kaldırıldı; yerine **HAGB KURALI**: HAGB yalnızca hükmolunan ceza 2 yıl veya daha azsa (CMK 231/5) ve kasıtlı suçtan önceki mahkûmiyet yoksa; paraya çevirme kural olarak 1 yıl veya daha az hapiste (TCK 49/2, 50/1), taksirli suçlarda daha uzun hapiste de (50/4, bilinçli taksir hariç). Önce suçun alt sınırına bakılır; alt sınır uygun değilse hiç anılmaz, uygunsa koşullu yazılır. 5. adım, Pratik Sonuç ve son özet satırı bu kurala bağlandı | Örnek cümle 30 yanıtın 24'üne kalıp olarak geçti; 10–15 yıllık nitelikli yağmada HAGB, alt sınırı 2 yıl olan suçlarda paraya çevirme yazıldı |
| `backend/prompts.py` | ŞİKÂYET kuralı: tablodaki "(yalnızca TCK ... için)" kapsamında sayılmayan suçlara şikâyet şartı uygulanmaz | Kapsam artık aralık değil liste olduğu için kural metni de buna uyduruldu |
| `backend/test_main.py` | 3 yeni test (bitişik sayılar, oranla türetilen aralık: artırım/indirim/oran yoksa uyarı, kişisel veri suçlarında şikâyet kapsamı); hakaret kapsamı testi güncellendi; 38 test | |
| `eval/sonuclar/danisma30-adim5-12b.{json,md}`, `adim5-12b.{json,md}` | Gerçek LM Studio sonuçları (30 soru × 1, 6 soru × 2) | |
| `eval/sonuclar/ADIMLAR_KARSILASTIRMA.md`, `DANISMA_TESTI.md` | Adım 5 sütunu ve "Adım 5 sonrası" bölümü | |

**Ölçüm — 30 danışma sorusu** (`danisma-testi-1` → `adim-5`, her soru 1 kez)

| | danisma-testi-1 | adim-5 |
|---|---:|---:|
| Kaynak kapsaması | 32/39 = %82 | 33/39 = **%85** |
| Yanıtta atıf | 30/39 = %77 | 30/39 = %77 |
| Otomatik kontrol uyarısı | 4 (dördü de yanlış alarm) | 3: **1 gerçek hata** + 2 iki suçun cezasının toplamı |
| HAGB / paraya çevirme geçen yanıt | 24/30 | 27/30 |
| Kanunen mümkün olmayan HAGB / paraya çevirme | 5 | **0** |
| 136'yı şikâyete bağlı sayan yanıt | 1 | **0** |
| Ortalama süre | 58,0 sn | 60,7 sn |

- Yakalanan gerçek hata: bıçaklı yaralama yanıtı 86/1'i "altı aydan üç yıla" yazdı; kanun "bir yıl altı aydan üç yıla". Diğer iki uyarı iki suçun aralıklarının toplanması (141 + 158 → "4 yıldan 13 yıla"; 85 + 176 → "iki yıldan yedi yıla"): kaynakta tek bir aralık olarak geçmediği için uyarı veriyor; yanlış hesap değil.
- Eski sonuçlar yeni kontrolle yeniden denetlendi: danışma testindeki 4 yanlış alarm 0'a, `adim4-12b-t1`'deki 1 yanlış alarm 0'a indi; `embeddinggemma-2`'deki gerçek yanlış aralık (86/2 "altı aydan bir yıla") hâlâ yakalanıyor.
- Kaynak kapsamasındaki artış (düğünde havaya ateşte 170 geldi) kavram çıkarma değişkenliği; bu adımın değişikliklerinden kaynaklanmıyor. Yanıtta atıfta komşu kavgası 1 → 0 göründü, ama yanıt "CMK Madde 254/1 ve 253" yazmış; ölçüm "CMK" öneki olmayan 253'ü saymıyor.

**Ölçüm — 6 soru × 2:** kaynak 40/40 = %100, yanıtta atıf 37/40 = %92 (adım 4'te %95; kavga ve HAGB sorularında birer denemede 1–2 madde anılmadı, kaynaklar aynı), otomatik uyarı 0, ortalama 62,8 sn. 12 yanıtın 9'unda HAGB/paraya çevirme geçiyor, hiçbiri kanuna aykırı değil (internet dolandırıcılığında alt sınır 4 yıl olduğu için "HAGB mümkün değil" doğru yazıldı).

**Kalan sorunlar (bu adımda düzeltilmedi):**
- `data/rag/cmk_rag.json` CMK 231'in eski hali: AYM'nin 231/5–14 iptal dipnotu var, 7589 sayılı Kanunla (RG 31/7/2026) yeniden yazılan metin yok. Eşikler (2 yıl, 5 yıl denetim) değişmedi, ama 231/14'ün yeni istisnaları kaynaklarda görünmüyor. Veri güncellenip yeniden indekslenmeli.
- HAGB kuralı TCK 50/2'yi kapsamıyor (seçimlik cezada hapis seçilirse artık paraya çevrilmez). Bir yanıt 136'nın alt sınırını "iki yılı aşıyor" diye yazdı (alt sınır tam 2 yıl); üç yanıt HAGB'nin sabıka şartını da 231/5'e dayandırdı (eski metinde 231/6-a; promptta iki şart aynı cümlede); iki yanıt prompttaki "HAGB kuralı" adını kullanıcıya yazdı.
- Olayda dayanağı olmayan "olası" suçlar: müdürün cinsel mesajlarında "müdür kamu görevlisiyse" diye TCK 250 (irtikap) ve 94 (işkence), karşılıksız çekte 159/1 ayrı suç başlığı olarak yazıldı. Kaynaklar önceki çalıştırmayla aynı; mütalaa değişkenliği.
- Ontoloji eksikleri (165, 245, 154, 167, CMK 154) duruyor: çalıntı telefon hâlâ 141, tarla hâlâ 151 ile değerlendiriliyor. Eklendiğinde etkisi yeni ve ayrı bir soru setiyle ölçülmeli.

**Geri alma:**

```powershell
# Adımın tamamı
git revert -m 1 adim-5-danisma-duzeltmeleri
# Yalnızca kod (ölçüm dosyaları kalsın)
git checkout danisma-testi-1 -- backend/penalties.py backend/prompts.py backend/test_main.py
```

Yeniden indeksleme gerekmez; API'yi yeniden başlatmak yeterli.

---

## `danisma-testi-1` — 4 Aralık 2026

**Amaç:** Adım 1–4'ün yeni sorulara genellenip genellenmediğini ölçmek. Önceki ölçümlerin 6 sorusu bazı düzeltmelerde örnek alındığı için bağımsız değildi.

| Dosya | Değişiklik |
|---|---|
| `eval/danisma_sorulari.json` | **Yeni.** Hukuk bürosuna danışan birinin dilinde 30 soru, 39 beklenen madde; her soruda beklenen fıkra/aralık, şikâyet durumu ve "tuzak" notu (`data/rag/` metinleriyle doğrulandı). Netleştirme sorusu soran 2 soruya danışanın sabit yanıtı (`ek_bilgi`) eklendi |
| `eval/embedding_karsilastirma.py` | `calistir --sorular <dosya>` ile başka bir soru dosyası kullanılabiliyor; beklenen maddede alternatif yazılabiliyor (`"TCK 204\|TCK 207"`: biri yeterli) |
| `eval/sonuclar/danisma30-12b.{json,md}` | Ham sonuç ve 30 yanıtın tamamı |
| `eval/sonuclar/DANISMA_TESTI.md` | Soru soru hukuki inceleme, bulgular ve önerilen düzeltmeler |

**Sonuç:** kaynak kapsaması %82 (6 soruluk sette %100), yanıtta atıf %77, ortalama 58 sn. Elle inceleme: 19 doğru, 7 kısmen, 4 yanlış. Yanlışların dördünde de doğru madde kaynaklara gelmedi (165, 245, 170, 154 ontolojide yok).

**Bulunan ve henüz düzeltilmeyen sorunlar** (ayrıntı ve öncelik sırası raporda):
- `backend/penalties.py`: `SIKAYET_MADDELERI` 135, 136 ve 138'i de TCK 139'a bağlıyor; kanun bunları açıkça hariç tutar. Tablo "yalnızca TCK 132–138 için" yazdığı için bir yanıt 136'yı şikâyete bağlı saydı.
- `backend/prompts.py`: örnek cümle ("İlk suç ise HAGB veya paraya çevirme ihtimali var") 24/30 yanıta kalıp olarak geçti; 10–15 yıllık suçta bile HAGB yazıldı.
- `backend/penalties.py`: otomatik kontrolün 4 uyarısı da yanlış alarm: bitişik sayı kelimeleri ("onbeş", "onsekiz") ve artırım/indirimle türetilen aralıklar tanınmıyor.
- Ontoloji: 165, 245, 170, 154, 167 ve müdafi ile görüşme (CMK 154) yok. Bu 30 sorudan bakarak eklenirse, etkisi yeni ve ayrı bir soru setiyle ölçülmeli.

**Geri alma:** Yalnızca ölçüm dosyaları eklendi; `git revert -m 1 danisma-testi-1` hepsini kaldırır. Uygulamanın davranışı değişmez.

---

## `adim-4-mutalaa` — 4 Aralık 2026

**Amaç:** Mütalaada şikâyet genellemesini, kaçan ceza aralıklarını ve yanlış otomatik uyarıları azaltmak; Google'ın Gemma 4 için önerdiği sıcaklığı denemek.

| Dosya | Değişiklik | Neden |
|---|---|---|
| `backend/penalties.py` | Ceza tablosunda ayrı şikâyet maddesinin satırına kapsam eklendi: `TCK 139/1 (yalnızca TCK 132–138 için)`, `TCK 131/1 (yalnızca TCK 125–130 için)` | 139'un metni "bu bölümde yer alan suçlar" diyor; model hangi maddelerin o bölümde olduğunu bilmediği için şikâyet şartını şantaja (107) da uyguladı |
| `backend/penalties.py` | Otomatik aralık kontrolü genişledi: tek sınırlı süreler ("üç yıla kadar"), rakamlı aralıklar ("1-3 yıl"), ondalıklı süreler ("1,5 yıldan 4,5 yıla"); "iki yıl veya daha az" üst sınır sayılıyor; kanuni alt sınırdan türetilen aralık ("alt sınırı dört yıldan az olamaz" + "on yıla kadar" → "4 yıldan 10 yıla") kaynaklı sayılıyor | Önceki kontrol yalnızca "X'den Y'ye kadar" kalıbını görüyordu; "Şantaj (1-3 yıl)" gibi ifadeler kontrol dışıydı, 158/1-f'den doğru türetilen aralık ise yanlış uyarı veriyordu |
| `backend/prompts.py` | `MUTALAA_PROMPTU`: **ŞİKÂYET kuralı** — her suç için ayrı ve dayanağıyla yazılır; tabloda/kaynakta o suç için şikâyet hükmü yoksa "Verilen kaynaklarda bu suç için şikâyet şartı yer almıyor; kanunda şikâyet öngörülmeyen suçlar resen soruşturulur"; "hepsi şikâyete bağlı" gibi toplu genelleme yasak. "Şikâyete tabi / resen ayrımı (genel bilgi)" izni kaldırıldı | Model genel bilgiyle "şantaj genellikle şikâyete bağlı", "bu suçların tamamı şikâyete bağlı" yazıyordu |
| `backend/prompts.py` | 4. adım (hukuka aykırılık) içine koşullu cümle: dayanağı varsa haksız tahrik (29), hata (30), yaş küçüklüğü (31), akıl hastalığı (32), teşebbüs (35), faillik/azmettirme/yardım (37–39); dayanağı yoksa hiç anılmaz | Şablonda kusurluluk ve iştirak yoktu. İlk denemede ayrı "5. Kusurluluk" başlığı eklendi, ama model dayanak yokken de "Bilgi bulunmamaktadır" satırları yazdı; bu yüzden ayrı başlık kaldırıldı |
| `backend/pipeline.py` | Mütalaa sıcaklığı / top_p / top_k `.env`'den ayarlanabilir (`ANSWER_TEMPERATURE`, `ANSWER_TOP_P`, `ANSWER_TOP_K`); varsayılan **0.1** (değişmedi) | Sıcaklık A/B testi için |
| `eval/embedding_karsilastirma.py` | Sonuç kaydına mütalaa örnekleme ayarı yazılıyor | |
| `backend/test_main.py` | 4 yeni test (tek sınır + rakamlı aralık, ondalıklı süre, türetilmiş aralık, örnekleme ayarları); şikâyet kapsamı testi güncellendi; 35 test | |

**Sıcaklık A/B (adım 4'ün ilk taslağı, 6 soru × 2, `eval/sonuclar/SICAKLIK_KARSILASTIRMA.md`):**

| | Sıcaklık 0.1 | Sıcaklık 1.0, top_p 0.95, top_k 64 (Google önerisi) |
|---|---|---|
| Kaynak kapsaması | %100 | %100 |
| Yanıtta atıf | 36/40 = %90 | 39/40 = **%98** |
| Ortalama süre | 62,7 sn | 69,8 sn |
| Hukuki hata (elle inceleme) | 1: bir denemede "116/4 şikâyete bağlı" | 3: iki denemede "mala zarar verme şikâyete tabi" (142/4'e aykırı), bir denemede olayda dayanağı olmayan "alternatif suç" olarak TCK 159 |

- **Karar: 0.1 kaldı.** 1.0 daha çok maddeye atıf yaptı ama daha çok hukuki hata ve çelişki üretti; 12 denemede 3 maddelik atıf farkı gürültü sınırında. Proje geçmişinde de 0.3 denemesi sonuçları bozmuştu. İstenirse `.env`'de `ANSWER_TEMPERATURE=1.0`, `ANSWER_TOP_P=0.95`, `ANSWER_TOP_K=64` ile açılabilir.

**Ölçüm (Gemma 4 12B, 6 soru × 2, son hal):**

| | adim-3 | adim-4 |
|---|---|---|
| Kaynak kapsaması | 40/40 = %100 | 40/40 = %100 |
| Yanıtta atıf | 37/40 = %92 | 38/40 = **%95** |
| Otomatik kontrol uyarısı | 2 (ikisi de yanlış alarm) | **0** |
| Şikâyet bilgisinde hata (elle inceleme) | 1 ("bu suçların tamamı TCK 139/1 uyarınca şikâyete bağlı") | **0** |
| Dayanaksız "Bilgi bulunmamaktadır" dolgu satırı | – | 0 (ilk taslakta her yanıtta 2–3) |
| Ortalama süre | 63,4 sn | 66,6 sn |

- Şikâyet bilgisi 12 denemenin hepsinde doğru ve dayanaklı: kavgada 86/2 ve 131/1; gece hırsızlığında 142/4 gereği konut ihlali **ve** mala zarar için şikâyet aranmaz; şantaj resen, tehdidin "sair kötülük" hali ve özel hayat suçları (139/1) şikâyete bağlı; dolandırıcılık resen.
- Haksız tahrik (TCK 29) yalnızca dayanağı olan kavga sorusunda anıldı; diğer sorularda kusurluluk/teşebbüs cümlesi yazılmadı.
- Taslaklar ve sıcaklık denemesi: `eval/sonuclar/SICAKLIK_KARSILASTIRMA.md` (`adim4-12b` ilk taslak, `adim4-12b-t1` sıcaklık 1.0, `adim4-son-12b` seçilen hal, `adim4-alternatif-kurali-12b` geri alınan kural).
- **Denenip geri alınan:** Dolandırıcılık sorusunun bir denemesinde model, olayda borç ilişkisi yokken TCK 159'u (alacak tahsili amacıyla dolandırıcılık) "Suç 3: Alternatif Değerlendirme" başlığıyla işledi. Bunu yasaklayan bir "yaygın yanlış" satırı eklenince kalıp 1/2'den **2/2**'ye çıktı (küçük modelde olumsuz örnek öneri gibi çalıştı); satır geri alındı.
- **Hâlâ açık:** yukarıdaki TCK 159 "alternatif" kalıbı (1/12 deneme); birer denemede TCK 27 (meşru savunma) ve TCK 129 (kavga) anılmadı.

**Geri alma:** `git revert -m 1 adim-4-mutalaa` veya `git checkout adim-3-kavram -- backend/prompts.py backend/penalties.py backend/pipeline.py`. Yeniden indeksleme gerekmez.

---

## `adim-3-kavram` — 4 Aralık 2026

**Amaç:** Aşama 1'in (kavram çıkarma) yanlış suç üretmesini önlemek ve genel hüküm / usul kurumlarını (meşru savunma, haksız tahrik, HAGB…) ayrıca yakalamak.

| Dosya | Değişiklik | Neden |
|---|---|---|
| `backend/prompts.py` | `TERCUMAN_PROMPTU` yeniden yazıldı: çıktı `{"suclar": [...en fazla 5], "kurumlar": [...en fazla 3], "ek_soru"}`; adlar TCK/CMK madde başlığıyla aynı; failin kamu görevlisi olduğu söylenmiyorsa irtikap/rüşvet gibi özgü suçlar yazılmaz; "taşınır mal, zilyet" gibi unsur kelimeleri yazılmaz | Eski örnek `["hırsızlık", "taşınır mal", "zilyet"]` modele unsur kelimesi yazmayı öğretiyordu; suç ve kurumlar aynı 5'lik kotayı paylaşınca meşru savunma/HAGB gibi kurumlar düşebiliyordu |
| `backend/prompts.py` | `EKSIK_SUC_PROMPTU`: en fazla 3 kavram; "olabilir" suçları önerme kuralı | Eksik suç adımı şantaj sorusuna "müstehcenlik" ekliyor, yanlış TCK 226 kaynaklara giriyordu |
| `backend/pipeline.py` | `kavram_yanitini_coz` yeni biçimi okuyor (eski `"kavramlar"` ve virgüllü liste de kabul); eksik suç kavramları da resmi terime çevriliyor; kavram sınırı 5 suç + 3 kurum (toplam 8, eksik suçla en fazla 11) | |
| `backend/pipeline.py` | `resmi_terime_cevir`: kavram zaten bir resmi terimse değiştirilmiyor | Adım 1'deki çeviri, LLM'in doğru yazdığı "şantaj"ı **irtikap**'a, "rüşvet"i **yolsuzluk**'a çeviriyordu (ontolojide bu kelimeler o kavramların halk dili listesindeydi). Adım 1–2'de görülen "irtikap" kavramının asıl kaynağı buydu |
| `data/ontoloji/ceza_hukuku_ontolojisi.json` | `irtikap`'tan "şantaj", "zorla alma", "zorla para alma", "haraç kesme"; `yolsuzluk`'tan "rüşvet", "irtikap" çıkarıldı | İrtikap yalnızca kamu görevlisinin işleyebildiği bir suç (TCK 250); bu ifadeler şantaj/yağmaya aittir. Soru metninde "şantaj" geçince sözlük de irtikap ekliyordu |
| `backend/test_main.py` | 2 yeni test (suç/kurum ayrı sınır, resmi terimin başka kavrama çevrilmemesi); 31 test | |

**Ölçüm — arama, Aşama 1 LM Studio ile (`eval/arama_degerlendir.py --llm`, 12B):**

| | adim-2 (eski prompt) | yeni prompt, ontoloji düzeltmesi öncesi | adim-3 |
|---|---|---|---|
| Zorunlu maddeler (21) | %100 | %95 (rüşvet vakası düştü) | **%100** |
| Ek maddeler (5) | %100 | %100 | %100 |
| Şantaj vakasının kavramları | irtikap, kişisel veriler, şantaj, özel hayat | irtikap, **cinsel taciz**, şantaj, özel hayat | şantaj, kişisel veriler, özel hayat |
| Fazla/yanlış kavram örnekleri | "silahla nitelikli", "alkollü araç kullanımı", "kamu görevlisinin rüşvet alması" | | yok |

**Ölçüm (Gemma 4 12B, 6 soru × 2):**

| | adim-2 | adim-3 |
|---|---|---|
| Kaynak kapsaması | 40/40 = %100 | 40/40 = %100 |
| Yanıtta atıf | 39/40 = %98 | 37/40 = %92 |
| Şantaj sorusunda TCK 250 (irtikap) kaynaklarda | 2/2 denemede, **1. sırada** | 0/2 |
| Şantaj sorusunda "müstehcenlik" kavramı | 1/2 | 0/2 |
| Ortalama süre | 55,4 sn | 63,4 sn |
| Otomatik kontrol uyarısı | 1 | 2 (ikisi de "4 yıldan 10 yıla": 158'den türetilmiş aralık, adım 4'te ele alınacak) |

- Kavga sorusunda kurum olarak "haksız tahrik" çıkarıldı, TCK 29 kaynaklarda 3. sıraya yükseldi. İki denemenin kavramları ve kaynakları birebir aynı (kararlılık arttı).
- Yanıtta atıftaki 3 maddelik düşüş: TCK 129 kavgada iki denemede de anılmadı (adım 2'de 1/2), gece hırsızlığında bir denemede yalnızca 142 anıldı, temel madde 141 anılmadı. Kaynaklar aynı ve mütalaa promptu bu adımda değişmedi; fark mütalaa üretimindeki değişkenlik.
- **Hâlâ açık (adım 4):** şantaj sorusunun bir denemesinde "bu suçların tamamı TCK 139/1 uyarınca şikâyete tabidir" yazıldı. Yanlış: 139 yalnızca 132–138'i kapsar, şantaj (107) resen takip edilir. Aynı yanıtta "Şantaj (1-3 yıl)" rakamla yazıldığı için otomatik kontrolün dışında kaldı.

- Kavram çıkarmada düşünme (`CONCEPT_REASONING_EFFORT`) de denendi: arama sonucu aynı kaldı (%95, düzeltme öncesi), süre ~2 katına çıktı → kapalı bırakıldı.
- ⚠️ **Dikkat (uyumlama riski):** Prompttaki örneklerden ikisi ("bıçakla üstüme gelen adam" → meşru savunma; "ehliyetsiz, ceza ertelenir mi" → erteleme/HAGB) ve eksik suç promptundaki "özel fotoğrafı yaymakla tehdit tek başına müstehcenlik değildir" cümlesi, 6 test sorusundaki hatalara bakılarak yazıldı. Bu sorulardaki iyileşme kısmen bu yüzden olabilir; asıl ölçüm 30 soruluk testte.

**Geri alma:** `git revert -m 1 adim-3-kavram` veya `git checkout adim-2-arama -- backend/prompts.py backend/pipeline.py data/ontoloji/ceza_hukuku_ontolojisi.json`. Yeniden indeksleme gerekmez; API'yi yeniden başlatmak yeterli.

---

## `adim-2-arama` — 4 Aralık 2026

**Amaç:** Aramanın doğru maddeyi bulduğu halde kesmesini ve kanun metni yerine gerekçe/doktrin göndermesini önlemek.

| Dosya | Değişiklik | Neden |
|---|---|---|
| `backend/retrieval.py` | **Kavram kotası:** her kavramın en iyi kanun maddesi (başlıkta geçiyorsa o madde) garantili yer alır (en fazla 5) | Eski yöntem yalnızca RRF puanını topluyordu; 4 benzer kavram aynı madde grubunu şişirince "şantaj" ile bulunan TCK 107 9. sıraya düşüp kesiliyordu |
| `backend/retrieval.py` | **Kanun metni önceliği:** gerekçe/doktrin seçilirse önce o maddenin kanun metni eklenir; 8 kaynağın en fazla 3'ü gerekçe/doktrin | Meşru savunma sorusunda TCK 25'in doktrini ve gerekçesi geliyor, kanun metni gelmiyordu; ceza tablosu da bu yüzden boş kalıyordu |
| `backend/retrieval.py` | **İlişkili maddeler** (`ILISKILI_MADDELER`): 25→27, 86→87, 107→106, 125→129, 141→142/143, 157↔158, CMK 231→TCK 50/51 vb.; hakaret + yaralama birlikteyse 29 ve 129 (en fazla 3) | Verideki `referans_maddeler` alanı boş; 143 (gece), 27, 51, 129 hiç gelmiyordu |
| `backend/retrieval.py` | Türkçe kök (ilk 5 harf) BM25 için eklendi, **varsayılan kapalı** (`BM25_KOK_UZUNLUGU=5` ile açılır) | 36 kavram setinde ve 18 vakada ölçülebilir fark çıkmadı (114/120 ↔ 114/120) |
| `backend/test_main.py` | 3 yeni test (ilişkili madde kuralı, kanun metni önceliği + yorum sınırı, kavram garantisi); 29 test | |

**Ölçüm (Gemma 4 12B, 6 soru × 2):**

| | adim-1 | adim-2 |
|---|---|---|
| Kaynak kapsaması | 28/40 = %70 | 40/40 = **%100** |
| Yanıtta atıf | 27/40 = %68 | 39/40 = **%98** |
| Arama, LLM'siz (21 zorunlu / 5 ek madde) | %95 / %60 | %95 / **%100** |
| Ortalama süre | 58,5 sn | 55,4 sn |
| Otomatik kontrol uyarısı | 0 | 1 ("4 yıldan 10 yıla": 158/1-f alt sınırından doğru çıkarım, metinde birebir yok) |

- Meşru savunmada kol kırığı için 87/3 ve sınırın aşılması (TCK 27) değerlendirildi; gece hırsızlığında 143 uygulandı; kavgada 29 ve 129 doğru koşulla ele alındı; HAGB'de TCK 50/51 (erteleme, seçenek yaptırım) anlatıldı.
- ⚠️ **Dikkat:** İlişkili madde tablosu bu 6 sorudaki eksikler görülerek yazıldı; %100 sonucu bu sorulara kısmen uyumlanmış olabilir. Gerçek ölçüm 30 soruluk yeni testte yapılacak.
- **Hâlâ açık:** 12B şantaj sorusunda "irtikap" kavramı çıkardı (TCK 250 kaynaklara girdi); bir yanıtta "şantaj genellikle şikâyete bağlı" yazıldı (yanlış). Adım 3 ve 4'ün konusu.

**Geri alma:** `git revert -m 1 adim-2-arama` veya `git checkout adim-1-hizli-duzeltmeler -- backend/retrieval.py`. Yeniden indeksleme gerekmez.

---

## `adim-1-hizli-duzeltmeler` — 4 Aralık 2026

**Amaç:** Ölçerek bulunan, küçük ve düşük riskli hataları düzeltmek.

| Dosya | Değişiklik | Neden |
|---|---|---|
| `backend/pipeline.py` | Düşünme açıkken mütalaa çıktı sınırı 4000 → **7000** (4000 + 3000 düşünme payı) | 12B mütalaada 1350–1854 token düşünüyor; bir soruda 4000 sınırına yalnızca 840 token kalmıştı |
| `backend/pipeline.py` | LLM'in kavramları ontolojideki resmi terime çevriliyor (`resmi_terime_cevir`) | 12B "meşru müdafaa" yazınca "Meşru Savunma" başlıklı TCK 25 bulunamıyordu |
| `backend/retrieval.py`, `backend/pipeline.py` | Türkçe küçük harf (`turkce_kucuk_harf`): "İ" → "i", "I" → "ı" | `str.lower()` "İ"yi "i̇" yapıyor, sözlük eşleşmesi bozuluyordu |
| `backend/penalties.py` | Ceza tablosunda şikâyet satırları madde başına 5 satır sınırına takılmıyor; hakaret (125, 127, 129, 130) için TCK 131, özel hayat suçları (132–138) için TCK 139'un şikâyet satırı ekleniyor; tablo sınırı 1800 → 2400 karakter | 142/4 ("şikâyet aranmaz") tabloya girmiyordu; hakaretin şikâyet şartı tabloda hiç yoktu |
| `data/ontoloji/ceza_hukuku_ontolojisi.json` | "iftira" hakaretten çıkarıldı, ayrı kavram oldu (TCK 267); "haksız tahrik" kavramı eklendi; tehdit (`tehdit*`), şantaj (`yaymakla*`, `ifşa etmekle*`), hakaret (`küfret*`, `küfür*`, `sövdü*`) ifadeleri eklendi; `mesru_mudafaa` resmi terimi "meşru savunma" yapıldı | Sözlük "Fotoğraflarımı yaymakla tehdit ediyor" cümlesinden hiç kavram çıkaramıyordu; iftira ayrı bir suç |
| `eval/embedding_karsilastirma.py` | Kapsama artık gerekçe/doktrin kaydını da o maddeye sayıyor (`TCK_DOKTRIN 29` → TCK 29); yeni ölçü **"yanıtta atıf"** | Eski ölçü 12B'yi haksız yere düşük gösteriyordu |
| `baslat.bat` | Model adı `.env`'deki `LM_MODEL_NAME`'den okunuyor | Model değiştirmek için tek yer `.env` olsun |
| `backend/test_main.py` | 3 yeni test (Türkçe harf + resmi terim, şikâyet satırı önceliği, 131 eklenmesi); 26 test | |

**Ölçüm (Gemma 4 12B, 6 soru × 2):**

| | adim-0 | adim-1 |
|---|---|---|
| Kaynak kapsaması | 26/40 = %65 | 28/40 = **%70** |
| Yanıtta atıf | 28/40 = %70 | 27/40 = %68 |
| Arama, LLM'siz (`eval/arama_degerlendir.py`, 21 zorunlu madde) | 19/21 = %90 | 20/21 = **%95** |
| Ortalama süre | 56,7 sn | 58,5 sn |
| Kesilen / hatalı yanıt | 0 | 0 |

- Hakaretin şikâyete bağlılığı iki denemede de TCK 131/1'den doğru aktarıldı.
- Gece hırsızlığında 142/4 (konut ihlali ve mala zarar için şikâyet aranmaz) iki denemede de uygulandı.
- Arama ölçümünde "ofis saldırısı" vakası artık hakareti (TCK 125) buluyor.
- Yanıtta atıftaki 1 maddelik düşüş 12 denemede gürültü sınırında.
- **Hâlâ açık:** 12B bir denemede kavram olarak "irtikap" çıkardı, eksik suç adımı "müstehcenlik" ekledi (→ yanlış TCK 226). TCK 129, 143, 27, 51 hâlâ gelmiyor. Bunlar adım 2 ve 3'ün konusu.

**Geri alma:** `git revert -m 1 adim-1-hizli-duzeltmeler` veya tek dosya için `git checkout adim-0-baslangic -- <dosya>`. Yeniden indeksleme gerekmez.

---

## `adim-0-baslangic` — 4 Aralık 2026

Gemma 4 E2B / 12B karşılaştırması GitHub'a gönderildikten sonraki hal (`4100a61`). Varsayılan: E5 embedding + Gemma 4 E2B, mütalaa çıktı sınırı 4000, ceza tablosu 1800 karakter.
