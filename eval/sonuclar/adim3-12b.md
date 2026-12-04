# Test sonucu: adim3-12b

- Tarih: 2026-12-04T18:17:39
- Embedding modeli: `intfloat/multilingual-e5-base`
- Koleksiyon: `tck_koleksiyonu_e5` (1695 belge)
- LLM: `gemma-4-12b-it-qat`
- Düşünme: kavram çıkarma `none`, mütalaa `varsayılan` (sıcaklık 0.1)
- Tekrar: her soru 2 kez

**Kaynak kapsaması:** 40/40 = 100% · **Yanıtta atıf:** 37/40 = 92% · **Ortalama süre:** 63.4 sn · **Hatalı deneme:** 0 · **Otomatik kontrol uyarısı:** 2 · **Ek soru (kapsamaya katılmadı):** 0

Kaynak kapsaması: beklenen madde aramanın getirdiği kaynaklarda var mı (gerekçe ve doktrin kaydı da o maddeye sayılır). Yanıtta atıf: mütalaada o maddeye atıf yapılmış mı.

| Soru | Deneme | Kaynakta / beklenen | Yanıtta | Kaynakta eksik | Süre (sn) |
|---|---|---|---|---|---|
| kavga-kufur-tokat | 1 | 4/4 | 3/4 | - | 61.1 |
| kavga-kufur-tokat | 2 | 4/4 | 3/4 | - | 60.0 |
| gece-konut-hirsizlik | 1 | 5/5 | 4/5 | - | 77.6 |
| gece-konut-hirsizlik | 2 | 5/5 | 5/5 | - | 65.1 |
| fotograf-santaj | 1 | 3/3 | 3/3 | - | 69.9 |
| fotograf-santaj | 2 | 3/3 | 3/3 | - | 65.5 |
| internet-dolandiricilik | 1 | 2/2 | 2/2 | - | 55.2 |
| internet-dolandiricilik | 2 | 2/2 | 2/2 | - | 51.4 |
| mesru-savunma-baston | 1 | 4/4 | 4/4 | - | 78.1 |
| mesru-savunma-baston | 2 | 4/4 | 4/4 | - | 55.7 |
| hagb-ilk-suc | 1 | 2/2 | 2/2 | - | 62.3 |
| hagb-ilk-suc | 2 | 2/2 | 2/2 | - | 58.5 |

---

## Yanıtlar

### kavga-kufur-tokat — deneme 1

**Soru:** Tartışma sırasında karşımdaki bana küfretti, ben de ona tokat attım, burnu kanadı. Ne ceza alırım?

**Çıkarılan kavramlar:** hakaret, kasten yaralama, haksız tahrik

**Bulunan kaynaklar:** TCK 125, TCK 86, TCK 29, TCK 129, TCK 87, TCK_DOKTRIN 29, TCK_GEREKCE 125, TCK_GEREKCE 29

<details><summary>Mütalaa</summary>

### Olay Haritalama
Olayda iki ayrı fail ve iki ayrı fiil bulunmaktadır:
1. **Karşı Tarafın Faili:** Kullanıcıya yönelik küfür/sövme eylemi.
2. **Kullanıcının Faili:** Karşı tarafa yönelik tokat atma ve burnunun kanamasına neden olma eylemi.

---

### Suç 1: Hakaret (Karşı Tarafın İşlediği Suç)
**1. Fiil:** Karşı taraf, tartışma sırasında kullanıcıya küfretmiştir.
**2. Hukuki Nitelendirme:** TCK Madde 125 — Hakaret.
**3. Maddi Unsur Kontrolü:** Küfür ve sövme yoluyla kişinin onur, şeref ve saygınlığına saldırı söz konusudur. Fiil somut bir nitelik taşımaktadır.
**4. Hukuka Aykırılık Kontrolü:** Olayda karşı tarafın küfretmesini meşru müdafaa veya başka bir hukuka uygunluk sebebi olarak gösteren bir durum bulunmamaktadır. Hukuka aykırılık devam etmektedir, suç oluşmuştur.
**5. Ceza ve Sonuç:** TCK Madde 125/1'e göre; üç aydan iki yıla kadar hapis veya adlî para cezası ile cezalandırılır. TCK Madde 131/1'e göre bu suç şikayete tabidir.

---

### Suç 2: Kasten Yaralama (Kullanıcının İşlediği Suç)
**1. Fiil:** Kullanıcı, karşı tarafa tokat atmış ve burnunun kanamasına neden olmuştur.
**2. Hukuki Nitelendirme:** TCK Madde 86 — Kasten Yaralama.
**3. Maddi Unsur Kontrolü:** Tokat atma fiili vücuda acı verme ve sağlığın bozulmasına neden olma niteliğindedir. Burnun kanaması netice olarak gerçekleşmiştir.
**4. Hukuka Aykırılık Kontrolü:** Kullanıcı, karşı tarafın küfürlerine tepki olarak tokat atmıştır. Küfür bir "haksız fiil" olsa da, fiziksel saldırı içermediği için bu durum kullanıcı için "meşru müdafaa" (TCK 27) teşkil etmez. Fiil hukuka aykırıdır, suç oluşmuştur.
**5. Ceza ve Sonuç:** Olayın basit bir tıbbî müdahaleyle giderilebilecek ölçüde hafif yaralama olduğu varsayımıyla TCK Madde 86/2 uyarınca; mağdurun şikâyeti üzerine altı aydan bir yıl altı aya kadar hapis veya adlî para cezasına hükmolunur. Suç şikayete tabidir (TCK 131/1).
*Not: Eğer burnun kanaması kemik kırığına yol açmışsa TCK Madde 87/3 uyarınca ceza yarı oranında artırılabilir.*

---

### İçtima Değerlendirmesi
- **Gerçek İçtima:** Hakaret ve kasten yaralama fiilleri farklı failer tarafından, farklı zamanlarda ve farklı eylemlerle işlenmiştir. Bu nedenle her iki suçtan ayrı ayrı ceza verilir (Cezalar toplanır).

**Haksız Tahrik İndirimi (TCK Madde 29):**
Kullanıcının kasten yaralama fiili, karşı tarafın "haksız bir fiili" (hakaret) neticesinde meydana getirdiği hiddet veya şiddetli elemin etkisi altında işlenmiştir. TCK Madde 29/1 uyarınca, kullanıcıya verilecek cezada dörtte birinden dörtte üçüne kadar indirim yapılması hukuken mümkündür.

---

### Pratik Sonuç (Kullanıcının Sorusu İçin Net Cevap)
- **Hapis Cezası Alır mıyım?** Evet, kasten yaralama suçundan dolayı hapis veya adli para cezası alma ihtimaliniz vardır. Ancak;
    1. İlk suçunuz ise cezanın **HAGB (Hükmün Açıklanmasının Geri Bırakılması)** kapsamında kalması veya **adli para cezasına çevrilmesi** yüksek ihtimaldir.
    2. Karşı tarafın hakareti nedeniyle **haksız tahrik indirimi** alacağınız için ceza miktarı önemli ölçüde düşecektir.
- **Ceza Miktarı:** TCK 86/2 kapsamında (basit tıbbi müdahale varsayımıyla) alt sınır 6 ay hapis veya adli para cezasıdır; ancak haksız tahrik indirimi ile bu miktar daha da aşağı çekilebilir.
- **Şikayet Durumu:** Her iki suç da şikayete tabidir. Karşı tarafın küfürü için siz, sizin tokatınız için karşı taraf şikayette bulunabilir. Şikayet süresi 6 aydır.
- **Atılacak Hukuki Adımlar:** Karşı tarafın küfrettiğine dair tanık veya mesaj/kayıt varsa bunları dosyaya sunun (Haksız tahrik indirimi ve karşılıklı hakaret değerlendirmesi için). Kendi fiilinizle ilgili ise darp raporu alınması durumunda sürecin hızlanacağını unutmayın.

*Spesifik alt/üst sınır ve nitelikli haller için ilgili maddenin tam metnine başvurulmalıdır. Bu mütalaa genel bilgilendirme amaçlıdır; profesyonel bir avukattan danışmanlık almanız önerilir.*

</details>

### kavga-kufur-tokat — deneme 2

**Soru:** Tartışma sırasında karşımdaki bana küfretti, ben de ona tokat attım, burnu kanadı. Ne ceza alırım?

**Çıkarılan kavramlar:** hakaret, kasten yaralama, haksız tahrik

**Bulunan kaynaklar:** TCK 125, TCK 86, TCK 29, TCK 129, TCK 87, TCK_DOKTRIN 29, TCK_GEREKCE 125, TCK_GEREKCE 29

<details><summary>Mütalaa</summary>

### Suç 1: Kasten Yaralama
**1. Fiil:** Fail (siz), tartışma sırasında karşıdaki şahsa tokat atmış ve bu eylem neticesinde mağdurun burnunun kanamasına neden olmuştur.
**2. Hukuki Nitelendirme:** TCK Madde 86 — Kasten Yaralama.
**3. Maddi Unsur Kontrolü:** Failin kasten vücuda acı verme ve sağlığı bozma (kanama) iradesi mevcuttur. Tokatlama fiili ile burnun kanaması arasında doğrudan bir nedensellik bağı bulunmaktadır.
**4. Hukuka Aykırılık Kontrolü:** Olayda failin eylemi "meşru müdafaa" kapsamında değildir; çünkü karşı tarafın küfür etmesi (hakaret), fiziksel bir saldırı teşkil etmez. Ancak, mağdurun hakareti "haksız tahrik" unsuru oluşturabilir (bkz. TCK Madde 29). Fiil hukuka aykırıdır ve suç oluşmuştur.
**5. Ceza ve Sonuç:** Olayda burnun kanaması basit bir tıbbi müdahaleyle giderilebilecek ölçüde hafif bir yaralanma olarak değerlendirilirse, **TCK Madde 86/2** uyarınca mağdurun şikâyeti üzerine altı aydan bir yıl altı aya kadar hapis veya adlî para cezası öngörülür. Eğer kanama kemik kırığına (burun kemiği vb.) yol açmışsa **TCK Madde 87/3** kapsamında ceza artırılır. Suç, basit tıbbi müdahale düzeyindeyse şikâyete tabidir.

### Suç 2: Hakaret (Mağdurun Fiili - Bilgi Amaçlı)
**1. Fiil:** Karşıdaki şahıs size küfretmiştir.
**2. Hukuki Nitelendirme:** TCK Madde 125 — Hakaret.
**3. Maddi Unsur Kontrolü:** Kişinin onur, şeref ve saygınlığını rencide edecek nitelikte sövmek suretiyle saldırı söz konusudur.
**4. Hukuka Aykırılık Kontrolü:** Mağdurun küfrü hukuka aykırı bir fiildir.
**5. Ceza ve Sonuç:** TCK Madde 125/1 uyarınca üç aydan iki yıla kadar hapis veya adlî para cezası ile cezalandırılır. Suç şikâyete tabidir (TCK Madde 131/1).

---

### İçtima Değerlendirmesi
- **Gerçek İçtima:** Olayda karşı tarafın "hakaret" fiili ile sizin "kasten yaralama" fiiliniz farklı failer tarafından, farklı zamanlarda ve farklı eylemlerle işlenmiştir. Sizin üzerinize düşen hukuki sorumluluk sadece kasten yaralama suçudur.
- **Haksız Tahrik Etkisi:** Karşı tarafın size yönelik küfürleri (hakaret), sizin tokat atma fiiliniz için "haksız tahrik" (TCK Madde 29) teşkil eder. Bu durum, işlediğiniz kasten yaralama suçundan dolayı alacağınız cezada dörtte birinden dörtte üçüne kadar indirim yapılmasını sağlar.

---

### Pratik Sonuç
- **Hapis Cezası Alır mıyım?** Evet, kasten yaralama suçundan dolayı hapis veya adli para cezası alma ihtimaliniz vardır. Ancak burnun kanaması "basit tıbbi müdahale" düzeyinde kalırsa ve ilk suçunuz ise, cezanın adli para cezasına çevrilmesi veya HAGB (Hükmün Açıklanmasının Geri Bırakılması) kararı verilmesi kuvvetle muhtemeldir.
- **Ceza Miktarı:** TCK 86/2 uyarınca alt sınır 6 ay hapis veya adli para cezasıdır. Ancak karşı tarafın küfürleri nedeniyle "haksız tahrik" indirimi uygulanacaktır.
- **Şikayet Durumu:** Eğer yaralanma basit tıbbi müdahale ile giderilecek düzeydeyse, mağdurun şikâyeti üzerine soruşturma açılır; şikâyet olmazsa dava açılmaz.
- **Atılacak Hukuki Adımlar:** 
  1. Mağdurun küfürlerini içeren (varsa) tanık beyanlarını veya mesaj kayıtlarını toplayarak "haksız tahrik" savunması yapın.
  2. Yaralanmanın boyutunu belirlemek için darp raporu alınmasını sağlayın (kemik kırığı olup olmadığı kritiktir).
- *Not: Bu bir hukuki mütalaadır; kesin sonuçlar için dosya içeriği ile birlikte profesyonel bir avukattan destek alınız.*

</details>

### gece-konut-hirsizlik — deneme 1

**Soru:** Gece komşum kapımı kırıp evime girdi, televizyonumu alıp kaçtı. Ne suç işlemiş olur?

**Çıkarılan kavramlar:** konut dokunulmazlığının ihlali, mala zarar verme, hırsızlık

**Bulunan kaynaklar:** TCK 116, TCK 151, TCK 141, TCK 152, TCK 142, TCK 143, TCK_GEREKCE 116, TCK_GEREKCE 151

<details><summary>Mütalaa</summary>

### Suç 1: Konut Dokunulmazlığının İhlali
**1. Fiil:** Fail, mağdurun konutuna kapıyı kırarak (cebir kullanarak) ve gece vakti girmiştir.
**2. Hukuki Nitelendirme:** TCK Madde 116 — Konut Dokunulmazlığının İhlali.
**3. Maddi Unsur Kontrolü:** Mağdurun rızası dışında konuta giriş fiili mevcuttur. Kapı kırma eylemi "cebir" unsurlarını, olayın gerçekleştiği zaman ise "gece vakti" unsurunu oluşturmaktadır. Fiil ile konuta girilmesi arasında doğrudan nedensellik bağı vardır.
**4. Hukuka Aykırılık Kontrolü:** Olayda meşru müdafaa veya rıza gibi hukuka uygunluk sebebi bulunmamaktadır. Hukuka aykırılık devam etmektedir, suç oluşmuştur.
**5. Ceza ve Sonuç:** TCK Madde 116/4'e göre; fiilin cebir kullanılmak suretiyle ya da gece vakti işlenmesi halinde **bir yıldan üç yıla kadar hapis cezası** öngörülmüştür. Suç normal şartlarda şikayete tabidir ancak hırsızlık amacıyla işlendiği için TCK Madde 142/4 uyarınca soruşturma ve kovuşturma için şikayet aranmaz.

### Suç 2: Mala Zarar Verme
**1. Fiil:** Fail, konuta girmek amacıyla mağdura ait kapıyı kırmıştır.
**2. Hukuki Nitelendirme:** TCK Madde 151 — Mala Zarar Verme.
**3. Maddi Unsur Kontrolü:** Başkasının taşınır malı (kapı) tahrip edilmiş ve kullanılamaz hale getirilmiştir. Fiil ile kapının zarar görmesi arasında nedensellik bağı vardır.
**4. Hukuka Aykırılık Kontrolü:** Kapıyı kırma eylemi meşru müdafaa kapsamında değildir. Hukuka aykırılık devam etmektedir, suç oluşmuştur.
**5. Ceza ve Sonuç:** TCK Madde 151/1'e göre; başkasının taşınır malını tahrip eden kişi **dört aydan üç yıla kadar hapis veya adlî para cezası** ile cezalandırılır. Suç şikayete tabidir.

### Suç 3: Nitelikli Hırsızlık
**1. Fiil:** Fail, konuta girerek mağdura ait televizyonu alıp kaçmıştır.
**2. Hukuki Nitelendirme:** TCK Madde 142 — Nitelikli Hırsızlık (Konut dokunulmazlığının ihlali ve bina içinde muhafaza altına alınmış eşya hakkında).
**3. Maddi Unsur Kontrolü:** Zilyedinin rızası olmadan taşınır malı (televizyon) yarar sağlamak maksadıyla bulunduğu yerden alma fiili mevcuttur. Konutun içine girilmesi ve kapının kırılması suçun nitelikli hallerini oluşturmaktadır.
**4. Hukuka Aykırılık Kontrolü:** Meşru müdafaa veya rıza yoktur. Hukuka aykırılık devam etmektedir, suç oluşmuştur.
**5. Ceza ve Sonuç:** 
- TCK Madde 142/2'ye göre; bina veya eklentileri içinde muhafaza altına alınmış olan eşya hakkında işlenmesi halinde **beş yıldan on yıla kadar hapis cezası** öngörülmüştür.
- TCK Madde 142/4 uyarınca, hırsızlık suçunun işlenmesi amacıyla konut dokunulmazlığının ihlali söz konusu olduğu için bu suçtan dolayı **şikâyet aranmaz.**
- Ayrıca olay gece vakti gerçekleştiği için TCK Madde 143/1 uyarınca verilecek ceza yarı oranında artırılır.

---

### İçtima Değerlendirmesi
- **Gerçek İçtima:** Failin kapıyı kırması (Mala Zarar Verme) ve konuta girmesi (Konut Dokunulmazlığının İhlali) ile televizyonu alması (Hırsızlık) farklı fiillerdir. Bu nedenle teorik olarak cezalar toplanır.
- **Nitelikli Hallerin Etkisi:** TCK 142/4 uyarınca, hırsızlık amacıyla konuta girilmesi durumunda konut dokunulmazlığının ihlali suçundan dolayı şikayet aranmayacağı hükme bağlanmıştır.

### Pratik Sonuç (Kullanıcının Sorusuna Net Cevap)
- **Hapis cezası alır mı?** Evet, fail nitelikli hırsızlık ve konut dokunulmazlığının ihlali suçlarından dolayı ciddi bir hapis cezası ile yargılanır. Nitelikli hırsızlık için 5 yıldan başlayan (gece vakti artırımıyla daha yüksek olabilir) ceza öngörülmektedir. İlk suç olması durumunda HAGB veya adli para cezasına çevirme ihtimali değerlendirilebilir ancak nitelikli hırsızlığın ağırlığı nedeniyle bu düşük bir ihtimaldir.
- **Şikayetçi olursam ne olur?** Hırsızlık suçu (TCK 142/4 kapsamında) şikayete tabi değildir, savcılık resen soruşturma başlatır. Mala zarar verme suçunda ise şikayet hakkınız bulunmaktadır.
- **Atılacak hukuki adımlar:** Olayın hemen kolluk kuvvetlerine bildirilmesi, kapıdaki hasarın ve çalınan televizyonun tespit edilmesi için tutanak tutulması, varsa kamera kayıtlarının muhafazası gerekir.

*Not: Bu mütalaa sunulan kaynaklar ışığında hazırlanmış olup, kesin sonuç için bir avukat aracılığıyla profesyonel hukuki danışmanlık alınmalıdır.*

</details>

### gece-konut-hirsizlik — deneme 2

**Soru:** Gece komşum kapımı kırıp evime girdi, televizyonumu alıp kaçtı. Ne suç işlemiş olur?

**Çıkarılan kavramlar:** konut dokunulmazlığının ihlali, mala zarar verme, hırsızlık

**Bulunan kaynaklar:** TCK 116, TCK 151, TCK 141, TCK 152, TCK 142, TCK 143, TCK_GEREKCE 116, TCK_GEREKCE 151

<details><summary>Mütalaa</summary>

### Suç 1: Konut Dokunulmazlığının İhlali
**1. Fiil:** Fail, mağdurun konutunun kapısını kırarak gece vakti içeri girmiştir.
**2. Hukuki Nitelendirme:** TCK Madde 116 — Konut Dokunulmazlığının İhlali.
**3. Maddi Unsur Kontrolü:** Mağdurun rızası dışında konuta giriş fiili mevcuttur. Kapı kırma eylemi "cebir" unsuru, olayın gece vakti gerçekleşmesi ise nitelikli hal unsurudur. Fiil ile mağdurun özel alanının ihlali arasında doğrudan nedensellik bağı vardır.
**4. Hukuka Aykırılık Kontrolü:** Olayda meşru müdafaa veya rıza gibi bir hukuka uygunluk sebebi bulunmamaktadır. Failin konuta girmesi için haklı bir gerekçesi yoktur; dolayısıyla hukuka aykırılık devam etmektedir, suç oluşmuştur.
**5. Ceza ve Sonuç:** TCK Madde 116/4 uyarınca, fiilin cebir kullanılmak suretiyle ya da gece vakti işlenmesi halinde **bir yıldan üç yıla kadar hapis cezası** öngörülmüştür. Bu suç normal şartlarda şikayete tabidir; ancak olayda hırsızlık amacı bulunduğu için bu durum aşağıda açıklanan TCK 142/4 hükmü ile değişecektir.

### Suç 2: Hırsızlık
**1. Fiil:** Fail, konuta girerek mağdura ait televizyonu alıp kaçmıştır.
**2. Hukuki Nitelendirme:** TCK Madde 141 — Hırsızlık.
**3. Maddi Unsur Kontrolü:** Zilyedinin rızası dışında taşınır bir malı (televizyon), failin kendisine veya başkasına yarar sağlamak maksadıyla bulunduğu yerden aldığı tespit edilmiştir.
**4. Hukuka Aykırılık Kontrolü:** Failin televizyonu alma eylemi meşru müdafaa veya hakkın kullanılması kapsamında değildir. Hukuka aykırılık devam etmektedir, suç oluşmuştur.
**5. Ceza ve Sonuç:** TCK Madde 141/1 uyarınca temel ceza **bir yıldan üç yıla kadar hapis** cezasıdır. Olay gece vakti işlendiği için TCK Madde 143/1 uyarınca verilecek ceza yarı oranında artırılır. Ayrıca, suçun işlenmesi amacıyla konut dokunulmazlığının ihlali yapıldığı için TCK Madde 142/4 uyarınca bu suçtan dolayı **şikâyet aranmaz (resen takip edilir).**

### Suç 3: Mala Zarar Verme
**1. Fiil:** Fail, içeri girmek amacıyla mağdurun kapısını kırmıştır.
**2. Hukuki Nitelendirme:** TCK Madde 151 — Mala Zarar Verme.
**3. Maddi Unsur Kontrolü:** Başkasının mülkiyetinde bulunan taşınır/taşınmaz malı (kapı) tahrip eden ve kullanılamaz hale getiren fiil mevcuttur.
**4. Hukuka Aykırılık Kontrolü:** Kapıyı kırma eylemi bir hak kullanımından kaynaklanmamaktadır. Hukuka aykırılık devam etmektedir, suç oluşmuştur.
**5. Ceza ve Sonuç:** TCK Madde 151/1 uyarınca **dört aydan üç yıla kadar hapis veya adlî para cezası** öngörülmüştür. Bu suç normal şartlarda şikayete tabidir; ancak hırsızlık amacıyla işlendiği için TCK Madde 142/4 uyarınca bu suçtan dolayı da **şikâyet aranmaz.**

---

### İçtima Değerlendirmesi
- **Nitelikli Hırsızlık ve Şikayet Durumu:** Olayda hırsızlık suçu işlenmesi amacıyla konut dokunulmazlığının ihlali ve mala zarar verme fiilleri gerçekleştirilmiştir. TCK Madde 142/4 uyarınca, bu suçlardan dolayı soruşturma ve kovuşturma yapılabilmesi için **şikâyet aranmaz.**
- **Ceza Birleşimi:** Failin eylemleri hırsızlık suçunun nitelikli hallerini oluşturmaktadır. Konut dokunulmazlığını ihlal ve mala zarar verme fiilleri, hırsızlığın işlenmesi için kullanılan araçlar olduğundan, ceza tayininde bu fiillerin hırsızlık suçunun nitelikli hali kapsamında değerlendirilmesi veya gerçek içtima yoluyla cezaların toplanması söz konusu olabilir.

### Pratik Sonuç (Kullanıcının Sorusuna Net Cevap)
- **Hapis cezası alır mı?** Evet, fail hem konut dokunulmazlığını ihlal hem de hırsızlık suçlarından dolayı hapis cezası alır. Hırsızlığın gece vakti işlenmesi ve nitelikli halleri nedeniyle ceza miktarı artacaktır.
- **Şikayet/Resen Durumu:** Olay "hırsızlık amacıyla" gerçekleştiği için TCK 142/4 uyarınca şikayete tabi değildir; savcılık tarafından resen (kendiliğinden) soruşturma açılır.
- **Atılacak Hukuki Adımlar:** Mağdurun vakit kaybetmeden Cumhuriyet Savcılığına veya en yakın polis merkezine başvurarak ifade vermesi, kapıdaki hasarın ve çalınan televizyonun fotoğraflarını/bilgilerini delil olarak sunması gerekir.

*Not: Bu mütalaa sunulan kaynaklar ışığında hazırlanmış olup, kesin yargı kararı için profesyonel bir avukattan danışmanlık alınmalıdır.*

</details>

### fotograf-santaj — deneme 1

**Soru:** Eski sevgilim özel fotoğraflarımı yaymakla tehdit ediyor ve benden para istiyor. Ne yapabilirim?

**Çıkarılan kavramlar:** şantaj, tehdit, özel hayatın gizliliğini ihlal

**Bulunan kaynaklar:** TCK 107, TCK 106, TCK 134, TCK_GEREKCE 107, TCK_GEREKCE 106, TCK 37, TCK_DOKTRIN 37, TCK 132

<details><summary>Mütalaa</summary>

### Hukuki Mütalaa

Bu mütalaada, eski sevgilinizin özel fotoğraflarınızı yaymakla tehdit ederek sizden para talep etmesi eylemi, Türk Ceza Kanunu (TCK) kapsamında birden fazla suç boyutunu içermektedir. Olaydaki fiillerin hukuki nitelendirmesi aşağıda analiz edilmiştir:

### Suç 1: Şantaj
**1. Fiil:** Fail, mağdurun özel fotoğraflarını yaymakla tehdit ederek ondan para talep etmektedir.
**2. Hukuki Nitelendirme:** TCK Madde 107 — Şantaj.
**3. Maddi Unsur Kontrolü:** Kişinin şeref veya saygınlığına zarar verecek nitelikteki hususların açıklanacağı tehdidiyle (fotoğrafları yayma), mağdurun haksız çıkar sağlamaya zorlanması (para isteme) fiili mevcuttur. Fiil ile netice arasında doğrudan bir nedensellik bağı vardır.
**4. Hukuka Aykırılık Kontrolü:** Olayda mağdurun rızası veya meşru müdafaa gibi hukuka uygunluk sebebi bulunmamaktadır. Failin eylemi açıkça hukuka aykırıdır ve suç oluşturur.
**5. Ceza ve Sonuç:** TCK Madde 107/2 gerekçesinde belirtildiği üzere, şeref veya saygınlığa zarar verecek hususların açıklanacağı tehdidiyle menfaat teminine zorlama şantajdır. **TCK Madde 107/1 uyarınca; bir yıldan üç yıla kadar hapis ve beşbin güne kadar adlî para cezası** ile cezalandırılır.

### Suç 2: Tehdit
**1. Fiil:** Fail, mağdurun özel hayatına ilişkin görüntüleri yayacağını beyan ederek mağduru korkutmaktadır.
**2. Hukuki Nitelendirme:** TCK Madde 106 — Tehdit (Sair bir kötülük bildirmek).
**3. Maddi Unsur Kontrolü:** Fail, mağdurun huzur ve sükununu bozacak, karar verme hürriyetini etkileyecek "sair bir kötülük" (özel hayatın ifşası) gerçekleştireceğini bildirmektedir. TCK Madde 106 gerekçesinde belirtildiği üzere tehdit, kişilerin huzur ve sükununa karşı işlenen saldırıdır.
**4. Hukuka Aykırılık Kontrolü:** Failin eylemi hukuka uygunluk zeminine dayanmamaktadır; suç oluşmuştur.
**5. Ceza ve Sonuç:** TCK Madde 106/1 uyarınca, "sair bir kötülük" bildirmekten dolayı **mağdurun şikayeti üzerine, iki aydan altı aya kadar hapis veya adlî para cezası** öngörülmüştür.

### Suç 3: Özel Hayatın Gizliliğini İhlal
**1. Fiil:** Failin elinde mağdura ait özel fotoğrafların bulunması ve bunları yayma kastıyla hareket etmesi.
**2. Hukuki Nitelendirme:** TCK Madde 134 — Özel Hayatın Gizliliğini İhlal.
**3. Maddi Unsur Kontrolü:** Kişilerin özel hayatına ilişkin görüntülerin hukuka aykırı olarak ifşa edilmesi veya bu gizliliğin ihlal edilmesi söz konusudur. Fotoğrafların yayılması gerçekleştiği anda suç tamamlanmış olur; ancak yayma tehdidi de bu suçun hazırlık aşaması ve kastını açıkça ortaya koymaktadır.
**4. Hukuka Aykırılık Kontrolü:** Mağdurun rızası dışında elde edilen veya saklanan görüntüler özel hayatın gizliliğini ihlal eder. Suç oluşmuştur.
**5. Ceza ve Sonuç:** TCK Madde 134/2 uyarınca, görüntülerin hukuka aykırı olarak ifşa edilmesi halinde **iki yıldan beş yıla kadar hapis cezası** öngörülmüştür.

---

### İçtima Değerlendirmesi
- **Şantaj ve Tehdit:** Olayda failin para isteme amacı (şantaj) ve fotoğrafları yayma tehdidi (tehdit) bir bütünlük arz etmektedir. Ancak şantaj suçu, tehdit suçunu kapsayan daha ağır bir nitelikli suçtur. Türk hukuk pratiğinde bu tür durumlarda genellikle asıl suç olan **Şantaj** üzerinden ceza tayin edilir; ancak fiillerin farklı zamanlarda ve farklı şekillerde işlenmesi durumunda cezalar toplanabilir (Gerçek İçtima).
- **Özel Hayatın Gizliliği:** Eğer fotoğraflar yayılırsa, Şantaj suçunun yanı sıra TCK 134 kapsamında ayrıca ceza verilir.

### Pratik Sonuç (Net Cevaplar)

*   **Hapis cezası alır mı?** Evet, failin eylemleri nedeniyle hapis ve adli para cezası alması muhtemeldir. Şantaj suçundan dolayı **1 yıldan 3 yıla kadar hapis** cezası ile yargılanır. İlk suç olması durumunda HAGB (Hükmün Açıklanmasının Geri Bırakılması) veya cezanın adli para cezasına çevrilmesi ihtimali yüksektir.
*   **Tutuklanır mı?** CMK Madde 100 uyarınca; failin elindeki fotoğrafları imha etme (delil karartma) şüphesi ve mağdurun can güvenliği/huzuru üzerindeki baskı nedeniyle tutuklama ihtimali bulunmaktadır. Özellikle "özel hayatın gizliliği" içeren suçlarda yargı, tedbirleri hızlıca uygulayabilmektedir.
*   **Şikayetçi olursam ne olur?** Şantaj suçu kural olarak resen (savcılık tarafından kendiliğinden) takip edilir ancak özel hayatın gizliliğini ihlal ve tehdit unsurları için şikayetiniz kritik önemdedir. Şikayetçi olduğunuzda savcılık soruşturma başlatır, deliller (mesaj kayıtları, ses kayıtları vb.) toplanır ve fail hakkında kamu davası açılır.
*   **Atılacak hukuki adımlar:** 
    1. Faille olan tüm mesajlaşmaları, para taleplerini ve tehdit içerikli konuşmaları ekran görüntüsü alarak veya kayıt altına alarak derhal muhafaza edin.
    2. En yakın Cumhuriyet Başsavcılığına giderek "Şantaj", "Tehdit" ve "Özel Hayatın Gizliliğini İhlal" suçlamalarıyla suç duyurusunda bulunun.
    3. Fotoğrafların yayılmasını önlemek adına 6284 sayılı Kanun kapsamında koruma kararı talep edebilirsiniz.

*Not: Bu mütalaa sunulan kaynaklar ışığında hazırlanmış olup, somut olayın detaylarına göre hukuki süreç değişebilir; profesyonel bir avukattan destek almanız önerilir.*

</details>

### fotograf-santaj — deneme 2

**Soru:** Eski sevgilim özel fotoğraflarımı yaymakla tehdit ediyor ve benden para istiyor. Ne yapabilirim?

**Çıkarılan kavramlar:** şantaj, tehdit, özel hayatın gizliliğini ihlal

**Bulunan kaynaklar:** TCK 107, TCK 106, TCK 134, TCK_GEREKCE 107, TCK_GEREKCE 106, TCK 37, TCK_DOKTRIN 37, TCK 132

<details><summary>Mütalaa</summary>

### Hukuki Mütalaa

Bu mütalaa, eski sevgilinizin özel fotoğraflarınızı yaymakla tehdit ederek sizden para talep etmesi eylemi üzerine, sunulan kanun maddeleri ve hukuki ilkeler çerçevesinde hazırlanmıştır.

### Suç 1: Şantaj
**1. Fiil:** Failin (eski sevgilinizin), mağdurun özel fotoğraflarını yaymakla tehdit ederek kendisinden para talep etmesi.
**2. Hukuki Nitelendirme:** TCK Madde 107 — Şantaj (Özellikle 107/2 kapsamında).
**3. Maddi Unsur Kontrolü:** Fail, mağdurun şeref ve saygınlığına zarar verecek nitelikteki hususları açıklayacağı tehdidinde bulunarak ("fotoğrafları yaymak"), mağdurdan haksız bir çıkar sağlamaya ("para isteme") çalışmaktadır. Fiil, netice ve nedensellik bağı mevcuttur.
**4. Hukuka Aykırılık Kontrolü:** Mağdurun rızası dışındadır; olayda meşru müdafaa veya hakkın kullanılması gibi bir hukuka uygunluk sebebi bulunmamaktadır. Hukuka aykırılık devam etmektedir, suç oluşmuştur.
**5. Ceza ve Sonuç:** TCK Madde 107/2 gerekçesinde belirtildiği üzere; kişinin şeref veya saygınlığına zarar verecek nitelikteki hususların açıklanacağı tehdidinde bulunulması halinde **bir yıldan üç yıla kadar hapis ve beşbin güne kadar adlî para cezası** öngörülmektedir. TCK 139/1 uyarınca bu suçun soruşturulması ve kovuşturulması şikayete bağlıdır.

### Suç 2: Özel Hayatın Gizliliğini İhlal
**1. Fiil:** Failin, mağdurun özel hayatına ilişkin görüntüleri (fotoğrafları) hukuka aykırı olarak ifşa etme tehdidinde bulunması ve bu görüntülerin varlığı.
**2. Hukuki Nitelendirme:** TCK Madde 134 — Özel Hayatın Gizliliğini İhlal.
**3. Maddi Unsur Kontrolü:** Kişilerin özel hayatına ilişkin görüntülerin hukuka aykırı olarak ifşa edilmesi veya bu yönde bir eylemde bulunulması suçun maddi unsurudur. Fotoğrafların yayılma tehdidi, bu suçun oluştuğunu veya oluşmak üzere olduğunu göstermektedir.
**4. Hukuka Aykırılık Kontrolü:** Mağdurun rızası dışındadır; hukuka uygunluk sebebi yoktur. Suç oluşmuştur.
**5. Ceza ve Sonuç:** TCK Madde 134/2 uyarınca, özel hayatına ilişkin görüntüleri hukuka aykırı olarak ifşa eden kişi **iki yıldan beş yıla kadar hapis cezası** ile cezalandırılır. TCK 139/1 uyarınca bu suçun soruşturulması ve kovuşturulması şikayete bağlıdır.

### Suç 3: Tehdit
**1. Fiil:** Failin, mağdurun huzurunu bozacak veya ona bir kötülük yapacağını bildirmesi.
**2. Hukuki Nitelendirme:** TCK Madde 106 — Tehdit.
**3. Maddi Unsur Kontrolü:** Failin "sair bir kötülük" (fotoğrafları yaymak, huzurunu bozmak vb.) gerçekleştireceğinden bahisle mağduru korkutması suçun maddi unsurudur.
**4. Hukuka Aykırılık Kontrolü:** Meşru müdafaa yoktur; failin eylemi hukuka aykırıdır. Suç oluşmuştur.
**5. Ceza ve Sonuç:** TCK Madde 106/1 uyarınca, sair bir kötülük gerçekleştireceğinden bahisle tehditte bulunulması halinde mağdurun şikayeti üzerine **iki aydan altı aya kadar hapis veya adlî para cezası** öngörülmektedir.

---

### İçtima Değerlendirmesi
- **Fikri İçtima (TCK 44):** Şantaj ve Tehdit eylemleri aynı fiil (fotoğrafları yaymakla para isteme) kapsamında gerçekleştiği için fikri içtima söz konusu olabilir. Bu durumda fail hakkında en ağır ceza olan **Şantaj (1-3 yıl hapis)** cezası üzerinden değerlendirme yapılır.
- **Gerçek İçtima:** Özel hayatın gizliliğini ihlal suçu, şantaj eylemiyle birleşse dahi ayrı bir suç başlığı olduğu için bu iki suçun cezalarıın toplanması (gerçek içtima) söz konusu olabilir.

---

### Pratik Sonuç
- **Hapis Cezası Alır mı?** Evet, failin eylemleri ağır ceza öngören suçları kapsamaktadır. Özellikle Şantaj ve Özel Hayatın Gizliliğini İhlal suçlarından dolayı hapis cezası alma ihtimali yüksektir. İlk suç olması durumunda HAGB (Hükmün Açıklanmasının Geri Bırakılması) veya adli para cezasına çevirme seçenekleri değerlendirilebilir.
- **Şikayet Durumu:** Bu suçların tamamı TCK 139/1 uyarınca şikayete tabidir. Şikayet süresi genel olarak fiilin öğrenilmesinden itibaren 6 aydır.
- **Tutuklama İhtimali:** Failin elindeki görüntüleri yayma ihtimalinin devam etmesi (delilleri karartma veya mağduru baskı altında tutma şüphesi) ve suçun niteliği göz önüne alındığında, CMK 100 uyarınca tutuklama veya adli kontrol tedbirleri gündeme gelebilir.
- **Atılacak Adımlar:** 
  1. Tehdit mesajlarını, para taleplerini ve fotoğrafların varlığına dair kanıtları (ekran görüntüsü, ses kaydı vb.) derhal muhafaza edin.
  2. En yakın Cumhuriyet Başsavcılığına veya Polis Merkezi Amirliğine giderek suç duyurusunda bulunun.
  3. Görüntülerin yayılmasını önlemek adına "Erişim Engelleme" ve "Veri Temizleme" taleplerini içeren hukuki süreci başlatın.

*Not: Bu mütalaa genel bilgilendirme amaçlıdır; somut olayın detaylarına göre sonuçlar değişebilir. Sürecin takibi için profesyonel bir avukattan destek almanız önerilir.*

</details>

### internet-dolandiricilik — deneme 1

**Soru:** İnternetten telefon aldım, parayı gönderdim ama ürün gelmedi, satıcıya ulaşamıyorum.

**Çıkarılan kavramlar:** dolandırıcılık

**Bulunan kaynaklar:** TCK 157, TCK 158, TCK_GEREKCE 158, TCK_GEREKCE 157, TCK 159, TCK_GEREKCE 159, TCK 197, CGTIK 90

<details><summary>Mütalaa</summary>

### Suç 1: Dolandırıcılık

**1. Fiil:** Fail, internet üzerinden telefon satacağını beyan ederek mağdurun parasını almış ancak ürünü göndermemiştir ve şu an ulaşılmaz durumdadır.
**2. Hukuki Nitelendirme:** TCK Madde 157 — Dolandırıcılık.
**3. Maddi Unsur Kontrolü:** Failin internet üzerinden satış vaadiyle mağduru aldatması "hileli davranış" unsurunu oluşturur. Mağdurun parasını göndermesi "zarar", failin bu parayı alması ise "yarar" unsurudur. Fiil ile netice arasında doğrudan nedensellik bağı bulunmaktadır.
**4. Hukuka Aykırılık Kontrolü:** Olayda meşru müdafaa, rıza veya kanunun hükmünü yerine getirme gibi bir hukuka uygunluk sebebi bulunmamaktadır. Failin eylemi kasten mağduru aldatmaya yönelik olup hukuka aykırılık devam etmektedir; suç oluşmuştur.
**5. Ceza ve Sonuç:** TCK Madde 157/1'e göre, failin bir yıldan beş yıla kadar hapis ve beşbin güne kadar adlî para cezası ile cezalandırılması öngörülür.

### Suç 2: Nitelikli Dolandırıcılık (Bilişim Sistemlerinin Araç Olarak Kullanılması)

**1. Fiil:** Fail, internet üzerinden telefon satacağını beyan ederek mağdurun parasını almış ancak ürünü göndermemiştir.
**2. Hukuki Nitelendirme:** TCK Madde 158 — Nitelikli Dolandırıcılık (Bilişim sistemlerinin araç olarak kullanılması suretiyle).
**3. Maddi Unsur Kontrolü:** Olay, internet üzerinden gerçekleştiği için "bilişim sistemlerinin araç olarak kullanılması" niteliğini taşımaktadır. TCK Madde 158 gerekçesinde belirtildiği üzere, dolandırıcılık suçunun oluşumu için hileli davranış ve bu hilenin etkisiyle bir menfaat elde edilmesi gerekmektedir; olayda bu unsurlar mevcuttur.
**4. Hukuka Aykırılık Kontrolü:** Failin interneti kullanarak mağduru aldatması hukuka aykırı bir eylemdir. Meşru müdafaa veya benzeri bir durum söz konusu değildir. Suç oluşmuştur.
**5. Ceza ve Sonuç:** TCK Madde 158/1-f uyarınca, bilişim sistemlerinin araç olarak kullanılması suretiyle işlenen dolandırıcılık suçunun cezası üç yıldan on yıla kadar hapis ve beşbin güne kadar adlî para cezasıdır. Ancak kaynakta belirtilen özel hükme göre; **(f) bendinde sayılan hallerde hapis cezasının alt sınırı dört yıldan az olamaz** ve adli para cezası miktarı suçtan elde edilen menfaatin iki katından az olamaz.

---

### İçtima Değerlendirmesi
Olayda failin internet üzerinden gerçekleştirdiği tek bir dolandırıcılık eylemi bulunmaktadır. Bu eylem, hem temel dolandırıcılık (TCK 157) hem de nitelikli dolandırıcılık (TCK 158/1-f) unsurlarını aynı anda taşımaktadır. Türk Ceza Kanunu sistematiği gereği, suçun nitelikli hali (TCK 158) uygulanacaktır.

---

### Pratik Sonuç
*   **Hapis Cezası Alır mı?** Evet, failin eylemi "Nitelikli Dolandırıcılık" suçunu oluşturmaktadır. TCK Madde 158/1-f uyarınca **4 yıldan 10 yıla kadar hapis cezası** ve suçtan elde edilen menfaatin iki katından az olamayacak adli para cezası ile cezalandırılması muhtemeldir.
*   **Şikayet Durumu:** Dolandırıcılık suçu kural olarak resen takip edilir (şikayete bağlı değildir), ancak mağdurun şikayeti ve delillerin sunulması soruşturmanın hızlanması açısından kritiktir.
*   **Atılacak Hukuki Adımlar:** 
    1.  İnternet üzerinden yapılan yazışmaların ekran görüntüleri, ödeme dekontu ve ürünün gönderilmediğine dair kanıtlar derlenmelidir.
    2.  Vakit kaybetmeden Cumhuriyet Başsavcılığına veya en yakın polis merkezine "Bilişim Sistemlerinin Araç Olarak Kullanılması Suretiyle Nitelikli Dolandırıcılık" suçlamasıyla suç duyurusunda bulunulmalıdır.
*   **Tutuklama İhtimali:** Failin kaçma şüphesi (ulaşılamıyor olması) ve delilleri karartma ihtimali göz önüne alındığında, CMK 100 uyarınca tutuklama riski bulunmaktadır.

*Not: Bu mütalaa sunulan kaynaklar ışığında hazırlanmış olup, kesin hukuki sonuç için bir avukatla çalışmanız önerilir.*

> ⚠️ Otomatik kontrol: Şu ceza aralıkları verilen kaynak metinlerde bulunamadı: “4 yıldan 10 yıla kadar”. Bu aralıkları ilgili kanun maddesinin güncel metninden doğrulayın.

</details>

### internet-dolandiricilik — deneme 2

**Soru:** İnternetten telefon aldım, parayı gönderdim ama ürün gelmedi, satıcıya ulaşamıyorum.

**Çıkarılan kavramlar:** dolandırıcılık

**Bulunan kaynaklar:** TCK 157, TCK 158, TCK_GEREKCE 158, TCK_GEREKCE 157, TCK 159, TCK_GEREKCE 159, TCK 197, CGTIK 90

<details><summary>Mütalaa</summary>

### Suç 1: Dolandırıcılık
**1. Fiil:** Failin internet üzerinden telefon satacağını beyan ederek mağdurun parasını alması ancak karşılığında ürünü göndermemesi ve iletişimi kesmesi.
**2. Hukuki Nitelendirme:** TCK Madde 157 — Dolandırıcılık.
**3. Maddi Unsur Kontrolü:** Failin internet üzerinden satış vaadiyle mağduru aldatması "hileli davranış" unsurunu oluşturur. Mağdurun parasını göndermesi "zarar", failin bu parayı alması ise "yarar" unsurudur. Fiil ile netice arasında doğrudan nedensellik bağı vardır.
**4. Hukuka Aykırılık Kontrolü:** Olayda meşru müdafaa, rıza veya kanunun hükmünü yerine getirme gibi bir hukuka uygunluk sebebi bulunmamaktadır. Hukuka aykırılık devam etmektedir, suç oluşmuştur.
**5. Ceza ve Sonuç:** TCK Madde 157/1'e göre; bir yıldan beş yıla kadar hapis ve beşbin güne kadar adlî para cezası öngörülmüştür. Bu suç şikayete tabi değildir, resen takip edilir.

### Suç 2: Nitelikli Dolandırıcılık (Bilişim Sistemlerinin Araç Olarak Kullanılması)
**1. Fiil:** İnternet üzerinden gerçekleştirilen satış vaadi ve hileli davranışla para temini.
**2. Hukuki Nitelendirme:** TCK Madde 158/1-f — Bilişim sistemlerinin araç olarak kullanılması suretiyle nitelikli dolandırıcılık.
**3. Maddi Unsur Kontrolü:** Dolandırıcılık suçunun internet (bilişim sistemi) üzerinden işlenmesi, suçun nitelikli halini oluşturur. Failin mağduru dijital ortamda aldatarak menfaat sağlaması maddi unsurları karşılamaktadır.
**4. Hukuka Aykırılık Kontrolü:** Meşru müdafaa veya benzeri bir hukuka uygunluk sebebi bulunmamaktadır. Suç oluşmuştur.
**5. Ceza ve Sonuç:** TCK Madde 158/1'e göre; üç yıldan on yıla kadar hapis ve beşbin güne kadar adlî para cezası öngörülmüştür. Ancak kaynakta belirtilen özel hükme göre, (f) bendi kapsamında hapis cezasının alt sınırı **dört yıldan**, adli para cezasının miktarı ise suçtan elde edilen menfaatin iki katından az olamaz. Suç resen takip edilir.

### İçtima Değerlendirmesi
Olayda tek bir fiil (internet üzerinden satış vaadiyle dolandırma) birden fazla hukuki nitelendirme (temel dolandırıcılık ve nitelikli dolandırıcılık) oluşturmaktadır. Bu durumda **TCK Madde 44 uyarınca Fikri İçtima** hükümleri uygulanır; yani fail hakkında en ağır ceza olan "Nitelikli Dolandırıcılık" suçundan dolayı cezalandırma yapılır.

### Pratik Sonuç (Kullanıcının Sorusuna Net Cevap)
*   **Hapis cezası alır mı?** Evet, failin eylemi nitelikli dolandırıcılık suçunu oluşturmaktadır. Failin **4 yıldan 10 yıla kadar hapis** ve suçtan elde edilen menfaatin iki katından az olamayacak miktarda adli para cezası alması muhtemeldir.
*   **Şikayet/Takip Durumu:** Suç şikayete tabi değildir, savcılık tarafından resen takip edilir. Ancak mağdurun hızlı aksiyon alması için suç duyurusunda bulunması gerekir.
*   **Atılacak Hukuki Adımlar:** 
    1.  Vakit kaybetmeden Cumhuriyet Başsavcılığına veya en yakın polis merkezine giderek "Bilişim Sistemleri Aracılığıyla Nitelikli Dolandırıcılık" suçlamasıyla şikayetçi olunmalıdır.
    2.  Paranın gönderildiği banka dekontu, satıcı ile yapılan yazışmalar (WhatsApp, Instagram vb.) ve ilan linki gibi tüm deliller savcılığa sunulmalıdır.
    3.  Savcılık aracılığıyla IBAN sahibi hakkında banka hesaplarına bloke konulması talep edilmelidir.

*Not: Bu bir hukuki mütalaadır; kesin sonuçlar için dosya içeriği ile birlikte profesyonel bir avukattan danışmanlık alınmalıdır.*

> ⚠️ Otomatik kontrol: Şu ceza aralıkları verilen kaynak metinlerde bulunamadı: “4 yıldan 10 yıla kadar”. Bu aralıkları ilgili kanun maddesinin güncel metninden doğrulayın.

</details>

### mesru-savunma-baston — deneme 1

**Soru:** Gece evime giren hırsıza bastonla vurdum, kolu kırıldı. Ben de ceza alır mıyım?

**Çıkarılan kavramlar:** kasten yaralama, meşru savunma

**Bulunan kaynaklar:** TCK 86, TCK 25, TCK 87, TCK 27, TCK_DOKTRIN 25, TCK 143, TCK_GEREKCE 25, TCK_GEREKCE 86

<details><summary>Mütalaa</summary>

### Suç 1: Kasten Yaralama
**1. Fiil:** Fail, konuta giren hırsıza bastonla vurmuştur.
**2. Hukuki Nitelendirme:** TCK Madde 86 — Kasten Yaralama.
**3. Maddi Unsur Kontrolü:** Mağdurun vücuduna acı veren ve sağlığını bozan bir fiil mevcuttur; netice (yaralanma) oluşmuştur; fiil ile netice arasında nedensellik bağı vardır.
**4. Hukuka Aykırılık Kontrolü:** Olayda "Meşru Savunma" (TCK Madde 25/1) durumu mevcuttur. Fail, konuta gece vakti giren hırsıza karşı kendini koruma amacıyla hareket etmiştir. Eğer bu müdahale saldırıyı defetmek için gerekli ölçüde ve orantılı yapılmışsa fiil hukuka uygunluk kazanır ve suç oluşmaz.
**5. Ceza ve Sonuç:** Meşru savunma sınırları dahilindeyse ceza verilmez. Sınır aşılmışsa TCK 86/1 kapsamında değerlendirilir (Şikayete tabi değildir, resen takip edilir).

### Suç 2: Neticesi Sebebiyle Ağırlaşmış Yaralama
**1. Fiil:** Failin müdahalesi sonucunda hırsızın kolu kırılmıştır.
**2. Hukuki Nitelendirme:** TCK Madde 87/3 — Neticesi Sebebiyle Ağırlaşmış Yaralama (Kırık veya çıkık).
**3. Maddi Unsur Kontrolü:** Kasten yaralama fiili sonucunda vücutta kemik kırılması neticesi oluşmuştur.
**4. Hukuka Aykırılık Kontrolü:** TCK Madde 25/1 kapsamında meşru savunma hükümleri bu suç için de geçerlidir. Savunmanın saldırı ile orantılı olması durumunda ceza verilmez.
**5. Ceza ve Sonuç:** Meşru savunma sınırları aşılmamışsa ceza verilmez. Sınır aşılmışsa TCK 87/3 uyarınca "yukarıdaki maddeye göre belirlenen ceza [TCK 86/1: bir yıl altı aydan üç yıla kadar], kırık veya çıkığın hayat fonksiyonlarındaki etkisine göre, yarısına kadar artırılır" şeklinde hükmolunur.

### Meşru Savunma ve Sınırın Aşılması Analizi
Olayda hırsızın gece vakti konuta girmesi "haksız bir saldırı" niteliğindedir (TCK Madde 25/1). TCK Madde 25 gerekçesinde belirtildiği üzere, savunmanın **"saldırı ile orantılı biçimde"** olması gerekir. Bastonla müdahale, konuta giren ve tehdit oluşturan bir hırsıza karşı genellikle "orantılı" kabul edilebilir.

Eğer savunma sırasında aşırı bir heyecan veya korku nedeniyle sınır aşılmışsa (TCK Madde 27/2), yine ceza verilmez. Ancak müdahale, saldırıyı defetmek için gerekli ölçüyü çoktan aşmışsa (örneğin hırsız etkisiz hale geldikten sonra da vurmaya devam etmek gibi) meşru savunma hükümleri uygulanmayabilir.

### İçtima Değerlendirmesi
Olayda tek bir failin, hırsıza yönelik gerçekleştirdiği müdahaleler söz konusudur. Kasten yaralama fiili neticesinde kırık oluştuğu için bu durum **TCK 87/3** kapsamında değerlendirilir. Eğer meşru savunma sınırları aşılmışsa, bu suçtan dolayı ceza verilir.

### Pratik Sonuç
- **Hapis cezası alır mısınız?** Eğer müdahaleniz sadece hırsızı durdurmak veya konuttan uzaklaştırmak amacıyla yapıldıysa ve saldırı ile orantılıysa (örneğin içeri girdiğinde bastonla engel olduysanız) **ceza almazsınız.**
- **Sınır aşılırsa ne olur?** Müdahalenin "aşırı" bulunması durumunda TCK 87/3 uyarınca hapis cezası söz konusu olabilir. Ancak ilk suç olması ve meşru savunma sınırına yakın bir müdahale olduğu için HAGB (Hükmün Açıklanmasının Geri Bırakılması) veya adli para cezasına çevirme ihtimali yüksektir.
- **Atılacak hukuki adımlar:** Olayın gece vakti ve konutta gerçekleştiğini, hırsızın saldırganlığını ve sizin savunma amaçlı hareket ettiğinizi vurgulayan delilleri (varsa kamera kaydı, tanık beyanı vb.) hazırlayın.

*Not: Bu bir hukuki mütalaadır; somut olayın detaylarına göre sonuç değişebileceği için profesyonel bir avukattan destek almanız önerilir.*

</details>

### mesru-savunma-baston — deneme 2

**Soru:** Gece evime giren hırsıza bastonla vurdum, kolu kırıldı. Ben de ceza alır mıyım?

**Çıkarılan kavramlar:** kasten yaralama, meşru savunma

**Bulunan kaynaklar:** TCK 86, TCK 25, TCK 87, TCK 27, TCK_DOKTRIN 25, TCK 143, TCK_GEREKCE 25, TCK_GEREKCE 86

<details><summary>Mütalaa</summary>

### Hukuki Mütalaa

Bu mütalaa, gece vakti konuta giren bir hırsıza karşı savunma amacıyla yapılan müdahale ve neticesinde meydana gelen yaralanma fiili üzerinden hazırlanmıştır.

---

### ### Suç 1: Kasten Yaralama
**1. Fiil:** Failin (sizin), konuta giren şahsa baston ile vurması eylemi.
**2. Hukuki Nitelendirme:** TCK Madde 86 — Kasten Yaralama.
**3. Maddi Unsur Kontrolü:** Fail, mağdurun vücuduna acı veren ve sağlığını bozan bir fiilde bulunmuştur (vurma eylemi). Netice (yaralanma) gerçekleşmiş ve fiil ile netice arasında nedensellik bağı mevcuttur.
**4. Hukuka Aykırılık Kontrolü:** Olayda "Meşru Savunma" (TCK Madde 25/1) durumu bulunmaktadır. Fail, konutuna yönelik haksız bir saldırıyı (hırsızlık girişimi) o anda defetmek zorunluluğu ile hareket etmiştir. TCK Madde 25 gerekçesinde belirtildiği üzere; "gerçekleşen haksız saldırıyı o anda hal ve koşullara göre saldırı ile orantılı biçimde defetmek" hukuka uygunluk nedenidir. Eğer müdahale, sadece saldırıyı durduracak ölçüde yapılmışsa fiil suç oluşturmaz.
**5. Ceza ve Sonuç:** Meşru savunma şartları oluştuğu takdirde ceza verilmez.

### ### Suç 2: Neticesi Sebebiyle Ağırlaşmış Yaralama (Kırık/Çıkık)
**1. Fiil:** Bastonla vurulması neticesinde mağdurun kolunun kırılması.
**2. Hukuki Nitelendirme:** TCK Madde 87/3 — Neticesi Sebebiyle Ağırlaşmış Yaralama.
**3. Maddi Unsur Kontrolü:** Kasten yaralama fiili sonucunda vücutta kemik kırılması meydana gelmiştir. Bu durum, suçun nitelikli bir neticeye ulaşmasıdır.
**4. Hukuka Aykırılık Kontrolü:** TCK Madde 25/1 kapsamında değerlendirilir. Meşru savunma sınırları içerisinde kalan (saldırıyı defedecek ölçüdeki) müdahalelerde, netice ağırlaşsa dahi ceza sorumluluğu kalkar.
**5. Ceza ve Sonuç:** Meşru savunma sınırları içinde kalındığı takdirde ceza verilmez.

---

### ### İçtima Değerlendirmesi
Olayda tek bir fiil (bastonla vurma) söz konusudur. Bu fiil hem kasten yaralama hem de neticesi sebebiyle ağırlaşmış yaralamayı oluşturmaktadır. Ancak her iki suçun da temelinde "Meşru Savunma" hukuka uygunluk nedeni bulunduğu için, bu nedenin kabulü halinde herhangi bir ceza uygulanmayacaktır.

---

### ### Pratik Sonuç (Sorunuzun Cevabı)

**Hapis cezası alır mısınız?**
Eğer müdahaleniz **meşru savunma** sınırları içerisinde kalmışsa (yani sadece hırsızı durdurmak veya kendinizi korumak için gerekli ölçüde baston kullandıysanız), **ceza almazsınız.** TCK Madde 25/1 uyarınca "faile ceza verilmez".

Ancak şu iki durumda hukuki durum değişebilir:
1.  **Sınırın Aşılması (TCK 27):** Eğer hırsız etkisiz hale gelmiş veya kaçmaya başlamışken siz vurmaya devam ettiyseniz, meşru savunmada sınırın aşılmış sayılabilir. Bu durumda "mazur görülebilecek bir heyecan, korku veya telaştan" ileri geldiği ispatlanırsa yine ceza almayabilirsiniz (TCK 27/2).
2.  **Orantısızlık:** Eğer hırsız tamamen savunmasız bir durumdayken çok ağır ve aşırı bir şiddet uygulandıysa, mahkeme meşru savunma sınırının aşıldığına karar verebilir.

**Atılacak Hukuki Adımlar:**
*   Olayın gece vakti gerçekleşmesi ve konut dokunulmazlığının ihlal edilmesi (hırsızlık girişimi) sizin lehinize olan "haksız saldırı" unsurunu güçlendirir.
*   Mümkünse olay yerindeki kamera kayıtlarını veya varsa tanık beyanlarını muhafaza edin.
*   Olayın gelişimi (hırsızın silahlı olup olmadığı, size yöneldiği vb.) meşru savunmanın "orantılılık" şartını belirleyen en kritik unsurdur.

*Not: Bu bir hukuki mütalaadır; somut olayın detaylarına göre yargı kararı değişebilir. Netice için profesyonel bir avukattan destek almanız önerilir.*

</details>

### hagb-ilk-suc — deneme 1

**Soru:** İlk kez suç işledim, 1 yıl hapis cezası aldım. HAGB alabilir miyim?

**Çıkarılan kavramlar:** hükmün açıklanmasının geri bırakılması, hürriyeti bağlayıcı ceza

**Bulunan kaynaklar:** CMK 231, TCK 14, TCK 51, TCK 50, TCK_DOKTRIN 14, TCK_GEREKCE 14, CMK 286, TCK 21

<details><summary>Mütalaa</summary>

### Hukuki Mütalaa

**Olay Özeti:** İlk kez suç işleyen bir şahsın, mahkeme tarafından 1 yıl hapis cezasına çarptırılması durumunda Hükmün Açıklanmasının Geri Bırakılması (HAGB) kararı alıp alamayacağının tespiti.

---

### Suç Analizi ve Mevcut Durum Değerlendirmesi

**1. Fiil:** Kullanıcı, mahkeme tarafından "1 yıl hapis cezası" aldığını beyan etmiştir. (Fiilin niteliği belirtilmemiştir).
**2. Hukuki Nitelendirme:** Bu durum, bir ceza yargılamasının sonuçlanmış veya hüküm aşamasına gelmiş halidir. İlgili mevzuat; **CMK Madde 231** (HAGB), **TCK Madde 51** (Cezanın Ertelenmesi) ve **TCK Madde 50** (Seçenek Yaptırımlar) çerçevesinde değerlendirilir.
**3. Maddi Unsur Kontrolü:** Kullanıcı "ilk kez suç işledim" beyanında bulunmuştur; bu durum TCK 51/1(a) ve HAGB şartları için kritik bir maddi unsurdur.
**4. Hukuka Aykırılık Kontrolü:** Mahkemece verilen ceza, yargılama sonucunda hukuka uygun şekilde tesis edilmiş kabul edilmektedir.
**5. Ceza ve Sonuç:** 1 yıllık hapis cezası "kısa süreli" bir hapis cezasıdır.

---

### Hukuki Değerlendirme Boyutları

#### ### CMK Madde 231 — Hükmün Açıklanmasının Geri Bırakılması (HAGB)
**1. Fiil:** Mahkemenin verdiği 1 yıllık hapis cezasının açıklanmasının geri bırakılması talebi.
**2. Hukuki Nitelendirme:** CMK Madde 231 kapsamında HAGB hükümleri.
**3. Maddi Unsur Kontrolü:** Kullanıcının ilk suçunu işlemiş olması ve cezanın süresi (1 yıl).
**4. Hukuka Aykırılık Kontrolü:** Suçun niteliği "İnkılâp Kanunlarında yer alan suçlar" değilse (CMK 231/14), HAGB uygulanabilir.
**5. Ceza ve Sonuç:** CMK Madde 231'e göre, mahkemece verilen cezanın miktarı ve suçun niteliği uygunsa HAGB kararı verilebilir. Ancak bu bir hak değil, mahkemenin takdiridir. Suçun türü (örneğin bazı ağır suçlar veya özel kanun kapsamındaki suçlar) HAGB'ye engel teşkil edebilir.

#### ### TCK Madde 51 — Hapis Cezasının Ertelenmesi
**1. Fiil:** Verilen 1 yıllık hapis cezasının infaz edilmeden ertelenmesi talebi.
**2. Hukuki Nitelendirme:** TCK Madde 51 kapsamında Cezanın Ertelenmesi.
**3. Maddi Unsur Kontrolü:** Ceza süresi (1 yıl), TCK 51/1 uyarınca "iki yıl veya daha az" sınırının altındadır. Kullanıcının ilk suçunu işlemiş olması (TCK 51/1-a) şartı mevcuttur.
**4. Hukuka Aykırılık Kontrolü:** Suçun işlenmesinden sonra yargılama sürecinde gösterilen pişmanlık mahkemece kanaat oluşturursa erteleme mümkündür.
**5. Ceza ve Sonuç:** TCK Madde 51/1'e göre, kişi daha önce kasıtlı bir suçtan dolayı üç aydan fazla hapis cezasına mahkûm edilmemişse ve pişmanlık gösterirse ceza ertelenebilir.

#### ### TCK Madde 50 — Kısa Süreli Hapis Cezasına Seçenek Yaptırımlar
**1. Fiil:** 1 yıllık hapis cezasının adli para cezası veya başka bir yaptırıma çevrilmesi.
**2. Hukuki Nitelendirme:** TCK Madde 50 kapsamında Seçenek Yaptırımlar.
**3. Maddi Unsur Kontrolü:** Ceza süresi (1 yıl) "kısa süreli hapis cezası" kapsamındadır.
**4. Hukuka Aykırılık Kontrolü:** Suçun işlenişindeki özellikler ve kişinin sosyal/ekonomik durumu dikkate alınır.
**5. Ceza ve Sonuç:** TCK Madde 50/1 uyarınca, mahkeme suçlunun kişiliğine ve pişmanlığına göre hapis cezasını adli para cezasına veya diğer seçenek yaptırımlara çevirebilir.

---

### İçtima Değerlendirmesi
Olayda tek bir hüküm (1 yıl hapis) söz konusudur. Bu hükmün infazı aşamasında mahkeme; **HAGB**, **Cezanın Ertelenmesi** veya **Seçenek Yaptırımlar** seçeneklerinden uygun olanı (veya birden fazlasını birlikte değerlendirerek) uygulayacaktır.

---

### Pratik Sonuç (Kullanıcının Sorusuna Net Cevap)

**HAGB alabilir misiniz?**
Evet, 1 yıllık hapis cezası aldığınız ve ilk suçunuz olduğu için **HAGB alma ihtimaliniz oldukça yüksektir.** Ancak bu durum şu üç kritere bağlıdır:
1.  **Suçun Niteliği:** İşlediğiniz suç "İnkılâp Kanunları" kapsamındaki bir suç değilse (CMK 231/14), HAGB uygulanabilir.
2.  **Mahkemenin Takdiri:** Mahkeme, suçun işleniş biçimi ve sizin yargılama sürecindeki tutumunuzu göz önünde bulundurarak bu kararı verir.
3.  **Alternatifler:** Eğer mahkeme HAGB vermezse; cezanız 2 yılın altında olduğu için **TCK Madde 51 uyarınca "Cezanın Ertelenmesi"** veya **TCK Madde 50 uyarınca "Adli Para Cezasına Çevrilmesi"** seçenekleri de güçlü hukuki dayanaklardır.

**Atılacak Hukuki Adımlar:**
*   Mahkeme kararını tebliğ aldıktan sonra, savunmanızda ve duruşma aşamasında **TCK 51 (Erteleme)** ve **CMK 231 (HAGB)** hükümlerine dayanarak pişmanlığınızı vurgulayan bir beyanda bulunmalısınız.
*   Suçun niteliğine göre TCK 50 kapsamında seçenek yaptırımların uygulanmasını talep edebilirsiniz.

*Not: Bu mütalaa genel bilgilendirme amaçlıdır; dosyanızdaki özel detaylar (suçun türü, deliller vb.) sonucu değiştirebilir. Net bir sonuç için profesyonel bir avukattan danışmanlık alınız.*

</details>

### hagb-ilk-suc — deneme 2

**Soru:** İlk kez suç işledim, 1 yıl hapis cezası aldım. HAGB alabilir miyim?

**Çıkarılan kavramlar:** hükmün açıklanmasının geri bırakılması, hürriyeti bağlayıcı ceza

**Bulunan kaynaklar:** CMK 231, TCK 14, TCK 51, TCK 50, TCK_DOKTRIN 14, TCK_GEREKCE 14, CMK 286, TCK 21

<details><summary>Mütalaa</summary>

### Suç Analizi: Hükmün Açıklanmasının Geri Bırakılması (HAGB) Uygunluğu

**1. Fiil:** Kullanıcının ilk kez suç işlemiş olması ve mahkemece 1 yıl hapis cezasına çarptırılmış olması.
**2. Hukuki Nitelendirme:** CMK Madde 231 — Hükmün Açıklanmasının Geri Bırakılması (HAGB).
**3. Maddi Unsur Kontrolü:** Kullanıcı mahkumiyet almış olup, ceza miktarı (1 yıl) ve suç geçmişi (ilk kez suç işlemiş olması) hukuki değerlendirme için yeterli veridir.
**4. Hukuka Aykırılık Kontrolü:** Mahkemece verilen hüküm bir yargılama sonucudur; bu aşamada fiilin hukuka uygunluğu değil, mahkumiyetin infazı ve ertelenme şartları üzerinde durulmaktadır.
**5. Ceza ve Sonuç:** CMK Madde 231'e göre HAGB kararı verilebilir. Kullanıcının aldığı 1 yıllık hapis cezası, genel uygulama çerçevesinde HAGB için uygun bir süredir.

### İçtima Değerlendirmesi
Olayda tek bir mahkumiyet ve ceza miktarı belirtildiği için içtima (suçların birleşmesi) değerlendirmesine gerek görülmemiştir.

### Pratik Sonuç (Net Cevap)

*   **HAGB Alabilir misiniz?** Evet, büyük olasılıkla alabilirsiniz. 1 yıllık hapis cezası ve ilk kez suç işlemiş olmanız HAGB için en temel uygunluk şartlarını karşılamaktadır.
*   **Cezanın Durumu:** CMK Madde 231 uyarınca HAGB kararı verilirse, mahkeme hükmü açıklamaz; bu karar özel bir sisteme kaydedilir ve belirli bir denetim süresi boyunca suç işlemeyip kurallara uyarsanız hüküm açıklanmaz (yani sicilinize işlenmez).
*   **Alternatif Yaptırımlar:** Eğer HAGB kararı verilmezse, şu iki seçenek de gündeme gelebilir:
    1.  **Hapis Cezasının Ertelenmesi:** TCK Madde 51/1 uyarınca, 2 yıl veya daha az süreyle hapis cezasına mahkûm edilen kişinin (ve ilk kez suç işlemiş olması gibi şartların varlığı durumunda) cezası ertelenebilir.
    2.  **Seçenek Yaptırımlar:** TCK Madde 50 uyarınca, bazı özel durumlarda (yaş sınırı veya diğer nitelikli haller varsa) hapis cezasının adli para cezasına çevrilmesi veya başka bir seçenek yaptırıma dönüştürülmesi mümkündür.
*   **Atılacak Adımlar:** Mahkeme aşamasında "Hükmün Açıklanmasının Geri Bırakılması" talebinde bulunulmalı ve suçun işlenişindeki pişmanlık ile sosyal durum vurgulanmalıdır.

*Not: Bu bir hukuki mütalaadır; kesin sonuç için dosyanızın detaylarıyla birlikte profesyonel bir avukattan danışmanlık alınız.*

</details>

