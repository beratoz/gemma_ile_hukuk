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
