# Test sonucu: adim4-12b-t1

- Tarih: 2026-12-04T18:53:34
- Embedding modeli: `intfloat/multilingual-e5-base`
- Koleksiyon: `tck_koleksiyonu_e5` (1695 belge)
- LLM: `gemma-4-12b-it-qat`
- Düşünme: kavram çıkarma `none`, mütalaa `varsayılan` (sıcaklık 1.0, top_p 0.95, top_k 64)
- Tekrar: her soru 2 kez

**Kaynak kapsaması:** 40/40 = 100% · **Yanıtta atıf:** 39/40 = 98% · **Ortalama süre:** 69.8 sn · **Hatalı deneme:** 0 · **Otomatik kontrol uyarısı:** 1 · **Ek soru (kapsamaya katılmadı):** 0

Kaynak kapsaması: beklenen madde aramanın getirdiği kaynaklarda var mı (gerekçe ve doktrin kaydı da o maddeye sayılır). Yanıtta atıf: mütalaada o maddeye atıf yapılmış mı.

| Soru | Deneme | Kaynakta / beklenen | Yanıtta | Kaynakta eksik | Süre (sn) |
|---|---|---|---|---|---|
| kavga-kufur-tokat | 1 | 4/4 | 3/4 | - | 82.7 |
| kavga-kufur-tokat | 2 | 4/4 | 4/4 | - | 77.7 |
| gece-konut-hirsizlik | 1 | 5/5 | 5/5 | - | 90.3 |
| gece-konut-hirsizlik | 2 | 5/5 | 5/5 | - | 82.5 |
| fotograf-santaj | 1 | 3/3 | 3/3 | - | 74.7 |
| fotograf-santaj | 2 | 3/3 | 3/3 | - | 65.1 |
| internet-dolandiricilik | 1 | 2/2 | 2/2 | - | 56.1 |
| internet-dolandiricilik | 2 | 2/2 | 2/2 | - | 50.8 |
| mesru-savunma-baston | 1 | 4/4 | 4/4 | - | 61.5 |
| mesru-savunma-baston | 2 | 4/4 | 4/4 | - | 60.2 |
| hagb-ilk-suc | 1 | 2/2 | 2/2 | - | 77.9 |
| hagb-ilk-suc | 2 | 2/2 | 2/2 | - | 57.9 |

---

## Yanıtlar

### kavga-kufur-tokat — deneme 1

**Soru:** Tartışma sırasında karşımdaki bana küfretti, ben de ona tokat attım, burnu kanadı. Ne ceza alırım?

**Çıkarılan kavramlar:** hakaret, kasten yaralama, haksız tahrik

**Bulunan kaynaklar:** TCK 125, TCK 86, TCK 29, TCK 129, TCK 87, TCK_DOKTRIN 29, TCK_GEREKCE 125, TCK_GEREKCE 29

<details><summary>Mütalaa</summary>

### Olay Haritalama
**Fail 1:** Siz (Soru soran)  
**Fiil 1:** Karşı tarafa tokat atmak ve burnunun kanamasına neden olmak.

**Fail 2:** Karşı taraf  
**Fiil 2:** Tartışma sırasında size küfretmek (hakaret etmek).

---

### Suç 1: Kasten Yaralama (Sizin fiiliniz)
**1. Fiil:** Fail (siz), karşı tarafa tokat atmıştır ve bu eylem sonucunda mağdurun burnu kanamıştır.
**2. Hukuki Nitelendirme:** TCK Madde 86 — Kasten Yaralama.
**3. Maddi Unsur Kontrolü:** Vücut dokunulmazlığına karşı kasti bir saldırı (tokat) gerçekleşmiştir; netice olarak mağdurun vücudunda acı ve sağlık bozulması (burun kanaması) meydana gelmiştir. Fiil ile netice arasında nedensellik bağı vardır.
**4. Hukuka Aykırılık Kontrolü:** Olayda meşru müdafaa (saldırı anında savunma) veya rıza gibi bir hukuka uygunluk sebebi bulunmamaktadır; eylem hukuka aykırıdır, suç oluşmuştur.
**5. Kusurluluk ve Özel Haller:** Mağdurun burnunun kanaması, olay akışına göre "basit tıbbî müdahaleyle giderilebilecek ölçüde hafif" bir yaralama olarak değerlendirilmektedir (örneğin basit pansuman veya kısa süreli tıbbi bakım).
**6. Ceza ve Sonuç:** TCK Madde 86/2 uyarınca, mağdurun şikâyeti üzerine altı aydan bir yıl altı aya kadar hapis veya adlî para cezası ile cezalandırılma öngörülmektedir. Suç şikâyetine bağlıdır.

---

### Suç 2: Hakaret (Karşı tarafın fiili)
**1. Fiil:** Karşı taraf, tartışma sırasında size küfretmiştir.
**2. Hukuki Nitelendirme:** TCK Madde 125 — Hakaret.
**3. Maddi Unsur Kontrolü:** Kişinin onur, şeref ve saygınlığını rencide edebilecek nitelikte "sövmek" suretiyle saldırıda bulunulmuştur. TCK Madde 125 gerekçesinde belirtildiği üzere, kötü bir huyu ifade eden sözler veya soyut yakıştırmalar (küfür) hakaret suçunu oluşturur.
**4. Hukuka Aykırılık Kontrolü:** Kişinin onuruna yönelik saldırı hukuka aykırıdır; suç oluşmuştur.
**5. Kusurluluk ve Özel Haller:** Olayda kusurluluğu engelleyen bir durum bulunmamaktadır.
**6. Ceza ve Sonuç:** TCK Madde 125/1 uyarınca üç aydan iki yıla kadar hapis veya adlî para cezası ile cezalandırılır. TCK 131/1'e göre, kamu görevlisine karşı değilse soruşturma ve kovuşturma mağdurun şikâyetine bağlıdır.

---

### İçtima Değerlendirmesi
Olayda iki farklı failin gerçekleştirdiği ayrı fiiller mevcuttur (Hakaret ve Kasten Yaralama). Bu durum **gerçek içtima** kapsamındadır; yani her bir fiil için ayrı ayrı cezalandırma söz konusudur. Ancak sizin sorumluluğunuz açısından suçlar arasında bir etkileşim vardır:

*   **Haksız Tahrik Faktörü:** Karşı tarafın size yönelik hakareti (Suç 2), sizin tokat atma fiilinizi (Suç 1) tetikleyen bir "haksız fiil" niteliğindedir. TCK Madde 29/1 uyarınca, haksız bir fiilin meydana getirdiği hiddet veya şiddetli elemin etkisi altında suç işlenen kimsenin cezası indirilir (Diğer hallerde verilecek cezanın dörtte birinden dörtte üçüne kadarı indirim yapılır).

---

### Pratik Sonuç
*   **Hapis Cezası Alır mısınız?** Evet, TCK 86/2 kapsamında kasten yaralamadan dolayı altı aydan bir yıl altı aya kadar hapis veya adlî para cezası almanız muhtemeldir.
*   **İndirim İhtimali:** Karşı tarafın size küfretmesi "haksız tahrik" (TCK 29) olarak kabul edilecektir. Bu durum, mahkemece takdir edilmekle birlikte, alacağınız cezada **dörtte birinden dörtte üçüne kadar ciddi bir indirim** yapılmasını sağlar.
*   **HAGB ve Paraya Çevirme:** İlk suçunuz ise cezanın Hükmün Açıklanmasının Geri Bırakılması (HAGB) kararına çevrilmesi veya adlî para cezasına tahvil edilmesi ihtimali yüksektir.
*   **Şikâyet Durumu:** Her iki suç da şikâyete bağlıdır. Karşı tarafın küfürü için o size şikayette bulunabilir; sizin tokat atmanız için de mağdur size şikâyette bulunabilir. Şikâyet süresi, fiilin ve failin öğrenilmesinden itibaren 6 aydır.
*   **Atılacak Adımlar:** Mağdurenin darp raporu alıp almadığı kontrol edilmeli; karşı tarafın küfürleri ise delillendirilerek (tanık, kamera vb.) haksız tahrik indirimi için dosyaya sunulmalıdır.

*Not: Bu mütalaa genel bilgilendirme amaçlıdır; dosya özelindeki detaylar ve deliller sonucu değiştirebilir. Profesyonel bir ceza avukatından destek almanız önerilir.*

</details>

### kavga-kufur-tokat — deneme 2

**Soru:** Tartışma sırasında karşımdaki bana küfretti, ben de ona tokat attım, burnu kanadı. Ne ceza alırım?

**Çıkarılan kavramlar:** hakaret, kasten yaralama, haksız tahrik

**Bulunan kaynaklar:** TCK 125, TCK 86, TCK 29, TCK 129, TCK 87, TCK_DOKTRIN 29, TCK_GEREKCE 125, TCK_GEREKCE 29

<details><summary>Mütalaa</summary>

### Suç 1: Hakaret (Karşı Tarafın Fiili)
**1. Fiil:** Karşı tarafın kullanıcıya küfretmesi.
**2. Hukuki Nitelendirme:** TCK Madde 125 — Hakaret.
**3. Maddi Unsur Kontrolü:** Kişinin onur, şeref ve saygınlığını rencide edebilecek nitelikte sövmek suretiyle saldırı gerçekleştirilmiştir. Netice: Şerefe yönelik saldırı.
**4. Hukuka Aykırılık Kontrolü:** Fiil meşru müdafaa veya rıza gibi bir hukuka uygunluk sebebi içermemektedir. Suç oluşmuştur.
**5. Kusurluluk ve Özel Haller:** Olayın başlangıç noktasıdır.
**6. Ceza ve Sonuç:** TCK Madde 125/1'e göre üç aydan iki yıla kadar hapis veya adlî para cezası ile cezalandırılır. TCK Madde 131/1 uyarınca, kamu görevlisine karşı görevinden dolayı işlenmediği sürece bu suçun soruşturulması ve kovuşturulması mağdurun şikâyetine bağlıdır.

### Suç 2: Kasten Yaralama (Kullanıcının Fiili)
**1. Fiil:** Kullanıcının karşısındaki kişiye tokat atması ve burnunun kanamasına neden olması.
**2. Hukuki Nitelendirme:** TCK Madde 86 — Kasten Yaralama.
**3. Maddi Unsur Kontrolü:** Fail, mağdurun vücuduna acı vermiş ve sağlığına (burun kanaması ile fiziksel müdahale) zarar vermiştir. Fiil ile netice arasında nedensellik bağı mevcuttur.
**4. Hukuka Aykırılık Kontrolü:** Kullanıcı, eylemini karşı tarafın küfrüne karşılık olarak gerçekleştirmiştir. Bu durum "meşru müdafaa" sınırlarını aşan bir tepki niteliğindedir; dolayısıyla fiil hukuka aykırıdır ve suç oluşturur.
**5. Kusurluluk ve Özel Haller:** 
- **Haksız Tahrik (TCK Madde 29):** Karşı tarafın küfretmesi "haksız bir fiil" niteliğindedir. Bu fiilin meydana getirdiği hiddet etkisi altında suçun işlenmesi nedeniyle, TCK Madde 29 uyarınca verilecek cezada dörtte birinden dörtte üçüne kadar indirim yapılabilir.
**6. Ceza ve Sonuç:** Olayda burun kanaması gibi basit tıbbî müdahaleyle giderilebilecek ölçüde hafif bir yaralama söz konusu olduğu için TCK Madde 86/2 hükmü uygulanır. TCK Madde 86/2'ye göre, mağdurun şikâyeti üzerine altı aydan bir yıl altı aya kadar hapis veya adlî para cezasına hükmolunur.

### İçtima Değerlendirmesi
- **Haksız Tahrik:** Kullanıcının yaralama eylemi, karşı tarafın hakaretinden kaynaklanan "hiddet" altında işlendiği için TCK Madde 29 (Haksız Tahrik) indirimi uygulanacaktır.
- **Karşılıklı Hakaret:** Eğer tartışma sırasında taraflar karşılıklı olarak birbirlerine küfretmişse, TCK Madde 129/3 uyarınca hakaret suçundan dolayı her iki taraf hakkında da ceza vermekten vazgeçilebilir veya ceza üçte birine kadar indirilebilir.

### Pratik Sonuç (Sorularınızın Yanıtı)
- **Hapis cezası alır mıyım?** Evet, kasten yaralama suçundan ceza alma riskiniz vardır. Ancak, yaralamanın basit tıbbî müdahaleyle giderilebilecek düzeyde olması nedeniyle adli para cezasına çevrilme ihtimali oldukça yüksektir.
- **HAGB ve Sabıka:** Eğer daha önce bir sabıkanız yoksa, verilen cezanın miktarına göre Hükmün Açıklanmasının Geri Bırakılması (HAGB) kararı alınması veya cezanın adli para cezasına çevrilmesi kuvvetle muhtemeldir. Bu durumda suç sicilinize (adli sicil kaydına) işlenmez.
- **Şikayet Durumu:** Hem hakaret hem de basit tıbbî müdahaleyle giderilecek kasten yaralama suçu şikâyete bağlıdır. Karşı taraf şikâyetçi olmazsa hakkında kamu davası açılmaz. Şikâyet süresi, fiili ve faili öğrendiğiniz tarihten itibaren 6 aydır.
- **Tutuklanma İhtimali:** Olayın niteliği (basit yaralama) ve kaçma şüphenizin bulunmaması nedeniyle tutuklama ihtimali çok düşüktür; genellikle "adli kontrol" veya doğrudan "serbestlik" kararı verilir.

*Not: Bu mütalaa sunulan kaynaklar ışığında hazırlanmış bir hukuki değerlendirmedir. Kesin sonuç için dosyanın detaylı incelenmesi adına profesyonel bir avukattan savunma desteği almanız tavsiye edilir.*

</details>

### gece-konut-hirsizlik — deneme 1

**Soru:** Gece komşum kapımı kırıp evime girdi, televizyonumu alıp kaçtı. Ne suç işlemiş olur?

**Çıkarılan kavramlar:** konut dokunulmazlığının ihlali, mala zarar verme, hırsızlık

**Bulunan kaynaklar:** TCK 116, TCK 151, TCK 141, TCK 152, TCK 142, TCK 143, TCK_GEREKCE 116, TCK_GEREKCE 151

<details><summary>Mütalaa</summary>

### Hukuki Mütalaa

Olayda failin gerçekleştirdiği fiiller analiz edildiğinde, birden fazla suçun (konut dokunulmazlığının ihlali, mala zarar verme ve hırsızlık) aynı anda işlendiği tespit edilmiştir. Aşağıda bu suçların her biri ayrı ayrı hukuki nitelendirmesiyle ele alınmıştır:

### Suç 1: Mala Zarar Verme
**1. Fiil:** Failin, mağdurun kapısını kırması.
**2. Hukuki Nitelendirme:** TCK Madde 151 — Mala Zarar Verme.
**3. Maddi Unsur Kontrolü:** Başkasına ait taşınır malın (kapı) tahrip edilmesi ve kullanılamaz hale getirilmesi fiili gerçekleşmiştir. Fiil ile oluşan zarar arasında doğrudan nedensellik bağı vardır.
**4. Hukuka Aykırılık Kontrolü:** Failin kapıyı kırması için herhangi bir meşru müdafaa veya hakkın kullanılması durumu söz konusu değildir; hukuka aykırılık devam etmektedir, suç oluşmuştur.
**5. Ceza ve Sonuç:** TCK Madde 151/1’e göre fail hakkında **dört aydan üç yıla kadar hapis veya adlî para cezası** öngörülmüştür. Verilen kaynaklara (TCK Madde 151 Gerekçesi) göre bu suç şikâyete bağlıdır.

### Suç 2: Konut Dokunulmazlığının İhlali
**1. Fiil:** Failin, mağdurun kapısını kırarak gece vakti konuta girmesi.
**2. Hukuki Nitelendirme:** TCK Madde 116 — Konut Dokunulmazlığının İhlali.
**3. Maddi Unsur Kontrolü:** Mağdurun rızası dışında, zor kullanarak (kapıyı kırarak) konuta girilmesi fiili gerçekleşmiştir.
**4. Hukuka Aykırılık Kontrolü:** Konut dokunulmazlığını ihlal eden bir durum mevcuttur; hukuka uygunluk sebebi bulunmamaktadır, suç oluşmuştur.
**5. Ceza ve Sonuç:** Olayın gece vakti işlenmesi ve zor (cebir) kullanılması nedeniyle TCK Madde 116/4 hükümleri uygulanır. Bu durumda fail hakkında **bir yıldan üç yıla kadar hapis cezası** öngörülmüştür. Verilen kaynakta bu fıkra için şikâyet şartı belirtilmediğinden, suç resen soruşturulur.

### Suç 3: Hırsızlık ve Nitelikli Haller
**1. Fiil:** Failin, mağdurun televizyonunu alıp kaçması.
**2. Hukuki Nitelendirme:** TCK Madde 141 — Hırsızlık (Temel suç) + TCK Madde 143/1 (Gece vakti artırımı) + TCK Madde 142/4 (Konut dokunulmazlığını ihlal ederek işlenme).
**3. Maddi Unsur Kontrolü:** Başkasına ait taşınır bir malın, zilyedinin rızası dışında ve yarar sağlama maksadıyla bulunduğu yerden alınması fiili gerçekleşmiştir.
**4. Hukuka Aykırılık Kontrolü:** Failin televizyonu alma eylemi hukuka aykırı olup suç oluşturmaktadır.
**5. Ceza ve Sonuç:** 
- **Temel Ceza:** TCK Madde 141/1 uyarınca **bir yıldan üç yıla kadar hapis cezası.**
- **Artırım (Gece Vakti):** TCK Madde 143/1'e göre suçun gece vakti işlenmesi nedeniyle ceza yarı oranında artırılır.
- **Şikâyet Durumu:** TCK Madde 142/4 uyarınca, hırsızlık suçunun konut dokunulmazlığının ihlâli veya mala zarar verme suçunun işlenmesi amacıyla işlenmesi halinde **şikâyet aranmaz.**

---

### İçtima Değerlendirmesi
- **Mala Zarar Verme (TCK 151) ve Konut Dokunulmazlığının İhlali (TCK 116):** Failin kapıyı kırması (mala zarar verme) ile konuta girmesi (konut dokunulmazlığını ihlali) farklı hukuki değerleri koruyan ayrı fiillerdir. Bu nedenle bu iki suçtan dolayı cezalar **toplanır (Gerçek İçtima).**
- **Hırsızlık ve Diğer Fiiller:** Hırsızlık eylemi, konut dokunulmazlığını ihlal ederek ve mala zarar vererek gerçekleştirilmiştir. TCK Madde 142/4 uyarınca hırsızlık suçunun soruşturulması için şikâyet aranmaz; ancak kapı kırma fiili (Mala Zarar Verme) ve konuta giriş fiili (Konut Dokunulmazlığı İhlali) bağımsız suçlar olarak da yargıya taşınabilir.

### Pratik Sonuç
**Hapis cezası alır mı?**
Evet, failin eylemleri nedeniyle hapis cezası ile cezalandırılması yüksek ihtimaldir. Toplamda üç farklı suçtan dolayı (Mala Zarar Verme, Konut Dokunulmazlığının İhlali ve Nitelikli Hırsızlık) ayrı ceza alma riski vardır. Gece vakti artırımı ve konut dokunulmazlığı ihlali gibi nitelikli haller nedeniyle hapis cezası miktarı yukarı yönlü olacaktır. İlk suç olması durumunda, mahkeme takdirine göre HAGB (Hükmün Açıklanmasının Geri Bırakılması) veya adli para cezasına çevirme ihtimali değerlendirilebilir ancak suçun niteliği ve gece vakti/cebir unsurları bu olasılığı etkileyebilir.

**Şikâyetçi olursam ne olur?**
Hırsızlık eylemi, konut dokunulmazlığını ihlal ederek işlendiği için TCK 142/4 uyarınca **şikâyete bağlı değildir; savcılık resen (kendiliğinden) soruşturma başlatır.** Konut dokunulmazlığının ihlali suçu da zor kullanıldığı için (TCK 116/4) şikâyetten bağımsızdır. Sadece kapı kırma fiilinden kaynaklanan "Mala Zarar Verme" suçu şikâyete tabi olup, mağdurun bu konuda şikayetçi olmaması durumunda kovuşturma yapılmayabilir; ancak diğer suçların varlığı nedeniyle dosya ilerleyecektir.

**Atılacak Hukuki Adımlar:**
1. Olayın gece vakti gerçekleştiğini ve kapının kırıldığını (cebir) belgeleyen ifadeler alınmalıdır.
2. Televizyonun marka/model bilgisi ve mülkiyet durumu netleştirilmelidir.
3. Konut dokunulmazlığının ihlali nedeniyle suçun resen soruşturulduğu hatırlatılarak savcılığa başvurulmalıdır.

*Not: Bu bir hukuki mütalaadır; kesin sonuçlar için dosya özelinde profesyonel bir avukatla çalışılması tavsiye edilir.*

</details>

### gece-konut-hirsizlik — deneme 2

**Soru:** Gece komşum kapımı kırıp evime girdi, televizyonumu alıp kaçtı. Ne suç işlemiş olur?

**Çıkarılan kavramlar:** konut dokunulmazlığının ihlali, mala zarar verme, hırsızlık

**Bulunan kaynaklar:** TCK 116, TCK 151, TCK 141, TCK 152, TCK 142, TCK 143, TCK_GEREKCE 116, TCK_GEREKCE 151

<details><summary>Mütalaa</summary>

### Suç 1: Mala Zarar Verme
**1. Fiil:** Fail, mağdurun evinin kapısını kırmıştır.
**2. Hukuki Nitelendirme:** TCK Madde 151 — Mala Zarar Verme.
**3. Maddi Unsur Kontrolü:** Başkasının taşınır malı (kapı) tahrip edilmiş ve kullanılamaz/bozulmuş hale getirilmiştir. Fiil ile netice arasında nedensellik bağı mevcuttur.
**4. Hukuka Aykırılık Kontrolü:** Olayda kapıyı kırmak için kullanılan bir haklı neden veya meşru müdafaa durumu bulunmamaktadır. Hukuka aykırılık devam etmektedir, suç oluşmuştur.
**5. Kusurluluk ve Özel Haller:** Olayda bu aşamada kusurluluğu etkileyecek (yaş küçüklüğü, akıl hastalığı vb.) bir bilgi yoktur.
**6. Ceza ve Sonuç:** TCK Madde 151/1’e göre mağdurun şikâyeti üzerine dört aydan üç yıla kadar hapis veya adlî para cezası ile cezalandırılır. Verilen kaynaklarda (Kaynak 8) bu suç için şikâyet şartı yer almaktadır.

### Suç 2: Konut Dokunulmazlığının İhlali
**1. Fiil:** Fail, kapıyı kırarak rızası dışında mağdurun evine girmiştir.
**2. Hukuki Nitelendirme:** TCK Madde 116 — Konut Dokunulmazlığının İhlali.
**3. Maddi Unsur Kontrolü:** Mağdurun konutuna rızasına aykırı olarak girilmesi fiili gerçekleşmiştir.
**4. Hukuka Aykırılık Kontrolü:** Girişin hukuka uygun bir sebebi (meşru müdafaa, görev vb.) bulunmadığından suç oluşmuştur.
**5. Kusurluluk ve Özel Haller:** Olayın gece vakti işlenmesi ve cebir (kapı kırma) kullanılması nitelikli haller arasındadır.
**6. Ceza ve Sonuç:** TCK Madde 116/4’e göre fiilin cebir kullanılmak suretiyle ya da gece vakti işlenmesi halinde bir yıldan üç yıla kadar hapis cezasına hükmolunur. TCK 116/1'deki "şikâyet üzerine" ibaresi, nitelikli hal (gece/cebir) söz konusu olduğunda genel kurala göre değişebilse de; TCK 142/4 uyarınca hırsızlık amacıyla işlendiği için bu suçtan dolayı şikâyet aranmaz.

### Suç 3: Hırsızlık
**1. Fiil:** Fail, mağdurun evine girerek televizyonu alıp kaçmıştır.
**2. Hukuki Nitelendirme:** TCK Madde 141 — Hırsızlık ve TCK Madde 143 — Suçun Gece Vakti İşlenmesi.
**3. Maddi Unsur Kontrolü:** Başkasına ait taşınır bir malı (televizyon), zilyedinin rızası olmadan, kendisine/başkasına yarar sağlamak maksadıyla bulunduğu yerden almıştır. 
**4. Hukuka Aykırılık Kontrolü:** Alış sırasında mağdurun rızası bulunmadığı ve hukuka uygun bir sebep olmadığı için suç oluşmuştur.
**5. Kusurluluk ve Özel Haller:** Suç gece vakti işlenmiştir (TCK 143/1). Ayrıca hırsızlık amacıyla konut dokunulmazlığının ihlali söz konusu olduğundan TCK 142/4 hükmü uygulanır.
**6. Ceza ve Sonuç:** TCK Madde 141/1’e göre bir yıldan üç yıla kadar hapis cezası öngörülür. TCK Madde 143/1 uyarınca suçun gece vakti işlenmesi nedeniyle bu ceza yarı oranında artırılır (Bu durumda ceza aralığı 1,5 yıldan 4,5 yıla kadar değişmektedir). TCK 142/4’e göre hırsızlık suçunun konut dokunulmazlığının ihlali amacıyla işlenmesi halinde şikâyet aranmaz.

### İçtima Değerlendirmesi
- **Gerçek İçtima:** Olayda üç ayrı hukuki değer korunmaktadır: 1) Kapının tahribi (Mala Zarar Verme), 2) Konutun dokunulmazlığı (Konut Dokunulmazlığının İhlali) ve 3) Televizyonun zilyetliğinin gaspı (Hırsızlık). Bu üç fiil farklı suç kategorilerinde yer aldığı için cezalar **toplanır**.

### Pratik Sonuç
- **Hapis Cezası Alır mı?** Evet, failin toplamda hapis cezası alması muhtemeldir. Hırsızlık ve konut dokunulmazlığını ihlal suçlarının nitelikli halleri nedeniyle ceza miktarı yüksek olacaktır. İlk suç olması durumunda HAGB (Hükmün Açıklanmasının Geri Bırakılması) veya adli para cezasına çevirme ihtimali mevcuttur ancak gece vakti ve cebir kullanımı bu olasılığı etkileyebilir.
- **Şikayet Durumu:** TCK 142/4 hükmü uyarınca, hırsızlık suçunun konut dokunulmazlığının ihlali amacıyla işlenmesi sebebiyle **konut dokunulmazlığını ihlal ve hırsızlık suçları için şikâyet aranmaz; savcılık resen soruşturma açar.** Mala zarar verme suçu ise kural olarak şikâye tabi olup, mağdurun şikayeti ile takip edilir.
- **Atılacak Hukuki Adımlar:** Mağdurun ivedilikle darp raporu (varsa) ve kapıdaki hasarı gösterir fotoğraflarla birlikte savcılığa suç duyurusunda bulunması gerekir. Olayın gece vakti işlendiği ve zor kullanıldığı vurgulanmalıdır.

*Profesyonel bir hukuki mütalaa için dosya içeriği ile bir avukata danışılması önerilir.*

> ⚠️ Otomatik kontrol: Şu ceza aralıkları verilen kaynak metinlerde bulunamadı: “5 yıla kadar”. Bu aralıkları ilgili kanun maddesinin güncel metninden doğrulayın.

</details>

### fotograf-santaj — deneme 1

**Soru:** Eski sevgilim özel fotoğraflarımı yaymakla tehdit ediyor ve benden para istiyor. Ne yapabilirim?

**Çıkarılan kavramlar:** şantaj, tehdit, özel hayatın gizliliğini ihlal

**Bulunan kaynaklar:** TCK 107, TCK 106, TCK 134, TCK_GEREKCE 107, TCK_GEREKCE 106, TCK 37, TCK_DOKTRIN 37, TCK 132

<details><summary>Mütalaa</summary>

### Suç 1: Şantaj

**1. Fiil:** Failin, mağdurun özel fotoğraflarını yaymakla tehdit ederek kendisinden para talep etmesi.
**2. Hukuki Nitelendirme:** TCK Madde 107/2 — Şantaj.
**3. Maddi Unsur Kontrolü:** Fail, kendine yarar sağlamak (para istemek) maksadıyla, mağdurun şeref veya saygınlığına zarar verecek nitelikteki hususların (özel fotoğrafların) açıklanacağı tehdidinde bulunmuştur. Fiil, netice ve nedensellik bağı mevcuttur.
**4. Hukuka Aykırılık Kontrolü:** Olayda failin eylemini haklı kılacak bir meşru müdafaa veya kanun hükmünü yerine getirme gibi bir durum söz konusu değildir. Hukuka aykırılık devam etmektedir, suç oluşmuştur.
**5. Kusurluluk ve Özel Haller:** Olayda kusurluluğu etkileyecek (yaş küçüklüğü, akıl hastalığı vb.) bir durum belirtilmemiştir.
**6. Ceza ve Sonuç:** TCK Madde 107/2 uyarınca, şantaj suçu nedeniyle **bir yıldan üç yıla kadar hapis ve beşbin güne kadar adlî para cezası** öngörülmüştür. Verilen kaynaklarda bu suç için özel bir şikâyet şartı yer almadığından, kanunda şikâyet öngörülmeyen suçlar resen soruşturulur. İlk suç olması durumunda HAGB (Hükmün Açıklanmasının Geri Bırakılması) veya adli para cezasına çevirme ihtimali bulunmaktadır.

### Suç 2: Tehdit

**1. Fiil:** Failin mağdura "sair bir kötülük" (fotoğrafları yaymak/rezil etmek) edeceğinden bahisle baskı kurması.
**2. Hukuki Nitelendirme:** TCK Madde 106/1 — Tehdit.
**3. Maddi Unsur Kontrolü:** Fail, mağdurun huzur ve sükununu bozacak nitelikte bir kötülüğün gerçekleşeceğini bildirmiştir. Kişinin karar verme ve hareket etme hürriyetine yönelik saldırı mevcuttur.
**4. Hukuka Aykırılık Kontrolü:** Failin eylemi hukuka uygun bir sebebe dayanmamaktadır. Suç oluşmuştur.
**5. Kusurluluk ve Özel Haller:** Belirtilmemiştir.
**6. Ceza ve Sonuç:** TCK Madde 106/1'e göre, "sair bir kötülük edeceğinden bahisle" işlenen tehdit suçunda mağdurun şikâyeti üzerine **iki aydan altı aya kadar hapis veya adlî para cezası** öngörülmüştür. Bu suç, mağdurun şikâyetine bağlıdır.

### Suç 3: Özel Hayatın Gizliliğini İhlal

**1. Fiil:** Failin, mağdura ait özel fotoğrafları (rızası dışında) elde etmesi/bulundurması ve bunları paylaşmakla tehdit etmesi sürecindeki hukuka aykırı müdahale.
**2. Hukuki Nitelendirme:** TCK Madde 134/1 — Özel Hayatın Gizliliğini İhlal.
**3. Maddi Unsur Kontrolü:** Kişilerin özel hayatına ilişkin görüntülerin hukuka aykırı şekilde ele geçirilmesi veya bulundurulması gizliliğin ihlalidir. Failin bu fotoğraflara sahip olması suçun oluşumu için yeterlidir.
**4. Hukuka Aykırılık Kontrolü:** Mağdurun rızası dışında gerçekleşen bir eylem söz konusudur; meşru müdafaa veya benzeri bir hukuka uygunluk sebebi bulunmamaktadır. Suç oluşmuştur.
**5. Kusurluluk ve Özel Haller:** Belirtilmemiştir.
**6. Ceza ve Sonuç:** TCK Madde 134/1 uyarınca **bir yıldan üç yıla kadar hapis cezası** öngörülmüştür. TCK 139/1'e göre bu suçun soruşturulması ve kovuşturulması şikâyete bağlıdır.

---

### İçtima Değerlendirmesi
- **Şantaj (TCK 107/2)** ve **Tehdit (TCK 106/1)** fiilleri, "para karşılığı fotoğrafları yaymama" vaadiyle tek bir baskı süreci içinde gerçekleştiği için bu iki suç arasında fikri içtima veya şantajın genel kapsamı tartışılabilir; ancak doktrin ve uygulama genellikle para talebi (yarar sağlama) varsa **Şantaj** hükümlerinin uygulanmasını esas alır.
- **Özel Hayatın Gizliliğini İhlal (TCK 134)** ise fotoğrafların elden geçirilme aşamasını kapsayan ayrı bir fiil olduğundan, şantaj suçundan bağımsız olarak değerlendirilir ve cezalar **gerçek içtima** uyarınca toplanabilir.

### Pratik Sonuç
- **Hapis cezası alır mı?** Evet, failin eylemleri TCK kapsamında hapis cezası öngörülen ağır suçları (Şantaj ve Özel Hayatın Gizliliğini İhlal) oluşturmaktadır. Şantaj suçundan dolayı 1 yıldan 3 yıla kadar hapis cezasının yanı sıra adli para cezası riski vardır.
- **Şikayet ve Süreç:** Tehdit ve Özel Hayatın Gizliliğini İhlal suçları şikâyete tabi olup, fiilin ve failin öğrenilmesinden itibaren 6 aylık süre içinde Cumhuriyet Savcılığına suç duyurusunda bulunulmalıdır. Şantaj suçu ise şikâyet aranmaksızza resen soruşturulur.
- **Atılacak Adımlar:** 
    1. Failden gelen tehdit mesajlarını, arama kayıtlarını ve para taleplerini içeren her türlü dijital delili (ekran görüntüsü vb.) derhal muhafaza altına alın.
    2. En yakın Cumhuriyet Başsavcılığına veya Emniyet birimlerine giderek "Şantaj", "Tehdit" ve "Özel Hayatın Gizliliğini İhlal" suçlarından suç duyurusunda bulunun.
    3. Failin fotoğrafları yaymasını engellemek için ivedilikle "uzaklaştırma kararı" veya "delillerin tespiti/silinmesi" yönünde tedbir talebinde bulunulması hukuki yarar taşır.

*Not: Bu mütalaa bilgilendirme amaçlıdır; kesin sonuçlar için bir avukatın dosya özelinde profesyonel danışmanlığı alınmalıdır.*

</details>

### fotograf-santaj — deneme 2

**Soru:** Eski sevgilim özel fotoğraflarımı yaymakla tehdit ediyor ve benden para istiyor. Ne yapabilirim?

**Çıkarılan kavramlar:** şantaj, tehdit, özel hayatın gizliliğini ihlal

**Bulunan kaynaklar:** TCK 107, TCK 106, TCK 134, TCK_GEREKCE 107, TCK_GEREKCE 106, TCK 37, TCK_DOKTRIN 37, TCK 132

<details><summary>Mütalaa</summary>

### Suç 1: Şantaj
**1. Fiil:** Fail, mağdurun özel fotoğraflarını yaymakla tehdit ederek kendisinden para talep etmektedir.
**2. Hukuki Nitelendirme:** TCK Madde 107 — Şantaj.
**3. Maddi Unsur Kontrolü:**Fail, mağdurun şeref veya saygınlığına zarar verecek nitelikteki hususları açıklayacağını söyleyerek (tehdit), kendisi için haksız bir çıkar sağlamaya (para talebi) zorlama gerçekleştirmektedir. TCK Madde 107 gerekçesinde de belirtildiği üzere, kişinin suç işlemiş olması durumunda ihbarla menfaat temin etmeye çalışması veya benzeri durumlarda kişiyi hukuka aykırı bir davranışa/menfaate zorlamak şantaj suçunu oluşturur.
**4. Hukuka Aykırılık Kontrolü:** Mağdurun rızası bulunmadığı gibi, failin eylemi herhangi bir meşru müdafaa veya kanuni görev kapsamında değildir. Hukuka aykırılık devam etmektedir, suç oluşmuştur.
**5. Ceza ve Sonuç:** TCK Madde 107/2 gerekçesiyle TCK Madde 107/1'e göre; bir yıldan üç yıla kadar hapis ve beşbin güne kadar adlî para cezası ile cezalandırılır. Şikâyet şartı yer almamaktadır; kanunda şikâyet öngörülmeyen suçlar resen soruşturulur. İlk suç olması durumunda HAGB veya adli para cezasına çevirme ihtimali mevcuttur.

### Suç 2: Tehdit
**1. Fiil:** Fail, mağdurun özel hayatına yönelik saldırıda bulunacağını/kötülük edeceğini bildirmektedir.
**2. Hukuki Nitelendirme:** TCK Madde 106 — Tehdit.
**3. Maddi Unsur Kontrolü:** Fail, mağdurun "sair bir kötülük" (şeref ve saygınlığına saldırı/sosyal itibar kaybı) göreceğini bildirmektedir. TCK Madde 106 gerekçesinde belirtildiği üzere tehdit; kişinin karar verme ve hareket etme hürriyetine yönelik bir saldırıdır.
**4. Hukuka Aykırılık Kontrolü:** Failin bu eylemi herhangi bir hukuka uygunluk sebebi içermemektedir. Suç oluşmuştur.
**5. Ceza ve Sonuç:** TCK Madde 106/1'e göre; mağdurun şikâyeti üzerine, iki aydan altı aya kadar hapis veya adlî para cezasına hükmolur. Ancak suçun kadına karşı işlenmesi hâlinde cezanın alt sınırı dokuz aydan az olamaz. Şikâyet şartı mevcuttur.

### Suç 3: Özel Hayatın Gizliliğini İhlal
**1. Fiil:** Failin mağdurun özel fotoğraflarına sahip olması ve bunları yayma ihtimali/eylemi.
**2. Hukuki Nitelendirme:** TCK Madde 134 — Özel Hayatın Gizliliğini İhlal.
**3. Maddi Unsur Kontrolü:** Kişilerin özel hayatına ilişkin görüntülerin hukuka aykırı olarak ifşa edilmesi veya gizliliğinin ihlal edilmesi suçun maddi unsurudur. Eğer fotoğraflar yayılırsa TCK 134/2 kapsamında "ifşa" söz konusu olacaktır.
**4. Hukuka Aykırılık Kontrolü:** Fotoğrafların özel hayata ilişkin olması ve failin bunu rıza dışı kullanması hukuka aykırıdır. Suç oluşmuştur.
**5. Ceza ve Sonuç:** TCK Madde 134/2'ye göre; kişilerin özel hayatına ilişkin görüntü veya sesleri hukuka aykırı olarak ifşa eden kimse iki yıldan beş yıla kadar hapis cezası ile cezalandırılır. Şikâyet şartı mevcuttur (TCK 139/1 uyarınca TCK 132-138 arasındaki suçlar için).

### İçtima Değerlendirmesi
Olayda failin "para istemek" ve "fotoğrafları yaymakla tehdit etmek" fiilleri, şantaj suçunun bir parçası (aracı) olarak gerçekleştirilmektedir. Tehdit fiili, şantajın işleniş yöntemi niteliğindedir. Bu durumda eylemlerin birbirini tamamlaması nedeniyle **fikri içtima (TCK 44)** hükümleri çerçevesinde en ağır ceza öngörülen suçtan dolayı cezalandırma ihtimali yüksektir. Ancak fotoğrafların yayılması durumu gerçekleşirse, bu bağımsız bir fiil olarak "Özel Hayatın Gizliliğini İhlal" suçunun da oluşmasına ve cezaların **gerçek içtima** ile toplanmasına neden olabilir.

### Pratik Sonuç
*   **Hapis Cezası Alır mı?** Evet, özellikle şantaj (1-3 yıl) ve özel hayatın gizliliğini ihlal (2-5 yıl) suçlarından dolayı hapis cezası alma riski yüksektir. İlk suç olması durumunda HAGB (Hükmün Açıklanmasının Geri Bırakılması) veya adli para cezasına çevirme şansı değerlendirilebilir.
*   **Şikâyet Durumu:** Şantaj suçu resen soruşturulur (savcılık kendiliğinden harekete geçer); Özel Hayatın Gizliliğini İhlal suçu ise şikâyete bağlıdır. Her durumda Cumhuriyet Savcılığına suç duyurusunda bulunulmalıdır.
*   **Atılacak Adımlar:** 
    1. Tehdit mesajlarını ve para taleplerini içeren tüm ekran görüntülerini/kayıtları delil olarak saklayın.
    2. Vakit kaybetmeden en yakın Cumhuriyet Savcılığına giderek suç duyurusunda bulunun.
    3. Fotoğrafların yayılmasını önlemek adına bilişim suçları uzmanlarından destek alarak dijital izleri koruyun.

*Not: Bu mütalaa sunulan kaynaklar ışığında hazırlanmış bir hukuki değerlendirmedir; somut olayın detaylarına göre yargı kararları değişebilir. Kesin sonuç için bir avukattan profesyonel danışmanlık alın.*

</details>

### internet-dolandiricilik — deneme 1

**Soru:** İnternetten telefon aldım, parayı gönderdim ama ürün gelmedi, satıcıya ulaşamıyorum.

**Çıkarılan kavramlar:** dolandırıcılık

**Bulunan kaynaklar:** TCK 157, TCK 158, TCK_GEREKCE 158, TCK_GEREKCE 157, TCK 159, TCK_GEREKCE 159, TCK 197, CGTIK 90

<details><summary>Mütalaa</summary>

### Suç 1: Dolandırıcılık
**1. Fiil:** Fail, internet üzerinden telefon satışı yapacağını beyan ederek mağdurun bu vaade güvenmesini sağlamış ve parayı almıştır.
**2. Hukuki Nitelendirme:** TCK Madde 157 — Dolandırıcılık.
**3. Maddi Unsur Kontrolü:** Fail, "telefon satışı" vaadiyle hileli davranışta bulunmuştur (hileli fiil). Mağdurun parayı göndermesi bu hilenin sonucudur. Mağdurun malvarlığında azalma (para kaybı) meydana gelmiş, fail ise bu sayede bir yarar sağlamıştır. Fiil, netice ve nedensellik bağı mevcuttur.
**4. Hukuka Aykırılık Kontrolü:** Olayda mağdurun rızası veya meşru müdafaa gibi bir hukuka uygunluk sebebi bulunmamaktadır. Failin davranışı hukuk düzeni tarafından suç olarak nitelendirilmiştir; hukuka aykırılık devam etmektedir, suç oluşmuştur.
**5. Kusurluluk ve Özel Haller:** Olayda failin kastı (bilerek ve isteyerek yapma) neticesinden anlaşılmaktadır.
**6. Ceza ve Sonuç:** TCK Madde 157/1'e göre; bir yıldan beş yıla kadar hapis ve beşbin güne kadar adlî para cezası öngörülmektedir.

### Suç 2: Nitelikli Dolandırıcılık (Bilişim Sistemlerinin Araç Olarak Kullanılması)
**1. Fiil:** Fail, dolandırıcılık eylemini internet üzerinden (bilişim sistemlerini kullanarak) gerçekleştirmiştir.
**2. Hukuki Nitelendirme:** TCK Madde 158 — Nitelikli Dolandırıcılık (f bendi).
**3. Maddi Unsur Kontrolü:** Fail, dolandırıcılık suçunu bilişim sistemlerini araç olarak kullanarak işlemiştir. Bu durum, suçun nitelikli halini oluşturur.
**4. Hukuka Aykırılık Kontrolü:** Suçun işleniş biçimi nedeniyle hukuka uygunluk nedeni bulunmamaktadır; suç oluşmuştur.
**5. Kusurluluk ve Özel Haller:** Failin kasten hareket ettiği anlaşılmaktadır.
**6. Ceza ve Sonuç:** TCK Madde 158/1'e göre, bilişim sistemlerinin araç olarak kullanılması suretiyle işlenen dolandırıcılık suçunda üç yıldan on yıla kadar hapis ve beşbin güne kadar adlî para cezasına hükmolunur. Ancak, kaynaklarda belirtilen "f" bendi kapsamında olduğundan, hapis cezasının alt sınırı dört yıldan, adli para cezasının miktarı ise suçtan elde edilen menfaatin iki katından az olamaz.

### Suç 3: Daha Az Cezayı Gerektiren Hâl (Alternatif Değerlendirme)
**1. Fiil:** Failin mağdurla aralarında önceden var olan bir borç/alacak ilişkisi varsa ve fail bu alacağı tahsil etmek için hileye başvurmuşsa bu durum söz konusu olabilir.
**2. Hukuki Nitelendirme:** TCK Madde 159 — Daha Az Cezayı Gerektiren Hâl.
**3. Maddi Unsur Kontrolü:** Eğer mağdurun satıcıya borcu varsa ve satıcı sadece bu borcu tahsil etmek için hileli yöntemler kullanmışsa (örn: "borcunu ödersen şu ürünü vereceğim" diyerek aslında vermeyeceği bir ürünle alacak tahsili yapmak) bu madde gündeme gelir.
**4. Hukuka Aykırılık Kontrolü:** Suçun oluşumu söz konusudur ancak ceza indirimi uygulanır.
**5. Ceza ve Sonuç:** TCK Madde 159/1'e göre; şikayet üzerine altı aydan bir yıla kadar hapis veya adlî para cezasına hükmolunur.

---

### İçtima Değerlendirmesi
Olayda failin interneti kullanarak gerçekleştirdiği dolandırıcılık eylemi, tek bir hareketle hem "Dolandırıcılık" (TCK 157) hem de "Nitelikli Dolandırıcılık" (TCK 158/f) suçlarını oluşturmaktadır. Bu durum **fikri içtima** kapsamındadır. TCK Madde 44 uyarınca, tek fiille işlenen birden fazla suçtan en ağır ceza olan **TCK Madde 158/1-f (Bilişim sistemlerinin araç olarak kullanılması suretiyle nitelikli dolandırıcılık)** hükmü üzerinden değerlendirme yapılacaktır.

### Pratik Sonuç
*   **Hapis Cezası Alır mı?** Evet, failin internet üzerinden mağduru aldatarak para aldığı ve ürünü göndermediği tespit edilirse TCK 158/1-f kapsamında **dört yıldan on yıla kadar hapis** cezası ile cezalandırılması muhtemeldir. Suçtan elde edilen menfaat miktarına göre adli para cezası da uygulanacaktır.
*   **HAGB ve Diğerleri:** İlk suç olması durumunda mahkeme şartları uygun görmezse Hükmün Açıklanmasının Geri Bırakılması (HAGB) veya cezanın adli para cezasına çevrilmesi gibi seçenekler değerlendirilebilir; ancak nitelikli dolandırıcılık ve bilişim kullanımı ağırlaştırıcı unsurlar olduğu için bu ihtimaller failin sabıkası ve suçun ağırlığına göre değişecektir.
*   **Şikayet Durumu:** TCK 158 (Nitelikli Dolandırıcılık) kapsamında şikâyet şartı yer almamaktadır; kanunda şikâyet öngörülmeyen suçlar resen soruşturulur. Savcılığa suç duyurusunda bulunulması yeterlidir.
*   **Atılacak Hukuki Adımlar:** 
    1.  İnternet sitesi ekran görüntüleri, mesajlaşma kayıtları ve banka dekontu ile birlikte Cumhuriyet Başsavcılığına "Bilişim Sistemlerinin Araç Olarak Kullanılması Suretiyle Nitelikli Dolandırıcılık" suçlamasıyla suç duyurusunda bulunulmalıdır.
    2.  Paranın iadesi için aynı zamanda icra takibi başlatılabilir veya savcılık aşamasında suçun delilleri toplanırken maddi zararın giderilmesi talep edilebilir.

*Not: Bu bir hukuki mütalaadır ve kesin sonuç doğurmaz; dosyanın detaylarına göre durum değişebilir. Profesyonel bir avukattan destek almanız önerilir.*

</details>

### internet-dolandiricilik — deneme 2

**Soru:** İnternetten telefon aldım, parayı gönderdim ama ürün gelmedi, satıcıya ulaşamıyorum.

**Çıkarılan kavramlar:** dolandırıcılık

**Bulunan kaynaklar:** TCK 157, TCK 158, TCK_GEREKCE 158, TCK_GEREKCE 157, TCK 159, TCK_GEREKCE 159, TCK 197, CGTIK 90

<details><summary>Mütalaa</summary>

### Suç 1: Nitelikli Dolandırıcılık (Bilişim Sistemlerinin Araç Olarak Kullanılması Suretiyle)

**1. Fiil:** Fail, internet üzerinden telefon satışı yaptığına dair hileli bir ilan/vaatle mağduru aldatmış, parayı tahsil etmiş ancak ürünü göndermeyerek iletişimini kesmiştir.

**2. Hukuki Nitelendirme:** Bu olay **TCK Madde 158/1-f** kapsamında "Bilişim sistemlerinin araç olarak kullanılması suretiyle nitelikli dolandırıcılık" suçunu oluşturur.

**3. Maddi Unsur Kontrolü:**
*   **Hileli Davranış:** İnternet üzerinden ürün satışı vaadiyle güven telkin edilmesi ve paranın alınması bir hiledir (TCK Madde 157 gerekçesinde belirtildiği üzere irade serbestisini etkileyen aldatıcı nitelikte hareketler).
*   **Zarar/Menfaat:** Mağdurun maddi zararı (parayı ödemesi) ve failin haksız menfaati (parayı elinde tutması) somuttur.
*   **Nedensellik Bağı:** Failin internet üzerinden kurduğu sistemdeki aldatıcı beyanları ile mağdurun parayı göndermesi arasında doğrudan bir bağ vardır.

**4. Hukuka Aykırılık Kontrolü:** Olayda meşru müdafaa, rıza veya kanunun hükmünü yerine getirme gibi hukuka uygunluk sebebi bulunmamaktadır. Failin eylemi suç teşkil etmektedir; hukuka aykırılık devam etmektedir.

**5. Kusurluluk ve Özel Haller:** Kullanıcı tarafından olayda failin yaş küçüklüğü, akıl hastalığı veya haksız tahrik gibi bir durum belirtilmemiştir. Fiil kasten işlenmiş görünmektedir.

**6. Ceza ve Sonuç:**
*   **Ceza Aralığı:** TCK Madde 158/1-f uyarınca, bilişim sistemlerinin araç olarak kullanılması nedeniyle hapis cezasının alt sınırı **dört yıldan**, üst sınırı ise **on yıla kadar** hapis ve beşbin güne kadar adlî para cezasıdır.
*   **Şikâyet Durumu:** Verilen kaynaklarda bu suç (TCK 158/1-f) için özel bir şikâyet şartı yer almamaktadır; dolayısıyla kanunda şikâyet öngörülmeyen suçlar resen soruşturulur.
*   **HAGB/Paraya Çevirme:** Verilen ceza alt sınırı yüksek olduğundan (4 yıl), ilk suç olması durumunda dahi HAGB veya adli para cezasına çevirme ihtimali düşük olabilir; ancak mahkemenin takdiri saklıdır.

---

### İçtima Değerlendirmesi
Olayda "internet üzerinden satış" ve "parayı alıp ürünü göndermeme" fiilleri, bilişim sistemlerini kullanarak gerçekleştirilen tek bir dolandırıcılık kastı altında toplanmaktadır. Bu durumda suçlar **fikri içtima (TCK 44)** kapsamında değerlendirilir ve en ağır neticeyi öngören nitelikli hal (TCK 158/1-f) üzerinden cezalandırma yapılır.

---

### Pratik Sonuç
*   **Hapis Cezası Alır mı?** Evet, failin eylemi "Nitelikli Dolandırıcılık" kapsamına girdiği için **4 yıldan 10 yıla kadar hapis** ve adli para cezası riski bulunmaktadır. Bilişim sistemlerinin kullanılması nedeniyle suçun niteliği ağırdır.
*   **Şikâyet Süreci:** Bu suç resen soruşturulur (savcılık tarafından kendiliğinden takip edilir). Ancak mağdurun bir vakıa raporu, ödeme dekontları ve ilan ekran görüntüleri ile Cumhuriyet Savcılığına suç duyurusunda bulunması sürecin hızlı ilerlemesini sağlar.
*   **Atılacak Hukuki Adımlar:** 1) Ödeme dekontunu alın. 2) İnternet sitesi/ilan içeriğinin ekran görüntüsünü kaydedin. 3) Faille olan yazışmaları (ulaşılamadığını gösteren mesajları) dosyaya ekleyin. 4) En yakın Cumhuriyet Başsavcılığına giderek suç duyurusunda bulunun.

*Spesifik alt/üst sınır ve nitelikli haller için ilgili maddenin tam metnine başvurulmalıdır. Profesyonel bir hukuk danışmanından destek almanız tavsiye edilir.*

</details>

### mesru-savunma-baston — deneme 1

**Soru:** Gece evime giren hırsıza bastonla vurdum, kolu kırıldı. Ben de ceza alır mıyım?

**Çıkarılan kavramlar:** kasten yaralama, meşru savunma

**Bulunan kaynaklar:** TCK 86, TCK 25, TCK 87, TCK 27, TCK_DOKTRIN 25, TCK 143, TCK_GEREKCE 25, TCK_GEREKCE 86

<details><summary>Mütalaa</summary>

### Suç 1: Kasten Yaralama ve Neticesi Sebebiyle Ağırlaşmış Yaralama

**1. Fiil:** Mağdurun kolunu bastonla vurarak kırmıştır.
**2. Hukuki Nitelendirme:** TCK Madde 86 (Kasten Yaralama) ve neticesi itibarıyla TCK Madde 87/3 (Neticesi Sebebiyle Ağırlaşmış Yaralama).
**3. Maddi Unsur Kontrolü:** Failin mağduru bastonla vurma fiili mevcuttur, vücutta kemik kırılması neticesi oluşmuştur ve failin eylemi ile meydana gelen kırıık arasında nedensellik bağı bulunmaktadır.
**4. Hukuka Aykırılık Kontrolü (KRİTİK):** Olayda meşru savunma durumu söz konusudur. Mağdur, gece vakti konuta hırsızlık amacıyla girerek "haksız bir saldırı" gerçekleştirmiştir. Failin bu saldırıyı o anda hal ve koşullara göre defetmek zorunluluğu ile (mülkiyetini ve can güvenliğini korumak için) gerçekleştirdiği müdahale, TCK Madde 25/1 kapsamında **meşru savunma** hükümlerine girmektedir. Eğer fail, saldırıyı etkisiz kılacak ölçüde davranmışsa ve saldırı ile müdahalesi arasında orantılılık bulunuyorsa fiil hukuka uygunluk nedeni taşır ve suç oluşmaz.
**5. Kusurluluk ve Özel Haller:** Olayda failin (mağdurun) kastının mülkiyetini korumak olduğu görülmektedir. Savunmanın sınırlarının aşılıp aşılmadığı olaydaki detaylara göre değişebilir.
**6. Ceza ve Sonuç:** TCK Madde 25/1'e göre, meşru savunma kapsamında kalan fiillerden dolayı faile **ceza verilmez.**

### Hukuka Uygunluk Nedeni Analizi: Meşru Savunma (TCK 25)

**Haksız Saldırı:** TCK Madde 25 gerekçesinde belirtildiği üzere; her türlü hakka yönelik haksız bir saldırı meşru savunma kapsamında kabul edilir. Konuta gece vakti girilmesi mülkiyet hakkına ve konut dokunulmazlığına karşı "haksız bir saldırı"dır.
**Orantılılık:** Savunmanın "saldırı ile orantılı biçimde" olması gereklidir (TCK 25/1). Hırsıza karşı bastonla müdahale etme, genellikle savunma araçları arasında orantılı kabul edilen yöntemler arasındadır.
**Sınırın Aşılması:** Eğer fail, hırsızı etkisiz hale getirdikten sonra "cezalandırma" amacıyla vurmaya devam etmişse TCK Madde 27/1 kapsamında "sınırın aşılması" söz konusu olabilir. Ancak TCK Madde 27/2 uyarınca; sınırın aşılmasının mazur görülebilecek bir heyecan, korku veya telaştan ileri gelmiş olması durumunda faile **ceza verilmez.**

### İçtima Değerlendirmesi
Olayda hırsızlık girişimi (haksız saldırı) üzerine yapılan müdahale tek bir fiil bütünlüğü arz etmektedir. Meşru savunma hükümleri öncelikle değerlendirilir; hukuka uygunluk nedeni varsa diğer suç boyutları (yaralama vb.) ceza sorumluluğu doğurmaz.

### Pratik Sonuç
**Hapis cezası alır mısın?** 
Muhtemelen **hayır.** Gece vakti evine giren bir hırsıza karşı kendini ve malını korumak amacıyla bastonla müdahale etmen "meşru savunma" (TCK 25/1) kapsamına girer. Savunman, saldırıyı durduracak ölçüde ve orantılı olduğu sürece ceza almazsın.

**Olası Risk:** Eğer hırsız etkisiz hale geldikten sonra (örneğin yere kapaklanıp kaçmaya çalışırken veya tamamen teslim olmuşken) vurmaya devam ettiysen "sınırın aşılması" tartışılabilir. Ancak bu durumda bile TCK 27/2 uyarınca, olayın yarattığı korku ve heyecan nedeniyle ceza almayacağın güçlü bir ihtimaldir.

**Atılacak Hukuki Adımlar:**
1. Olayı derhal polise bildirin (varsa kamera kayıtlarını koruyun).
2. Savunmanızda "konut dokunulmazlığının ihlal edildiğini", "gece vakti gerçekleşen haksız saldırıyı defetmek için müdahale ettiğinizi" ve "müdahalenin saldırı ile orantılı olduğunu" vurgulayın.

*Not: Bu mütalaa sunulan kaynaklar ışığında hazırlanmış olup, olayın detaylarına göre hukuki süreç değişebilir; bir ceza avukatından profesyonel danışmanlık almanız tavsiye edilir.*

</details>

### mesru-savunma-baston — deneme 2

**Soru:** Gece evime giren hırsıza bastonla vurdum, kolu kırıldı. Ben de ceza alır mıyım?

**Çıkarılan kavramlar:** kasten yaralama, meşru savunma

**Bulunan kaynaklar:** TCK 86, TCK 25, TCK 87, TCK 27, TCK_DOKTRIN 25, TCK 143, TCK_GEREKCE 25, TCK_GEREKCE 86

<details><summary>Mütalaa</summary>

### Olay Haritalama
Olayda tek bir fail (siz) ve hırsıza yönelik gerçekleştirilen tek bir eylem grubu (bastonla vurma ve kolunun kırılmasına neden olma) bulunmaktadır.

---

### Suç 1: Kasten Yaralama
**1. Fiil:** Failin, evine giren hırsıza baston kullanarak vurması.
**2. Hukuki Nitelendirme:** TCK Madde 86 — Kasten Yaralama.
**3. Maddi Unsur Kontrolü:** Failin vücuda acı veren bir davranışında bulunmuş olması (vurma), mağdurun sağlığının bozulmasına neden olması (kolun kırılması) ve bu iki fiil arasında doğrudan nedensellik bağı bulunmaktadır.
**4. Hukuka Aykırılık Kontrolü:** Olayda, failin kendi konutuna yönelik gerçekleşen haksız bir saldırıyı (hırsızlık girişimi) defetmek amacıyla hareket ettiği görülmektedir. TCK Madde 25/1 gerekçesinde belirtildiği üzere meşru savunma; "kendisine ve başkasına ait bir hakka yönelmiş, gerçekleşen haksız saldırıyı o anda hal ve koşullara göre saldırı ile orantılı biçimde defetmek zorunluluğu"dur. Failin gece vakti konutuna giren bir kişiye karşı kendini koruma amacıyla baston kullanması, "saldırı ile orantılı" olma şartını (TCK 25/1 ve TCK Madde 25 Gerekçesi) büyük ölçüde karşılamaktadır. Dolayısıyla fiil meşru savunma kapsamında değerlendirilebilir.
**5. Kusurluluk ve Özel Haller:** Olayda failin yaş küçüklüğü veya akıl hastalığı gibi bir engeli bulunmamaktadır; ancak haksız tahrik (TCK 29) hükümleri de olayın gelişimi ve mağdurun suç işleme kastı nedeniyle dikkate alınabilir.
**6. Ceza ve Sonuç:** TCK Madde 25/1 uyarınca, meşru savunma şartları tam olarak gerçekleştiği takdirde faile ceza verilmez.

### Suç 2: Neticesi Sebebiyle Ağırlaşmış Yaralama
**1. Fiil:** Vurma eylemi sonucunda mağdurun kolunun kırılması.
**2. Hukuki Nitelendirme:** TCK Madde 87/3 — Neticesi Sebebiyle Ağırlaşmış Yaralama (Kırık veya çıkık).
**3. Maddi Unsur Kontrolü:** Kasten yaralama fiili sonucunda mağdurun vücudunda kemik kırılması meydana gelmiştir.
**4. Hukuka Aykırılık Kontrolü:** Eğer mahkeme, failin savunma sınırını aştığına karar verirse (örneğin hırsız etkisiz hale geldikten sonra vurmaya devam edilmesi), fiil meşru savunma kapsamından çıkar ve TCK 87/3 kapsamında değerlendirilir.
**5. Kusurluluk ve Özel Haller:** Savunma sınırının aşılması durumunda TCK Madde 27 (Sınırın Aşılması) devreye girer.
**6. Ceza ve Sonuç:** TCK 87/3'e göre, kırık veya çıkığın hayat fonksiyonlarındaki etkisine göre kasten yaralama cezası yarı oranına kadar artırılır. Ancak meşru savunma sınırları içinde kaldığı sürece bu cezanın uygulanması mümkün değildir.

---

### İçtima Değerlendirmesi
Olayda failin davranışı, haksız bir saldırıyı durdurmaya yönelik tek bir savunma refleksi niteliğindedir. Bu nedenle fiiller arasında gerçek içtima değil, eylemin hukuka uygunluk nedeni (meşru savunma) olup olmadığı üzerinden bir değerlendirme yapılacaktır. Eğer meşru savunma hükümleri uygulanmazsa, kasten yaralama fiili neticesi sebebiyle ağırlaşmış halini (TCK 87/3) oluşturur.

---

### Pratik Sonuç
**Hapis cezası alır mıyım?**
Büyük olasılıkla **hayır**, ceza almayacağınız öngörülmektedir. Bunun hukuki nedenleri şunlardır:

1.  **Meşru Savunma (TCK 25/1):** Evinize gece vakti giren bir hırsızın saldırısı "haksız ve muhakkak" bir saldırıdır. Sizin bu kişiyi durdurmak amacıyla baston kullanmanız, "saldırı ile orantılılık" ilkesine uygundur (TCK Madde 25 Gerekçesi). Meşru savunma şartları oluştuğu takdirde faile ceza verilmez.
2.  **Sınırın Aşılması (TCK 27/2):** Mahkeme, savunmanızda sınırın aşılmış olduğuna karar verse bile (örneğin darbenin şiddeti nedeniyle), bu aşmanın "mazur görülebilecek bir heyecan, korku veya telaştan" ileri geldiği tespit edilirse yine ceza verilmez.
3.  **Netice:** Olayın oluş şekli (gece vakti konut dokunulmazlığının ihlali ve hırsızlık girişimi), yargı pratiğinde failin lehine olan "konut dokunulmazlığını koruma" ve "meşru savunma" haklarını güçlendiren unsurlardır.

**Atılacak Hukuki Adımlar:**
*   Olayın gece vakti gerçekleştiği, hırsızlık kastı olduğu ve saldırının ani geliştiği (savunmanın anlık olması) vurgulanmalıdır.
*   Vurma eyleminin sadece savunma amaçlı olduğu, hırsızı etkisiz hale getirmekten başka bir amacı olmadığı belirtilmelidir.

*Not: Bu mütalaa sunulan kaynaklar ışığında hazırlanmış olup kesin yargı sonucunu garanti etmez; olayın somut detayları (hırsızın silahı olup olmadığı vb.) sonucu değiştirebilir. Profesyonel hukuki destek almanız önerilir.*

</details>

### hagb-ilk-suc — deneme 1

**Soru:** İlk kez suç işledim, 1 yıl hapis cezası aldım. HAGB alabilir miyim?

**Çıkarılan kavramlar:** hükmün açıklanmasının geri bırakılması, hürriyeti bağlayıcı ceza

**Bulunan kaynaklar:** CMK 231, TCK 14, TCK 51, TCK 50, TCK_DOKTRIN 14, TCK_GEREKCE 14, CMK 286, TCK 21

<details><summary>Mütalaa</summary>

### Mevcut Durum Analizi
Failin ilk kez suç işlemiş olduğu ve hakkında bir yıl hapis cezası verildiği belirtilmiştir. Bu durumda temel hukuki değerlendirme "Hükmün Açıklanmasının Geri Bırakılması" (HAGB) ve "Hapis Cezasının Ertelenmesi" mekanizmaları üzerinden yapılmalıdır.

### Hükmün Açıklanmasının Geri Bırakılması (HAGB) Değerlendirmesi
**1. Dayanak:** CMK Madde 231'e göre, mahkemece "hükmün açıklanmasının geri bırakılması" kararı verilebilmektedir.
**2. Mevcut Kaynaklar Işığında Durum:** Verilen kaynaklarda HAGB kararının uygulanabilmesi için gerekli olan genel şartlar (suçun niteliği, ceza miktarı sınırı vb.) açıkça yazılmamışsa da, kararın bir sisteme kaydedildiği ve belirli amaçlarla kullanılabileceği belirtilmiştir. 
**3. Pratik Değerlendirme:** İlk kez suç işlemiş olmanız ve verilen 1 yıllık hapis cezası, HAGB kararının verilmesi için uygun hukuki zemin oluşturur. Ancak bu kararın verilebilmesi mahkemenin takdirine ve yargılama sürecindeki tutumunuza bağlıdır.

### Hapis Cezasının Ertelenmesi Değerlendirmesi
**1. Dayanak:** TCK Madde 51/1'e göre, işlediği suçtan dolayı iki yıl veya daha az süreyle hapis cezasına mahkûm edilen kişinin cezası ertelenebilir.
**2. Uygulanabilirlik:** Failin aldığı 1 yıllık hapis cezası "iki yıl veya daha az" sınırının altında kaldığı için bu ceza erteleme kapsamına girmektedir.
**3. Şartlar (TCK Madde 51/1):** Erteleme kararının verilebilmesi için aşağıdaki iki şartın sağlanması gerekir:
   - Kişinin daha önce kasıtlı bir suçtan dolayı üç aydan fazla hapis cezasına mahkûm edilmemiş olması (Fail "ilk kez" suç işlediğini belirttiği için bu şart karşılanmaktadır).
   - Suçu işledikten sonra yargılama sürecinde gösterdiği pişmanlık dolayısıyla tekrar suç işlemeyeceği konusunda mahkemede bir kanaatin oluşması.

### Seçenek Yaptırımlar Değerlendirmesi
**1. Dayanak:** TCK Madde 50 kapsamında kısa süreli hapis cezalarına seçenek yaptırımlar (adli para cezasına çevirme, eğitim vb.) öngörülmüştür.
**2. Durum Analizi:** TCK Madde 50/3 uyarınca; daha önce hapis cezası almamış olmak şartıyla 30 gün ve azı süreli hapis cezaları bir yıl veya daha az süreli hapis cezasını doğrudan seçenek yaptırıma çevirebilir. Failin aldığı 1 yıllık ceza bu kapsamda değerlendirilebilir ancak HAGB veya Erteleme öncelikli sonuçlardır.

### İçtima Değerlendirmesi
Olayda birden fazla fiil veya suç belirtilmediği için içtima (suçların birleşmesi) analizi yapılamamıştır. Tek bir hüküm üzerinden değerlendirme yapılmıştır.

### Pratik Sonuç
- **HAGB Alabilir miyim?** Evet, CMK 231 kapsamında HAGB almanız mümkündür ve ilk kez suç işlemiş olmanız ile verilen 1 yıllık ceza bu kararın verilmesini destekleyen temel unsurlardır.
- **Erteleme Şansı:** TCK 51/1 uyarınca, aldığınız ceza 2 yılın altında olduğu için hapis cezasının ertelenmesi de güçlü bir hukuki seçenektir.
- **Atılacak Adımlar:** Mahkeme aşamasında yargılama sürecinde pişmanlık gösterilmesi ve (varsa) mağdurun uğradığı zararın aynen iadesi veya tazmin suretiyle giderilmesi, hem HAGB hem de erteleme kararı alınması için kritik öneme sahiptir.

*Profesyonel hukuki danışmanlık alınması tavsiye edilir.*

</details>

### hagb-ilk-suc — deneme 2

**Soru:** İlk kez suç işledim, 1 yıl hapis cezası aldım. HAGB alabilir miyim?

**Çıkarılan kavramlar:** hükmün açıklanmasının geri bırakılması, hürriyeti bağlayıcı ceza

**Bulunan kaynaklar:** CMK 231, TCK 14, TCK 51, TCK 50, TCK_DOKTRIN 14, TCK_GEREKCE 14, CMK 286, TCK 21

<details><summary>Mütalaa</summary>

### Suç/Durum Analizi: 1 Yıl Hapis Cezası ve Hükmün Açıklanmasının Geri Bırakılması (HAGB) Değerlendirmesi

**1. Fiil:** Kullanıcının ilk kez suç işlediğini beyan ederek, mahkemece verilen 1 yıl hapis cezasına ilişkin hükmün açıklanmasının geri bırakılması (HAGB) mümkün olup olmadığına dair sorusu.

**2. Hukuki Nitelendirme:** CMK Madde 231 kapsamında "Hükmün Açıklanmasının Geri Bırakılması" ve TCK Madde 51 kapsamında "Hapis Cezasının Ertelenmesi".

**3. Maddi Unsur Kontrolü:** Kullanıcı suçun niteliğini belirtmemiş ancak ceza miktarını (1 yıl) ve sabıka durumunu ("ilk kez") net olarak beyan etmiştir. HAGB için gerekli olan "suçun mahiyeti" ve "sabıka durumu" unsurları kullanıcı beyanıyla kısmen karşılanmıştır.

**4. Hukuka Aykırılık Kontrolü:** Kullanıcı zaten bir yargılama sonucunda cezalandırılmış (mahkumiyet almış) durumdadır; dolayısıyla eylem hukuka aykırı kabul edilmiştir. Şu aşamada "hukuka uygunluk sebebi" tartışması değil, hükmün infazı veya ertelenmesiin usulü tartışılmaktadır.

**5. Kusurluluk ve Özel Haller:** Kullanıcı suçun ilk kez işlendiğini belirttiği için TCK 51/1'deki "daha önce kasıtlı bir suçtan dolayı üç aydan fazla hapis cezasına mahkûm edilmemiş olma" şartını karşılamaktadır.

**6. Ceza ve Sonuç:**
- **HAGB Durumu (CMK Madde 231):** Verilen kaynakta yer alan CMK Madde 231'e göre, hükmün açıklanmasının geri bırakılması kararı verilebilir. Ancak bu kararın uygulanmayacağı bir istisna vardır: Suçun Anayasanın 174 üncü maddesinde koruma altına alınan **inkilâp kanunlarında yer alan suçlar** olması durumunda HAGB hükümleri uygulanamaz.
- **Cezanın Ertelenmesi (TCK Madde 51):** Kullanıcının aldığı 1 yıl hapis cezası, TCK Madde 51/1'deki "iki yıl veya daha az süreyle hapis cezasına mahkûm edilen" sınırının altındadır. Bu durumda cezanın ertelenmesi de hukuken mümkündür.

---

### İçtima Değerlendirmesi
Olayda tek bir yargılama sonucu ve karşılığında verilen tek bir temel ceza (1 yıl hapis) söz konusudur; dolayısıyla içtima analizi gerektirmemektedir.

---

### Pratik Sonuç (Kullanıcının Sorusuna Net Cevap)

**HAGB alabilir miyim?**
**Evet, genel olarak alabilirsiniz.** İlk kez suç işlemiş olmanız ve aldığınız cezanın 1 yıl olması HAGB için uygun bir durumdur.

**Analiz:**
*   **HAGB Şartı:** CMK Madde 231'e göre hükmünüzün açıklanmasının geri bırakılması istenebilir; ancak suçun "inkilâp kanunlarında yer alan suçlar" kapsamında olmaması gerekir (Örneğin terör suçları gibi). Eğer suçunuz bu kapsamda değilse, mahkemenin HAGB kararı verme ihtimali yüksektir.
*   **Cezanın Ertelenmesi Alternatifi:** TCK Madde 51/1'e göre aldığınız ceza 2 yılın altında olduğu için, mahkeme HAGB yerine "cezanın ertelenmesine" de karar verebilir. Her iki durumda da (HAGB veya Erteleme) fiilen hapis yatmazsınız; ancak şartlara uyulması gerekir.
*   **Sicile Etkisi:** HAGB kararı verildiği takdirde, belirli bir denetim süresi boyunca suç işlemediğiniz takdirde hüküm düşer ve sabıka kaydında görünmez (CMK 231).

**Atılacak Hukuki Adımlar:**
*   Hükmün açıklanması aşamasında mahkemeye pişmanlık içeren savunma yapılması.
*   Suçun niteliğinin "inkilâp kanunları" kapsamı dışında olduğunun teyit edilmesi.
*   Gerekli görülüyorsa zararın giderildiğine dair belgelerin (varsa) dosyaya sunulması.

*Not: Bu bir hukuki mütalaa örneğidir; kesin sonuç için dosyanızın detaylarıyla birlikte profesyonel bir avukattan danışmanlık almanız tavsiye edilir.*

</details>

