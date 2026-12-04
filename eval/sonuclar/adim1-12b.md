# Test sonucu: adim1-12b

- Tarih: 2026-12-04T17:34:48
- Embedding modeli: `intfloat/multilingual-e5-base`
- Koleksiyon: `tck_koleksiyonu_e5` (1695 belge)
- LLM: `gemma-4-12b-it-qat`
- Düşünme: kavram çıkarma `none`, mütalaa `varsayılan` (sıcaklık 0.1)
- Tekrar: her soru 2 kez

**Kaynak kapsaması:** 28/40 = 70% · **Yanıtta atıf:** 27/40 = 68% · **Ortalama süre:** 58.5 sn · **Hatalı deneme:** 0 · **Otomatik kontrol uyarısı:** 0 · **Ek soru (kapsamaya katılmadı):** 0

Kaynak kapsaması: beklenen madde aramanın getirdiği kaynaklarda var mı (gerekçe ve doktrin kaydı da o maddeye sayılır). Yanıtta atıf: mütalaada o maddeye atıf yapılmış mı.

| Soru | Deneme | Kaynakta / beklenen | Yanıtta | Kaynakta eksik | Süre (sn) |
|---|---|---|---|---|---|
| kavga-kufur-tokat | 1 | 3/4 | 3/4 | TCK 129 | 52.9 |
| kavga-kufur-tokat | 2 | 3/4 | 3/4 | TCK 129 | 48.5 |
| gece-konut-hirsizlik | 1 | 4/5 | 3/5 | TCK 143 | 88.6 |
| gece-konut-hirsizlik | 2 | 4/5 | 3/5 | TCK 143 | 55.0 |
| fotograf-santaj | 1 | 1/3 | 2/3 | TCK 107, TCK 134 | 75.0 |
| fotograf-santaj | 2 | 3/3 | 3/3 | - | 70.5 |
| internet-dolandiricilik | 1 | 2/2 | 2/2 | - | 56.7 |
| internet-dolandiricilik | 2 | 2/2 | 2/2 | - | 57.5 |
| mesru-savunma-baston | 1 | 2/4 | 2/4 | TCK 27, TCK 87 | 44.6 |
| mesru-savunma-baston | 2 | 2/4 | 2/4 | TCK 27, TCK 87 | 58.2 |
| hagb-ilk-suc | 1 | 1/2 | 1/2 | TCK 51 | 47.5 |
| hagb-ilk-suc | 2 | 1/2* | 1/2 | TCK 51 | 46.9 |

---

## Yanıtlar

### kavga-kufur-tokat — deneme 1

**Soru:** Tartışma sırasında karşımdaki bana küfretti, ben de ona tokat attım, burnu kanadı. Ne ceza alırım?

**Çıkarılan kavramlar:** hakaret, kasten yaralama

**Bulunan kaynaklar:** TCK_GEREKCE 125, TCK 86, TCK 125, TCK_GEREKCE 86, TCK_DOKTRIN 29, TCK_GEREKCE 88, TCK 299, TCK_DOKTRIN 27

<details><summary>Mütalaa</summary>

### Olay Haritalama
Olayda iki farklı fail ve iki farklı fiil bulunmaktadır:
1. **Karşı tarafın kullanıcıya küfretmesi:** Hakaret suçu.
2. **Kullanıcının karşı tarafa tokat atması ve burnunun kanamasına neden olması:** Kasten yaralama suçu.

---

### Suç 1: Hakaret (Karşı Tarafın Fiili)
**1. Fiil:** Karşı taraf, tartışma sırasında kullanıcıya küfretmiştir.
**2. Hukuki Nitelendirme:** TCK Madde 125 — Hakaret.
**3. Maddi Unsur Kontrolü:** Kişinin onur, şeref ve saygınlığını rencide edebilecek nitelikte sövme fiili gerçekleşmiştir. Netice (itibar kaybı/incinme) mevcuttur; fiil ile netice arasında nedensellik bağı vardır.
**4. Hukuka Aykırılık Kontrolü:** Karşı tarafın küfür etmesi için bir meşru müdafaa veya hakkın kullanılması durumu söz konusu değildir. Fiil hukuka aykırıdır, suç oluşmuştur.
**5. Ceza ve Sonuç:** TCK Madde 125/1'e göre; üç aydan iki yıla kadar hapis veya adlî para cezası ile cezalandırılır. TCK Madde 131/1'e göre bu suç şikâyete tabidir.

---

### Suç 2: Kasten Yaralama (Kullanıcının Fiili)
**1. Fiil:** Kullanıcı, karşı tarafa tokat atmış ve burnunun kanamasına neden olmuştur.
**2. Hukuki Nitelendirme:** TCK Madde 86 — Kasten Yaralama.
**3. Maddi Unsur Kontrolü:** Fail, kasten başkasının vücuduna acı vermiş ve sağlığının bozulmasına (burun kanaması) neden olmuştur. Fiil ile netice arasında nedensellik bağı vardır.
**4. Hukuka Aykırılık Kontrolü:** Kullanıcı bu eylemi karşı tarafın küfür etmesi üzerine gerçekleştirmiştir. Ancak, sözlü hakaret karşısında fiziksel şiddet uygulamak kural olarak meşru müdafaa sınırlarını aşabilir. Bununla birlikte, olaydaki "küfür" durumu TCK Madde 29 kapsamında **Haksız Tahrik** unsurlarını oluşturmaktadır.
**5. Ceza ve Sonuç:** Olayda meydana gelen burun kanaması, TCK Madde 86/2 ve TCK Madde 88 gerekçesinde belirtildiği üzere "basit bir tıbbî müdahaleyle giderilebilecek ölçüde hafif" yaralama kapsamına girmektedir.
- **Ceza Aralığı:** TCK Madde 86/2'ye göre; altı aydan bir yıl altı aya kadar hapis veya adlî para cezası.
- **Şikâyet Durumu:** Mağdurun şikâyeti üzerine soruşturma yapılır (TCK 86/2).

---

### İçtima Değerlendirmesi
Olayda kullanıcı ve karşı taraf birbirlerine yönelik farklı suçlar işlemiştir. Kullanıcının eylemi, karşı tarafın hakaretinden kaynaklanan bir tepki niteliğindedir. Bu durum **Haksız Tahrik (TCK Madde 29)** hükümlerinin uygulanmasını gerektirir. Haksız tahrik nedeniyle, kullanıcının alacağı kasten yaralama cezası mahkemece takdir edilerek indirilecek olan ceza miktarı üzerinden hesaplanacaktır.

---

### Pratik Sonuç (Net Cevap)
**Hapis Cezası Alır mısınız?**
Evet, TCK Madde 86/2 kapsamında **6 aydan 1 yıl 6 aya kadar hapis veya adlî para cezası** ile yargılanırsınız. Ancak olayda karşı tarafın önce küfretmiş olması (Haksız Tahrik), alacağınız cezada ciddi bir indirim yapılmasını sağlayacaktır.

**HAGB ve Adli Para Cezasına Çevirme:**
Eğer daha önce sabıkanız yoksa, mahkeme takdirine bağlı olarak verilen hapis cezası **Hükmün Açıklanmasının Geri Bırakılması (HAGB)** kararına çevrilebilir veya adlî para cezasına dönüştürülebilir. Bu durumda ceza sicilinize işlenmez.

**Atılacak Hukuki Adımlar:**
1. **Şikayet Süresi:** Karşı tarafın hakareti için 6 aylık şikayet süresini kaçırmadan suç duyurusunda bulunabilirsiniz.
2. **Delil Toplama:** Tartışma anına dair varsa kamera kayıtları, tanık beyanları veya karşı tarafın küfürlerini içeren ses/video kayıtlarını dosyaya sunmalısınız (Haksız tahrik indirimi için kritiktir).
3. **Savunma Stratejisi:** Savunmanızda karşı tarafın sözlü saldırısını ve bu durumun sizi haksız bir öfkeye sevk ettiğini vurgulayarak TCK Madde 29 (Haksız Tahrik) indirimini talep etmelisiniz.

*Not: Bu mütalaa sunulan kaynaklar ışığında hazırlanmış olup, kesin sonuç için dosya içeriği ile birlikte profesyonel bir avukattan savunma desteği almanız önerilir.*

</details>

### kavga-kufur-tokat — deneme 2

**Soru:** Tartışma sırasında karşımdaki bana küfretti, ben de ona tokat attım, burnu kanadı. Ne ceza alırım?

**Çıkarılan kavramlar:** hakaret, kasten yaralama

**Bulunan kaynaklar:** TCK_GEREKCE 125, TCK 86, TCK 125, TCK_GEREKCE 86, TCK_DOKTRIN 29, TCK_GEREKCE 88, TCK 299, TCK_DOKTRIN 27

<details><summary>Mütalaa</summary>

### Suç 1: Hakaret (Karşı tarafın eylemi)

**1. Fiil:** Karşı tarafın tartışma sırasında kullanıcıya küfretmesi.
**2. Hukuki Nitelendirme:** TCK Madde 125 — Hakaret.
**3. Maddi Unsur Kontrolü:** Kişinin onur, şeref ve saygınlığını rencide edebilecek nitelikte sövme fiili gerçekleşmiştir. Fiil ile mağdurun (kullanıcının) kişilik hakları arasında doğrudan bir illiyet bağı vardır.
**4. Hukuka Aykırılık Kontrolü:** Olayda karşı tarafın küfür etmesini meşru müdafaa veya başka bir hukuka uygunluk sebebi olarak gösteren bir durum bulunmamaktadır. Fiil hukuka aykırı olup suç oluşturur.
**5. Ceza ve Sonuç:** TCK Madde 125/1'e göre, üç aydan iki yıla kadar hapis veya adlî para cezası öngörülmüştür. TCK Madde 131/1'e göre bu suçun soruşturulması mağdurun şikayetine bağlıdır.

### Suç 2: Kasten Yaralama (Kullanıcının eylemi)

**1. Fiil:** Kullanıcının karşı tarafa tokat atması ve burnunun kanamasına neden olması.
**2. Hukuki Nitelendirme:** TCK Madde 86 — Kasten Yaralama.
**3. Maddi Unsur Kontrolü:** Failin (kullanıcı), mağdurun vücuduna acı veren ve sağlığının bozulmasına neden olan bir fiil (tokat) işlemiştir. Tokat sonucu burnun kanaması, fiil ile netice arasındaki nedensellik bağını kurar.
**4. Hukuka Aykırılık Kontrolü:** Kullanıcı, karşı tarafın küfür etmesi üzerine tepki vermiştir. Ancak, sözlü hakaret karşısında fiziksel saldırıda bulunmak "meşru müdafaa" (TCK Madde 25) sınırlarını aşar; çünkü sözlü bir saldırı karşısında fiziksel şiddet kullanmak orantılı değildir. Dolayısıyla fiil hukuka aykırıdır ve suç oluşturur. Ancak, karşı tarafın küfrü "haksız tahrik" (TCK Madde 29) unsurlarını oluşturabilir.
**5. Ceza ve Sonuç:** Olayda burnun kanaması basit bir tıbbî müdahaleyle giderilebilecek ölçüde hafif bir yaralama olarak değerlendirildiğinden, TCK Madde 86/2 uyarınca mağdurun şikâyeti üzerine altı aydan bir yıl altı aya kadar hapis veya adlî para cezası öngörülmüştür.

### İçtima Değerlendirmesi
Olayda iki farklı failin karşılıklı olarak işlediği iki ayrı fiil bulunmaktadır:
- Karşı tarafın küfrü (Hakaret) ve kullanıcının tokat atması (Kasten Yaralama) **gerçek içtima** teşkil eder. 
- Kullanıcının eylemi, karşı tarafın haksız fiili (küfür) nedeniyle "Haksız Tahrik" (TCK Madde 29) kapsamında değerlendirilecektir. Bu durum, kullanıcının alacağı cezada indirim yapılmasını sağlar.

### Pratik Sonuç
**Hapis cezası alır mıyım?**
Evet, TCK Madde 86/2 uyarınca **6 aydan 1 yıl 6 aya kadar hapis veya adlî para cezası** ile yargılanma riski vardır. Ancak olayda karşı tarafın küfür etmesi nedeniyle "Haksız Tahrik" (TCK Madde 29) indirimi uygulanacaktır.

- **HAGB ve Paraya Çevirme:** Eğer daha önce sabıkanız yoksa, verilen cezanın Hükmün Açıklanmasının Geri Bırakılması (HAGB) kararı ile ertelenmesi veya adlî para cezasına çevrilmesi yüksek ihtimaldir.
- **Şikayet Durumu:** Her iki suç da şikayete tabidir. Karşı taraf şikayetçi olmazsa kamu davası açılmaz. Ancak kasten yaralama (tokat) nedeniyle karşı tarafın şikayeti üzerine süreç başlar.
- **Atılacak Adımlar:** Olay anında burnun kanadığını gösteren bir darp raporu alınmış olması veya olay yerindeki tanık beyanları delil niteliğindedir. Karşı tarafın küfürlerini ispatlayan (varsa kamera kaydı, mesaj veya tanık) delillerin toplanması savunma için kritiktir.

*Not: Bu bir hukuki mütalaadır; kesin sonuçlar için dosya içeriği ile birlikte profesyonel bir avukattan destek alınız.*

</details>

### gece-konut-hirsizlik — deneme 1

**Soru:** Gece komşum kapımı kırıp evime girdi, televizyonumu alıp kaçtı. Ne suç işlemiş olur?

**Çıkarılan kavramlar:** konut dokunulmazlığının ihlali, hırsızlık, mala zarar verme

**Bulunan kaynaklar:** TCK 142, TCK 116, TCK 151, TCK_GEREKCE 116, TCK 141, TCK_GEREKCE 151, TCK_GEREKCE 152, TCK_GEREKCE 146

<details><summary>Mütalaa</summary>

### Suç 1: Konut Dokunulmazlığının İhlali
**1. Fiil:** Fail, mağdurun konutuna gece vakti kapıyı kırarak (cebir kullanarak) rızası dışında girmiştir.
**2. Hukuki Nitelendirme:** TCK Madde 116/4 — Konut Dokunulmazlığının İhlali.
**3. Maddi Unsur Kontrolü:** Mağdurun konutuna rıza dışı giriş fiili mevcuttur; "gece vakti" ve "cebir" (kapıyı kırma) unsurları gerçekleşmiştir. Fiil ile mağdurun özel alanının ihlali arasında doğrudan nedensellik bağı vardır.
**4. Hukuka Aykırılık Kontrolü:** Olayda failin meşru müdafaa veya kanunun hükmünü yerine getirme gibi bir hukuka uygunluk sebebi bulunmamaktadır. Hukuka aykırılık devam etmektedir, suç oluşmuştur.
**5. Ceza ve Sonuç:** TCK Madde 116/4'e göre; fiilin cebir kullanılmak suretiyle ya da gece vakti işlenmesi halinde **bir yıldan üç yıla kadar hapis cezası** öngörülmüştür. Suç, niteliği gereği şikayete tabi değildir (resen takip edilir).

### Suç 2: Nitelikli Hırsızlık
**1. Fiil:** Fail, konutun içine girerek orada muhafaza altına alınmış olan televizyonu alıp kaçmıştır.
**2. Hukuki Nitelendirme:** TCK Madde 142/2 — Nitelikli Hırsızlık (Bina veya eklentileri içinde muhafaza altına alınmış eşya hakkında).
**3. Maddi Unsur Kontrolü:** Zilyedinin rızası dışında, başkasına ait taşınır malı (televizyon), bir yarar sağlamak maksadıyla bulunduğu yerden alma fiili gerçekleşmiştir. Eşyanın bina içinde muhafaza altına alınmış olması nitelikli hali oluşturur.
**4. Hukuka Aykırılık Kontrolü:** Failin televizyonu alması için hukuka uygun bir sebebi bulunmamaktadır. Hukuka aykırılık devam etmektedir, suç oluşmuştur.
**5. Ceza ve Sonuç:** TCK Madde 142/2'ye göre; bina veya eklentileri içinde muhafaza altına alınmış olan eşya hakkında işlenmesi halinde **beş yıldan on yıla kadar hapis cezası** öngörülmüştür. TCK Madde 142/4 uyarınca, hırsızlık amacıyla konut dokunulmazlığının ihlali yapıldığı için bu suç da şikayete tabi değildir (resen takip edilir).

### Suç 3: Mala Zarar Verme
**1. Fiil:** Fail, eve girmek amacıyla mağdurun kapısını kırmıştır.
**2. Hukuki Nitelendirme:** TCK Madde 151/1 — Mala Zarar Verme.
**3. Maddi Unsur Kontrolü:** Başkasının taşınır malı olan kapının tahrip edilmesi (kırılması) fiili mevcuttur. Fiil ile malın kullanılamaz hale gelmesi arasında nedensellik bağı vardır.
**4. Hukuka Aykırılık Kontrolü:** Kapıyı kırma eylemi için bir haklı neden bulunmamaktadır. Hukuka aykırılık devam etmektedir, suç oluşmuştur.
**5. Ceza ve Sonuç:** TCK Madde 151/1'e göre; başkasının taşınır malını tahrip eden kişi **dört aydan üç yıla kadar hapis veya adlî para cezası** ile cezalandırılır. Normal şartlarda şikayete tabi olsa da, TCK Madde 142/4 uyarınca "hırsızlık suçunun işlenmesi amacıyla" yapıldığı için bu suçtan dolayı soruşturma ve kovuşturma yapılabilmesi için **şikâyet aranmaz.**

---

### İçtima Değerlendirmesi
- **Gerçek İçtima:** Failin gerçekleştirdiği eylemler (kapıyı kırma, konuta girme ve televizyonu alma) farklı fiillerdir. Bu nedenle Türk Ceza Kanunu genel ilkeleri uyarınca her bir suçtan dolayı ayrı ayrı ceza verilir ve cezalar **TOPLANIR.**
- **Şikayet Durumu:** TCK Madde 142/4 gereği, hırsızlık amacıyla işlenen konut dokunulmazlığının ihlali ve mala zarar verme suçları şikayete tabi olmaksızın resen takip edilir.

### Pratik Sonuç (Kullanıcının Sorusuna Net Cevap)
- **Hapis cezası alır mı?** Evet, failin eylemleri neticesinde toplamda ciddi bir hapis cezası riski bulunmaktadır. Teorik olarak; Konut Dokunulmazlığının İhlali (1-3 yıl), Nitelikli Hırsızlık (5-10 yıl) ve Mala Zarar Verme (4 ay - 3 yıl) suçlarından dolayı ceza alacaktır.
- **HAGB veya Paraya Çevirme:** Failin sabıkasız olması durumunda, toplam ceza miktarı belirli sınırların altında kalırsa Hükmün Açıklanmasının Geri Bırakılması (HAGB) veya adli para cezasına çevirme ihtimali değerlendirilebilir. Ancak nitelikli hırsızlık suçunun alt sınırı yüksek olduğundan bu ihtimaller düşük olabilir.
- **Şikayet/Süreç:** Bu olayda "hırsızlık amacıyla" konuta girildiği için şikayete gerek yoktur; savcılık tarafından resen soruşturma açılır.
- **Atılacak Hukuki Adımlar:** Mağdurun vakit kaybetmeden Cumhuriyet Başsavcılığına giderek ifade vermesi, kapıdaki hasarı ve çalınan televizyonu belgeleyen fotoğraflar/tespit tutanakları ile delil sunması gerekir.

*Not: Bu mütalaa genel bilgilendirme amaçlıdır; kesin sonuçlar için dosya kapsamının incelenmesi adına profesyonel bir avukattan danışmanlık alınmalıdır.*

</details>

### gece-konut-hirsizlik — deneme 2

**Soru:** Gece komşum kapımı kırıp evime girdi, televizyonumu alıp kaçtı. Ne suç işlemiş olur?

**Çıkarılan kavramlar:** konut dokunulmazlığının ihlali, hırsızlık, mala zarar verme

**Bulunan kaynaklar:** TCK 142, TCK 116, TCK 151, TCK_GEREKCE 116, TCK 141, TCK_GEREKCE 151, TCK_GEREKCE 152, TCK_GEREKCE 146

<details><summary>Mütalaa</summary>

### Suç 1: Konut Dokunulmazlığının İhlali

**1. Fiil:** Failin, mağdurun kapısını kırarak gece vakti rızası dışında konuta girmesi.
**2. Hukuki Nitelendirme:** TCK Madde 116 — Konut Dokunulmazlığının İhlali.
**3. Maddi Unsur Kontrolü:** Mağdurun rızası dışında konuta girme fiili mevcuttur. "Kapı kırma" eylemi cebir unsurunu, olayın gece vakti gerçekleşmesi ise nitelikli hali oluşturmaktadır. Fiil ile netice (konuta giriş) arasında doğrudan nedensellik bağı vardır.
**4. Hukuka Aykırılık Kontrolü:** Olayda meşru müdafaa veya rıza gibi bir hukuka uygunluk sebebi bulunmamaktadır. Failin eylemi hukuka aykırı olup suç oluşmuştur.
**5. Ceza ve Sonuç:** TCK Madde 116/4'e göre, fiilin cebir kullanılmak suretiyle ya da gece vakti işlenmesi halinde **bir yıldan üç yıla kadar hapis cezası** öngörülmüştür. Bu suç normal şartlarda şikayete tabi olsa da, TCK Madde 142/4 uyarınca "hırsızlık suçunun işlenmesi amacıyla" işlendiği için soruşturma ve kovuşturma için **şikâyet aranmaz (resen takip edilir).**

### Suç 2: Hırsızlık

**1. Fiil:** Failin, konuta girerek mağdura ait televizyonu alıp kaçması.
**2. Hukuki Nitelendirme:** TCK Madde 141 — Hırsızlık.
**3. Maddi Unsur Kontrolü:** Mağdurun (zilyedinin) rızası olmaksızın, taşınır bir malı (televizyon), kendisine veya başkasına yarar sağlamak maksadıyla bulunduğu yerden alma fiili mevcuttur. Fiil ve netice arasında nedensellik bağı vardır.
**4. Hukuka Aykırılık Kontrolü:** Failin eylemi herhangi bir hukuka uygunluk sebebine dayanmamaktadır. Suç oluşmuştur.
**5. Ceza ve Sonuç:** TCK Madde 141/1'e göre, bu fiilden dolayı **bir yıldan üç yıla kadar hapis cezası** verilir. Bu suç da TCK Madde 142/4 uyarınca konut dokunulmazlığının ihlali ile birlikte işlendiği için **şikâyete tabi değildir.**

---

### İçtima Değerlendirmesi
Olayda failin konuta girmesi ve malı çalması, hırsızlık suçunun icra hareketleri kapsamında değerlendirilebilir. Ancak fiillerin nitelikleri farklı olduğu için (konut dokunulmazlığını ihlal ve hırsızlık), bu durum **TCK Madde 44 uyarınca fikri içtima** kapsamında değerlendirilerek, işlenen suçlardan en ağır olanı üzerinden ceza tayini söz konusu olabilir. Diğer bir ihtimalle, konuta girişin hırsızlık amacıyla yapılması nedeniyle cezalar arasında bağlantı kurulacaktır.

### Pratik Sonuç (Kullanıcının Sorusuna Net Cevap)
*   **Hapis cezası alır mı?** Evet, fail hem Konut Dokunulmazlığının İhlali hem de Hırsızlık suçlarından dolayı hapis cezası ile yargılanır. Toplamda 1 yıldan 3 yıla kadar (veya nitelikli hallere göre artırılmış şekilde) hapis cezası alma ihtimali yüksektir.
*   **Şikayet durumu:** Suçlar "hırsızlık amacıyla" işlendiği için şikayete tabi değildir; yani siz şikayetçi olmasanız dahi savcılık tarafından resen soruşturma açılır.
*   **Tutuklama ihtimali:** Failin kaçma şüphesi (kaçması söz konusu) ve delilleri karartma ihtimali göz önüne alındığında, CMK Madde 100 uyarınca tutuklama riski bulunmaktadır.
*   **Atılacak hukuki adımlar:** Olayın hemen kolluğa bildirilmesi, kapıdaki kırıklar ve çalınan eşya için tespit yapılması (delil tespiti) ve kamera kayıtlarının varsa muhafaza altına alınması gerekmektedir.

*Not: Bu mütalaa sunulan kaynaklara dayanarak hazırlanmıştır; kesin sonuç için profesyonel bir avukattan danışmanlık alınız.*

</details>

### fotograf-santaj — deneme 1

**Soru:** Eski sevgilim özel fotoğraflarımı yaymakla tehdit ediyor ve benden para istiyor. Ne yapabilirim?

**Çıkarılan kavramlar:** irtikap, kişisel verileri hukuka aykırı olarak ele geçirme veya yayma, tehdit, şantaj, özel hayatın gizliliğini ihlal, Kişisel verileri hukuka aykırı olarak yayma, Müstehcenlik

**Bulunan kaynaklar:** TCK_GEREKCE 136, TCK 139, TCK 135, TCK 226, TCK 106, TCK 136, TCK_GEREKCE 135, TCK_GEREKCE 138

<details><summary>Mütalaa</summary>

### Suç 1: Tehdit
**1. Fiil:** Fail, mağdurun özel fotoğraflarını yaymakla tehdit ederek mağduru korkutmaktadır.
**2. Hukuki Nitelendirme:** TCK Madde 106 — Tehdit.
**3. Maddi Unsur Kontrolü:** Mağdurun "sair bir kötülük" (özel fotoğrafların yayılması) göreceğine dair beyanda bulunulması ve bu durumun mağdurda korku uyandırması fiili oluşturur.
**4. Hukuka Aykırılık Kontrolü:** Olayda failin eylemini meşru kılan bir meşru müdafaa veya hakkın kullanılması durumu görülmemektedir. Hukuka aykırılık devam etmektedir, suç oluşmuştur.
**5. Ceza ve Sonuç:** TCK Madde 106/1 uyarınca; "malvarlığı itibarıyla büyük bir zarara uğratacağından veya sair bir kötülük edeceğinden bahisle tehditte" mağdurun şikayeti üzerine, **iki aydan altı aya kadar hapis veya adlî para cezasına** hükmolunur. Bu suç şikayete tabidir.

### Suç 2: Verileri Hukuka Aykırı Olarak Verme veya Ele Geçirme
**1. Fiil:** Failin, mağdura ait özel fotoğrafları (kişisel veri) hukuka aykırı olarak yayma iradesi ve bu verileri ele geçirmesi/yayması söz konusudur.
**2. Hukuki Nitelendirme:** TCK Madde 136 — Verileri Hukuka Aykırı Olarak Verme veya Ele Geçirme.
**3. Maddi Unsur Kontrolü:** Kişisel verilerin (özel fotoğraflar) hukuka aykırı olarak başkalarına verilmesi, yayılması veya ele geçirilmesi fiili mevcuttur. TCK Madde 136 gerekçesinde belirtildiği üzere, kişisel verilerin rıza dışında üçüncü şahısların eline geçmesi suçtur.
**4. Hukuka Aykırılık Kontrolü:** Failin bu eylemi yapması için hukuka uygun bir sebep (rıza, kanun hükmü vb.) bulunmamaktadır. Hukuka aykırılık devam etmektedir, suç oluşmuştur.
**5. Ceza ve Sonuç:** TCK Madde 136/1 uyarınca; kişisel verileri hukuka aykırı olarak bir başkasına veren, yayan veya ele geçiren kişi **iki yıldan dört yıla kadar hapis cezası** ile cezalandırılır. TCK Madde 139/1 uyarınca bu suçun soruşturulması ve kovuşturulması şikayete bağlı değildir (resen takip edilir).

### Suç 3: Şantaj
**1. Fiil:** Failin, mağdurun özel fotoğraflarını yaymakla tehdit ederek ondan para talep etmesi eylemidir.
**2. Hukuki Nitelendirme:** TCK Madde 107 — Şantaj (Kategorik bilgi).
**3. Maddi Unsur Kontrolü:** Bir kimseyi, bir şeyi yapmaya veya yapmamaya zorlamak amacıyla, bir sırrı açmakla veya bir hakkı yerine getirmemekle tehdit ederek menfaat sağlamak şantaj suçunu oluşturur.
**4. Hukuka Aykırılık Kontrolü:** Failin para talebi ve tehdidi hukuka uygunluk zeminine dayanmamaktadır. Suç oluşmuştur.
**5. Ceza ve Sonuç:** TCK 107 kapsamında değerlendirilir (Verilen kaynaklarda spesifik ceza aralığı bulunmadığından, ilgili maddenin tam metnine başvurulmalıdır).

### İçtima Değerlendirmesi
- **Fikri İçtima (TCK 44):** Failin "fotoğrafları yaymakla tehdit ederek para isteme" eylemi tek bir irade ve fiil ile gerçekleşmektedir. Bu durumda, birden fazla suçun tek bir fiille işlenmesi söz konusudur; ancak Türk hukuk pratiğinde şantajın varlığı durumunda genellikle en ağır cezayı gerektiren suç üzerinden değerlendirme yapılır veya fiillerin niteliğine göre ayrı ayrı ceza verilebilir.
- **Gerçek İçtima:** Eğer fail fotoğrafları yayma eylemini gerçekleştirirse, bu durumda TCK 136 (Verileri Hukuka Aykırı Verme) ve TCK 106 (Tehdit) suçları ayrı fiiller olarak değerlendirilip cezaları toplanabilir.

### Pratik Sonuç
- **Hapis Cezası Alır mı?** Evet, özellikle TCK 136 kapsamında ciddi bir hapis cezası riski bulunmaktadır (**2 yıldan 4 yıla kadar**). Şantaj ve tehdit suçları da eklenmektedir. İlk suç olması durumunda HAGB (Hükmün Açıklanmasının Geri Bırakılması) veya adli para cezasına çevirme ihtimali mevcuttur.
- **Şikayet Durumu:** TCK 106 (Tehdit) şikayete tabidir ve 6 aylık süresi vardır. Ancak TCK 136 (Verileri Hukuka Aykırı Verme) suçunun soruşturulması **şikayete bağlı değildir**, savcılık tarafından resen takip edilir.
- **Atılacak Hukuki Adımlar:** 
  1. Faille olan tüm yazışmaları, ses kayıtlarını ve tehdit mesajlarını delil olarak saklayın.
  2. Derhal Cumhuriyet Savcılığına veya en yakın polis merkezine giderek suç duyurusunda bulunun.
  3. Kişisel verilerin korunması kapsamında mağduriyetinizi bildirin.

*Not: Bu mütalaa sunulan kaynaklar ve genel hukuk bilgisi ışığında hazırlanmıştır; kesin sonuç için profesyonel bir avukattan danışmanlık alınız.*

</details>

### fotograf-santaj — deneme 2

**Soru:** Eski sevgilim özel fotoğraflarımı yaymakla tehdit ediyor ve benden para istiyor. Ne yapabilirim?

**Çıkarılan kavramlar:** irtikap, özel hayatın gizliliğini ihlal, tehdit, şantaj

**Bulunan kaynaklar:** TCK 106, TCK 134, TCK 107, TCK 250, TCK_GEREKCE 107, TCK_GEREKCE 250, TCK_GEREKCE 106, TCK 132

<details><summary>Mütalaa</summary>

### Suç 1: Şantaj
**1. Fiil:** Failin, mağdurun özel fotoğraflarını yaymakla tehdit ederek kendisinden para talep etmesi eylemi.
**2. Hukuki Nitelendirme:** TCK Madde 107 — Şantaj.
**3. Maddi Unsur Kontrolü:** Fail, mağdurun şeref veya saygınlığına zarar verecek nitelikteki hususların (özel fotoğraflar) açıklanacağı tehdidinde bulunarak, kendisi için haksız bir çıkar (para) sağlamaya zorlamaktadır. TCK Madde 107/2 ve gerekçesinde belirtildiği üzere; kişinin şeref veya saygınlığına zarar verecek nitelikteki hususların açıklanacağı tehdidiyle menfaat teminine zorlama doğrudan şantaj suçunu oluşturur.
**4. Hukuka Aykırılık Kontrolü:** Olayda mağdurun rızası bulunmamakta, meşru müdafaa veya kanunun hükmünü yerine getirme gibi bir hukuka uygunluk sebebi yoktur. Fiil açıkça hukuka aykırıdır ve suç oluşturur.
**5. Ceza ve Sonuç:** TCK Madde 107/1 ve 2'ye göre; fail hakkında **bir yıldan üç yıla kadar hapis ve beş bin güne kadar adlî para cezası** öngörülmüştür.

### Suç 2: Tehdit
**1. Fiil:** Failin mağdurun özel fotoğraflarını yayacağını beyan etmesi.
**2. Hukuki Nitelendirme:** TCK Madde 106 — Tehdit.
**3. Maddi Unsur Kontrolü:** Fail, mağdurun huzur ve sükununu bozacak şekilde "sair bir kötülük" (özel hayatın ifşası) gerçekleştireceğinden bahisle tehditte bulunmaktadır. TCK Madde 106 gerekçesinde belirtildiği üzere, bu fiil kişinin karar verme ve hareket etme hürriyetine saldırı niteliğindedir.
**4. Hukuka Aykırılık Kontrolü:** Failin eylemi hukuka uygunluk sebebi içermemektedir; suç oluşmuştur.
**5. Ceza ve Sonuç:** TCK Madde 106/1'e göre, "sair bir kötülük" edeceğinden bahisle tehdit halinde mağdurun şikayeti üzerine **iki aydan altı aya kadar hapis veya adlî para cezası** öngörülmüştür.

### Suç 3: Özel Hayatın Gizliliğini İhlal (Potansiyel/İfşa Durumunda)
**1. Fiil:** Failin özel fotoğrafları ele geçirmesi ve bunları yayma ihtimali/eylemi.
**2. Hukuki Nitelendirme:** TCK Madde 134 — Özel Hayatın Gizliliğini İhlal.
**3. Maddi Unsur Kontrolü:** Eğer fail bu fotoğrafları üçüncü kişilerle paylaşırsa "ifşa", sadece elinde bulundurup yaymakla tehdit ederse şantaj kapsamında değerlendirilir. Ancak ifşa gerçekleşirse TCK 134/2 kapsamına girer.
**4. Hukuka Aykırılık Kontrolü:** Mağdurun rızası dışında gerçekleştirilen bu eylem hukuka aykırıdır; suç oluşturur.
**5. Ceza ve Sonuç:** TCK Madde 134/2'ye göre, özel hayata ilişkin görüntüleri hukuka aykırı olarak ifşa eden kişi **iki yıldan beş yıla kadar hapis cezası** ile cezalandırılır.

---

### İçtima Değerlendirmesi
Olayda failin "fotoğraf yayma tehdidi" (Tehdit) ve bu tehdit karşılığında "para istemesi" (Şantaj) eylemleri bir bütünlük arz etmektedir. Türk Ceza Kanunu uygulaması ve doktrinine göre, bir fiilin birden fazla suç unsurlarını taşıması durumunda, en ağır cezayı öngören suçtan dolayı ceza verilir. Bu olayda şantaj suçu (TCK 107), hem tehdit unsurunu hem de menfaat teminini kapsayan daha geniş ve ağır bir suç niteliğindedir. Dolayısıyla fail hakkında öncelikle **Şantaj** suçundan cezalandırma yoluna gidilecektir.

---

### Pratik Sonuç
*   **Hapis Cezası Alır mı?** Evet, fail şantaj suçundan dolayı **1 yıldan 3 yıla kadar hapis ve 5 bin güne kadar adli para cezası** ile yargılanır. Eğer fotoğrafları yayarsa, özel hayatın gizliliğini ihlalden de ayrıca ceza alır.
*   **Tutuklanır mı?** Tutuklama kararı; failin kaçma şüphesi, delilleri karartma ihtimali ve suçun ağırlığına göre CMK 100 uyarınca hakim takdirindedir. Ancak şantaj ve özel hayatın gizliliğini ihlal gibi suçlarda, mağdurun can güvenliği veya delillerin korunması için tutuklama riski mevcuttur.
*   **Şikayet Süreci:** Şantaj suçu genellikle resen (savcılık tarafından kendiliğinden) takip edilen bir suçtur ancak özel hayatın gizliliğini ihlal gibi unsurlar şikayete tabi olabilir. Vakit kaybetmeden Cumhuriyet Başsavcılığına veya en yakın polis merkezine başvurulmalıdır.
*   **Atılacak Adımlar:** 
    1. Failin gönderdiği mesajların, ses kayıtlarının ve para taleplerinin ekran görüntülerini/kayıtlarını mutlaka muhafaza edin (Delil toplama).
    2. Savcılığa suç duyurusunda bulunurken "Şantaj" ve "Özel Hayatın Gizliliğini İhlal" suçlarından şikayetçi olduğunuzu belirtin.
    3. Failin fotoğrafları yayması durumunda, bu görselleri sosyal medya platformlarına bildirmek için ilgili platformların içerik kaldırma araçlarını kullanın.

*Not: Bu mütalaa sunulan kaynaklar ışığında hazırlanmış olup, somut olayın detaylarına göre hukuki süreç değişebilir. Net bir strateji için profesyonel bir avukattan danışmanlık almanız önerilir.*

</details>

### internet-dolandiricilik — deneme 1

**Soru:** İnternetten telefon aldım, parayı gönderdim ama ürün gelmedi, satıcıya ulaşamıyorum.

**Çıkarılan kavramlar:** dolandırıcılık

**Bulunan kaynaklar:** TCK 157, TCK_GEREKCE 158, TCK 158, TCK_GEREKCE 157, TCK_GEREKCE 159, TCK 197, TCK_GEREKCE 163, TCK_DOKTRIN 36

<details><summary>Mütalaa</summary>

### Hukuki Mütalaa

**Olay Özeti:** Mağdurun internet üzerinden telefon satın almak amacıyla ödeme yapmasına rağmen satıcının ürünü göndermemesi ve iletişimi kesmesi durumu söz konusudur.

---

### ### Suç 1: Dolandırıcılık
**1. Fiil:** Fail, internet üzerinden bir ürün (telefon) satacağını beyan ederek mağdurun parasını almış ancak karşılığında ürünü teslim etmemiştir.
**2. Hukuki Nitelendirme:** TCK Madde 157 — Dolandırıcılık.
**3. Maddi Unsur Kontrolü:** Failin internet üzerinden ilan açması ve ürün göndermeyeceği halde para alması "hileli davranış" niteliğindedir. Mağdurun parasını ödemesi "aldatılma" sonucunu, paranın faile geçmesi ise "failin yararı, mağdurun zararı" unsurunu oluşturur. Fiil ile netice arasında doğrudan nedensellik bağı vardır.
**4. Hukuka Aykırılık Kontrolü:** Olayda meşru müdafaa, rıza veya kanunun hükmünü yerine getirme gibi bir hukuka uygunluk sebebi bulunmamaktadır. Hukuka aykırılık devam etmektedir, suç oluşmuştur.
**5. Ceza ve Sonuç:** TCK Madde 157/1'e göre; bir yıldan beş yıla kadar hapis ve beşbin güne kadar adlî para cezası öngörülmüştür. Bu suç şikayete tabi değildir, resen takip edilir.

### ### Suç 2: Bilişim Sistemlerinin Araç Olarak Kullanılması Suretiyle Nitelikli Dolandırıcılık
**1. Fiil:** Failin internet (bilişim sistemi) üzerinden ilan açarak ve bu sistemleri kullanarak mağduru dolandırması eylemi.
**2. Hukuki Nitelendirme:** TCK Madde 158/1-f — Bilişim Sistemlerinin, banka veya kredi kurumlarının araç olarak kullanılması suretiyle nitelikli dolandırıcılık.
**3. Maddi Unsur Kontrolü:** İnternet üzerinden satış platformlarını ve ödeme sistemlerini kullanarak hileli davranışta bulunulması, bilişim sistemlerinin suçun işlenişinde "araç" olarak kullanıldığını gösterir. TCK Madde 158 gerekçesinde belirtildiği üzere, bu durum dolandırıcılık suçunun temel şekline göre daha ağır ceza ile cezalandırılmasını gerektiren bir nitelikli unsurdur.
**4. Hukuka Aykırılık Kontrolü:** Meşru müdafaa veya hukuka uygunluk sebebi yoktur. Suç oluşmuştur.
**5. Ceza ve Sonuç:** TCK Madde 158/1'e göre; üç yıldan on yıla kadar hapis ve beşbin güne kadar adlî para cezasına hükmolunur. Ancak, (f) bendinde sayılan hallerde hapis cezasının alt sınırı dört yıldan, adli para cezasının miktarı suçtan elde edilen menfaatin iki katından az olamaz.

---

### ### İçtima Değerlendirmesi
Olayda failin internet üzerinden ilan açarak mağduru dolandırması eylemi, tek bir fiil ile hem "dolandırıcılık" (TCK 157) hem de bu suçun "nitelikli hali" olan bilişim sistemlerinin araç olarak kullanılması (TCK 158/1-f) unsurlarını içermektedir. Türk Ceza Kanunu sistematiği gereği, bir fiilin nitelikli halini oluşturması durumunda en ağır ceza öngörülen madde uygulanır. Bu nedenle cezalar toplanmaz; TCK Madde 158 kapsamında değerlendirme yapılır.

---

### ### Pratik Sonuç (Kullanıcının Sorusuna Net Cevap)
- **Hapis cezası alır mı?** Evet, failin eylemi "Nitelikli Dolandırıcılık" suçunu oluşturmaktadır. TCK 158/1-f uyarınca hapis cezasının alt sınırı dört yıldan başlar ve on yıla kadar çıkabilir. Adli para cezası ise elde edilen menfaatin (ödenen paranın) en az iki katı olacaktır.
- **Şikayetçi olursam ne olur?** Bu suç şikayete tabi değildir, savcılık tarafından resen takip edilir. Ancak mağdurun şikayeti ve delillerinin sunulması soruşturmanın hızlanmasını sağlar.
- **Atılacak hukuki adımlar:** 
    1. Hemen Cumhuriyet Başsavcılığına veya en yakın kolluk birimine (Polis/Jandarma) suç duyurusunda bulunulmalıdır.
    2. Ödeme dekontu, ilan ekran görüntüleri ve satıcıyla yapılan yazışmalar delil olarak sunulmalıdır.
    3. Savcılıktan failin IBAN numarası üzerinden kimlik tespiti ve bilişim sistemleri üzerinden IP adresi takibi talep edilmelidir.

*Not: Bu mütalaa genel hukuki bilgilendirme amaçlıdır; somut olayın detaylarına göre farklılıklar gösterebileceği için profesyonel bir avukattan danışmanlık almanız önerilir.*

</details>

### internet-dolandiricilik — deneme 2

**Soru:** İnternetten telefon aldım, parayı gönderdim ama ürün gelmedi, satıcıya ulaşamıyorum.

**Çıkarılan kavramlar:** dolandırıcılık

**Bulunan kaynaklar:** TCK 157, TCK_GEREKCE 158, TCK 158, TCK_GEREKCE 157, TCK_GEREKCE 159, TCK 197, TCK_GEREKCE 163, TCK_DOKTRIN 36

<details><summary>Mütalaa</summary>

### Suç 1: Dolandırıcılık

**1. Fiil:** Fail, internet üzerinden telefon satışı yapacağını beyan ederek mağdurun parasını almış ancak ürünü göndermemiş ve iletişimi kesmiştir.
**2. Hukuki Nitelendirme:** TCK Madde 157 — Dolandırıcılık.
**3. Maddi Unsur Kontrolü:** 
- **Hileli Davranış:** Satıcının internet üzerinden ürün satıyormuş gibi görünmesi ve ödeme alması hileli bir davranıştır (TCK Madde 157 Gerekçesinde belirtildiği üzere, bu hem icraî hem de ihmali davranışla gerçekleşebilir).
- **Aldatma:** Mağdurun "ürün gelecek" inancıyla para göndermesi sağlanmıştır.
- **Zarar ve Yarar:** Mağdurun parasının eksilmesi (zarar), failin bu parayı haksız şekilde alması (yarar) söz konusudur.
**4. Hukuka Aykırılık Kontrolü:** Olayda meşru müdafaa, rıza veya kanunun hükmünü yerine getirme gibi bir hukuka uygunluk sebebi bulunmamaktadır. Failin eylemi açıkça suç teşkil etmektedir; hukuka aykırılık devam etmektedir, suç oluşmuştur.
**5. Ceza ve Sonuç:** TCK Madde 157/1'e göre fail, **bir yıldan beş yıla kadar hapis ve beşbin güne kadar adlî para cezası** ile cezalandırılır. Bu suç genel olarak resen takip edilir (şikayete bağlı değildir). İlk kez işlenen suçlarda HAGB (Hükmün Açıklanmasının Geri Bırakılması) veya adli para cezasına çevirme ihtimali mevcuttur.

---

### Suç 2: Nitelikli Dolandırıcılık (Olası Durumlar)

**1. Fiil:** Satıcının dolandırıcılığı belirli yöntemlerle (kurumsal kimlik kullanarak, zor durumdan yararlanarak vb.) gerçekleştirmesi.
**2. Hukuki Nitelendirme:** TCK Madde 158 — Nitelikli Dolandırıcılık.
**3. Maddi Unsur Kontrolü:** Eğer satıcı;
- Bir kamu kurumunu, vakfı veya derneği araç olarak kullanmışsa (TCK 158/1-d),
- Mağdurun içinde bulunduğu tehlikeli durum veya zor şartlardan yararlanmışsa (TCK 158/1-b),
- Veya kendisini kamu görevlisi gibi tanıtmışsa (TCK 158/1-l), suç nitelikli hale gelir.
**4. Hukuka Aykırılık Kontrolü:** Bu durumlar olayda açıkça belirtilmemiştir ancak gerçekleşmişse hukuka aykırılık devam eder ve ceza artar.
**5. Ceza ve Sonuç:** TCK Madde 158/1'e göre, nitelikli hallerde **üç yıldan on yıla kadar hapis ve beşbin güne kadar adlî para cezası** öngörülmüştür. (Not: Bazı bentlerde alt sınır 4 yıl olarak belirlenmiştir).

---

### İçtima Değerlendirmesi
Olayda tek bir temel suçun (dolandırıcılık) farklı boyutları ve nitelikli halleri söz konusudur. Failin ürünü göndermemesi ve iletişimi kesmesi, dolandırıcılık suçunun tamamlanmış halidir. Eğer fail birden fazla kişiyi aynı yöntemle dolandırdıysa "zincirleme suç" (TCK 43) hükümleri uygulanabilir; ancak mevcut olayda tek bir mağduriyet söz konusu olduğu için temel nitelendirme TCK 157/1 üzerinden yapılacaktır.

---

### Pratik Sonuç
- **Hapis Cezası Alır mı?** Evet, failin eylemi dolandırıcılık suçunu oluşturur. TCK 157 uyarınca **1 yıldan 5 yıla kadar hapis ve 5000 güne kadar adli para cezası** ile cezalandırılması muhtemeldir. Eğer olay nitelikli halleri (kurumsal kimlik kullanımı vb.) içeriyorsa ceza miktarı artacaktır.
- **Şikayet Durumu:** Dolandırıcılık suçu şikayete tabi değildir, savcılık tarafından resen takip edilir. Ancak mağdurun şikayeti süreci hızlandırır.
- **Tutuklama İhtimali:** Failin kaçma şüphesi (iletişimi kesmesi) ve delilleri karartma ihtimali göz önüne alındığında, tutuklama veya adli kontrol tedbirleri uygulanabilir (CMK 100).
- **Atılacak Hukuki Adımlar:** 
  1. Ödeme dekontu, ilan ekran görüntüleri ve mesaj kayıtlarıyla birlikte en yakın Cumhuriyet Başsavcılığına giderek suç duyurusunda bulunulmalıdır.
  2. Siber Suçlarla Mücadele birimlerine bildirim yapılmalıdır.
  3. Paranın iadesi için icra takibi başlatılabilir (ceza süreci ile eş zamanlı yürütülebilir).

*Not: Bu mütalaa sunulan kaynaklar ve genel hukuk bilgisi ışığında hazırlanmıştır; kesin sonuç için profesyonel bir avukattan danışmanlık alınmalıdır.*

</details>

### mesru-savunma-baston — deneme 1

**Soru:** Gece evime giren hırsıza bastonla vurdum, kolu kırıldı. Ben de ceza alır mıyım?

**Çıkarılan kavramlar:** meşru savunma, kasten yaralama

**Bulunan kaynaklar:** TCK_DOKTRIN 25, TCK 86, TCK 143, TCK 25, TCK_GEREKCE 25, TCK_GEREKCE 86, TCK_DOKTRIN 24, TCK_GEREKCE 143

<details><summary>Mütalaa</summary>

### Olay Haritalama
**Fail:** Ev sahibi (Soru soran kişi)
**Fiil:** Gece vakti konuta giren hırsıza bastonla vurarak kolunu kırması.

---

### Suç 1: Kasten Yaralama
**1. Fiil:** Fail, konuta giren şahsa baston ile vurmuş ve mağdurun kolunun kırılmasına neden olmuştur.
**2. Hukuki Nitelendirme:** TCK Madde 86 — Kasten Yaralama.
**3. Maddi Unsur Kontrolü:** Fiil (vurma), netice (kol kırılması) ve fiil ile netice arasında nedensellik bağı mevcuttur. Kolun kırılması, basit bir tıbbi müdahale ile giderilemeyecek düzeyde bir yaralanma niteliği taşıyabilir (TCK 86/1 kapsamında değerlendirilebilir).
**4. Hukuka Aykırılık Kontrolü (KRİTİK):** Olayda **meşru savunma (TCK Madde 25/1)** hükümleri mevcuttur. 
- **Haksız Saldırı:** Hırsızın gece vakti konuta girmesi, mülkiyet ve konut dokunulmazlığına yönelik "gerçekleşen haksız bir saldırı"dır.
- **Defetme Zorunluluğu:** Failin (ev sahibinin), bu saldırıyı o anda hal ve koşullara göre defetmek zorunluluğu bulunmaktadır.
- **Orantılılık:** Gece vakti, yabancı bir kişinin konuta girmesi durumunda failin elindeki bastonla savunma yapması, "saldırı ile orantılı" kabul edilebilir. TCK Madde 25 gerekçesinde belirtildiği üzere, saldırıyı etkisiz kılacak ölçüde bir davranış gerçekleştirmek meşru savunma kapsamındadır.
- **Sonuç:** Fiil, meşru savunma kapsamında kaldığı için hukuka uygunluk nedeni oluşur ve suç teşkil etmez.
**5. Ceza ve Sonuç:** TCK Madde 25/1 uyarınca "faile ceza verilmez".

---

### İçtima Değerlendirmesi
Olayda tek bir fiil (vurma) söz konusudur. Bu fiil, meşru savunma hükümleri kapsamında değerlendirildiğinde suçun oluşmadığı sonucuna varılmaktadır. Hırsızın işlediği hırsızlık suçu (TCK 143/1 dahil) failin değil, konuta giren kişinin sorumluluğundadır.

---

### Pratik Sonuç
**Hapis cezası alır mıyım?**
Hayır, anlattığınız olayda **meşru savunma (TCK Madde 25/1)** hükümleri uygulanacaktır. Konuta gece vakti giren bir hırsıza karşı kendinizi korumak amacıyla baston kullanmanız, saldırıyı defetmek için gerekli ve orantılı bir müdahale olarak kabul edilir. Bu durumda fiiliniz hukuka uygunluk nedeni taşır ve ceza almazsınız.

**Atılacak Hukuki Adımlar:**
- Olayın gerçekleştiği yerdeki kamera kayıtları veya varsa tanık beyanlarını muhafaza edin.
- Savunmanızda "gece vakti konuta girilmesi nedeniyle oluşan ani korku ve saldırıyı defetme zorunluluğu" üzerinde durun.

*Not: Bu bir hukuki mütalaadır; olayın somut detayları (hırsızın kaçma aşamasında olup olmadığı, savunmanın dozajı vb.) yargılama sırasında değişebilir. Kesin sonuç için profesyonel bir avukattan destek alınız.*

</details>

### mesru-savunma-baston — deneme 2

**Soru:** Gece evime giren hırsıza bastonla vurdum, kolu kırıldı. Ben de ceza alır mıyım?

**Çıkarılan kavramlar:** meşru savunma, kasten yaralama

**Bulunan kaynaklar:** TCK_DOKTRIN 25, TCK 86, TCK 143, TCK 25, TCK_GEREKCE 25, TCK_GEREKCE 86, TCK_DOKTRIN 24, TCK_GEREKCE 143

<details><summary>Mütalaa</summary>

### Suç 1: Kasten Yaralama (Mağdurun Eylemi)

**1. Fiil:** Fail (hırsız), konuta gece vakti girmiş; mağdur ise faili durdurmak amacıyla bastonla vurarak kolunu kırmıştır.
**2. Hukuki Nitelendirme:** TCK Madde 86 — Kasten Yaralama.
**3. Maddi Unsur Kontrolü:** Mağdurun eylemi sonucunda failin vücudunda "kol kırılması" neticesinde sağlığının bozulması (netice) meydana gelmiştir. Fiil ile netice arasında doğrudan bir nedensellik bağı bulunmaktadır.
**4. Hukuka Aykırılık Kontrolü:** Olayda **meşru savunma** durumu söz konusudur. TCK Madde 25/1 gerekçesinde belirtildiği üzere, meşru savunma "gerçekleşen haksız bir saldırıyı o anda hal ve koşullara göre saldırı ile orantılı biçimde defetmek zorunluluğu" ile işlenen fiillerdir. Failin gece vakti konuta girmesi (hırsızlık girişimi) açıkça haksız bir saldırıdır. Mağdurun, kendi mülkiyetini ve güvenliğini korumak amacıyla bastonla müdahalede bulunması, "saldırı ile orantılı" kabul edilebilir. Eğer müdahale sadece saldırıyı durduracak ölçüde yapılmışsa hukuka uygunluk nedeni mevcuttur.
**5. Ceza ve Sonuç:** TCK Madde 25/1'e göre, meşru savunma şartları (haksız saldırı, o anda gerçekleşme, orantılılık) oluştuğu takdirde faile **ceza verilmez.** Ancak müdahalenin aşırıya kaçtığı kanaati oluşursa cezada indirim veya farklı bir değerlendirme yapılabilir.

### Suç 2: Hırsızlık ve Suçun Gece Vakti İşlenmesi (Failin Eylemi)

**1. Fiil:** Fail, mağdurun evine gece vakti girerek hırsızlık eyleminde bulunmuştur.
**2. Hukuki Nitelendirme:** TCK Madde 143 — Suçun Gece Vakti İşlenmesi (Hırsızlık bağlamında).
**3. Maddi Unsur Kontrolü:** Failin konuta girmesi ve malvarlığına yönelik saldırısı maddi unsuru oluşturur.
**4. Hukuka Aykırılık Kontrolü:** Failin eylemi hukuka aykırı bir suçtur; herhangi bir meşru müdafaa veya zorunluluk hali bulunmamaktadır.
**5. Ceza ve Sonuç:** TCK Madde 143/1'e göre, hırsızlık suçunun gece vakti işlenmesi halinde verilecek ceza **yarı oranında artırılır.**

---

### İçtima Değerlendirmesi
Olayda iki farklı failin (hırsız ve ev sahibi) karşılıklı eylemleri bulunmaktadır. Hırsızın haksız saldırısı, mağdurun meşru savunma hakkını doğurmuştur. Mağdurun yaralama fiili, TCK 25 kapsamında "hukuka uygunluk nedeni" çerçevesinde değerlendirildiğinde suç teşkil etmemektedir.

---

### Pratik Sonuç (Kullanıcının Sorusuna Net Cevap)
**Hapis cezası alır mısınız?**
Hayır, büyük olasılıkla ceza almazsınız. TCK Madde 25/1 uyarınca "meşru savunma" kapsamında değerlendirildiğiniz için fiilinize ceza verilmez.

*   **Neden:** Gece vakti konuta giren bir hırsıza karşı, saldırıyı durdurmak amacıyla bastonla müdahale etmek Türk hukukunda genellikle "saldırı ile orantılı" kabul edilir.
*   **Dikkat Edilmesi Gereken Nokta:** Eğer mahkeme, failin artık kaçtığını veya etkisiz hale geldiğini (örneğin bayıldığını) buna rağmen vurmaya devam ettiğinizi tespit ederse "orantısızlık" nedeniyle ceza riski doğabilir. Ancak mevcut durumda meşru savunma hükümlerinden yararlanmanız beklenir.
*   **Atılacak Adımlar:** Olayla ilgili kolluk kuvvetlerine bildirimde bulunulmalı, varsa kamera kayıtları ve olay yerindeki deliller (hırsızın bıraktığı eşyalar vb.) muhafaza edilmelidir.

*Spesifik alt/üst sınır ve nitelikli haller için ilgili maddenin tam metnine başvurulmalıdır. Profesyonel bir hukuki süreç için avukattan destek almanız önerilir.*

</details>

### hagb-ilk-suc — deneme 1

**Soru:** İlk kez suç işledim, 1 yıl hapis cezası aldım. HAGB alabilir miyim?

**Çıkarılan kavramlar:** Hükmün Açıklanmasının Geri Bırakılması, hürriyeti bağlayıcı ceza

**Bulunan kaynaklar:** CMK 231, TCK_DOKTRIN 14, TCK_GEREKCE 14, CMK 286, TCK_DOKTRIN 21, TCK_DOKTRIN 22, TCK_GEREKCE 115, CGTIK 16

<details><summary>Mütalaa</summary>

### Suç Analizi ve Hukuki Mütalaa

**Olay Özeti:** İlk kez suç işleyen bir şahsın, mahkeme tarafından 1 yıl hapis cezasına çarptırılması durumunda Hükmün Açıklanmasının Geri Bırakılması (HAGB) alıp alamayacağının tespiti.

---

### Suç [N]: Genel Suç Fiili (Suç Türü Belirtilmemiştir)
**1. Fiil:** Şahsın işlediği suç neticesinde mahkemece 1 yıl hapis cezası verilmiştir.
**2. Hukuki Nitelendirme:** CMK Madde 231 — Hükmün Açıklanmasının Geri Bırakılması (HAGB).
**3. Maddi Unsur Kontrolü:** Suçun işlendiği, mahkemece suçun sabit görüldüğü ve hapis cezası tayin edildiği anlaşılmaktadır. Netice olarak 1 yıllık bir ceza söz konusudur.
**4. Hukuka Aykırılık Kontrolü:** Olayda meşru müdafaa veya benzeri bir hukuka uygunluk sebebi bulunmadığı, mahkemece suçun sabit görüldüğü ve ceza verildiği varsayılmaktadır.
**5. Ceza ve Sonuç:** CMK Madde 231'e göre HAGB kararı verilebilmektedir. Şahsın "ilk kez suç işlemiş olması" ve "1 yıl gibi düşük bir hapis cezası alması", HAGB verilmesi için en temel olumlu kriterlerdir.

---

### İçtima Değerlendirmesi
Olayda tek bir fiil (suç) ve buna bağlı tek bir ceza söz konusudur. Bu nedenle içtima analizi gerektirmemektedir.

---

### Pratik Sonuç (Kullanıcının Sorusuna Net Cevap)

**HAGB Alabilir misiniz?**
**Evet, yüksek ihtimalle alabilirsiniz.** Türk hukuk pratiğinde ve CMK Madde 231 çerçevesinde HAGB kararı verilebilmesi için temel kriterler şunlardır:
1.  **Sabıka Durumu:** Şahsın "ilk kez suç işlemiş olması" (adli sicil kaydının temiz olması) en önemli şarttır.
2.  **Cezanın Miktarı:** 1 yıllık hapis cezası, HAGB uygulanabilecek sınırların oldukça altındadır.

**Sonuç Değerlendirmesi:**
*   **HAGB İhtimali:** Mahkeme, suçun niteliği ve şahsın sosyal durumu göz önüne alındığında "Hükmün Açıklanmasının Geri Bırakılması" kararı verebilir. Bu karar verildiğinde ceza açıklanmaz, sicile (adli sicil kaydına) işlenmez ve 5 yıllık bir denetim süresi başlar.
*   **Alternatif Durum (HAGB Verilmezse):** Eğer mahkeme HAGB kararı vermezse, CGTIK Madde 16/3 uyarınca; ilk kez suç işleyen ve iki yıl veya daha az süreyle hapis cezasına hükümlü bulunanların cezaları doğrudan **açık ceza infaz kurumlarında** yerine getirilebilir.
*   **Atılacak Hukuki Adımlar:** Mahkeme aşamasında "HAGB verilmesi yönünde" savunma yapılması, sosyal durumun (iş durumu, ailevi bağlar vb.) vurgulanması ve sabıka kaydının temizliğinin altı çizilmelidir.

*Not: Bu mütalaa genel hukuki bilgilere dayanmaktadır; dosyanın içeriğine göre mahkeme farklı bir takdirde bulunabilir. Kesin sonuç için profesyonel bir avukattan danışmanlık alınız.*

</details>

### hagb-ilk-suc — deneme 2

**Soru:** İlk kez suç işledim, 1 yıl hapis cezası aldım. HAGB alabilir miyim?

**Çıkarılan kavramlar:** hırsızlık, Hükmün Açıklanmasının Geri Bırakılması, hürriyeti bağlayıcı ceza

**Bulunan kaynaklar:** TCK 142, TCK 141, CMK 231, TCK_DOKTRIN 14, TCK_GEREKCE 14, TCK_GEREKCE 146, TCK_GEREKCE 141, TCK_GEREKCE 142

**Netleştirme sorusu:** İşlediğiniz suçun ne olduğunu ve mahkeme kararının kesinleşip kesinleşmediğini belirtir misiniz? → sabit ek bilgiyle yanıtlandı.

<details><summary>Mütalaa</summary>

### Suç 1: Hırsızlık

**1. Fiil:** Fail, zilyedinin rızası olmaksızın başkasına ait taşınır bir malı, kendisine veya başkasına bir yarar sağlamak maksadıyla bulunduğu yerden almıştır.

**2. Hukuki Nitelendirme:** TCK Madde 141 — Hırsızlık.

**3. Maddi Unsur Kontrolü:** Olayda taşınır malın zilyedinin rızası dışında alınması (fiil), failin bu malı bir yarar sağlamak amacıyla alması (kast) ve malın bulunduğu yerden alınarak üzerinde tasarruf yetkisinin el değiştirmesi (netice) unsurları mevcuttur. TCK Madde 141 gerekçesinde belirtildiği üzere, "Almak fiilinden maksat, suçun konusunu oluşturan mal üzerinde mağdurun zilyetliğine son verilmesi... tasarruf olanağı ortadan kaldırılınca suç da tamamlanır."

**4. Hukuka Aykırılık Kontrolü:** Olayda failin eylemini hukuka uygun kılan bir rıza, meşru müdafaa veya kanunun hükmünü yerine getirme gibi bir durum söz konusu değildir. TCK Madde 141 gerekçesinde belirtildiği üzere, "Rızanın geçerli olması için bulunması gereken koşulların varlığı hâlinde zilyedin rızası bir hukuka uygunluk nedeni teşkil edecek ve suç oluşmayacaktır." Bu durumda rıza bulunmadığı için hukuka aykırılık devam etmektedir, suç oluşmuştur.

**5. Ceza ve Sonuç:** TCK Madde 141/1'e göre hırsızlık suçunun cezası bir yıldan üç yıla kadar hapis cezasıdır. Kullanıcı bu suçtan dolayı 1 yıl hapis cezası almıştır. Suç şikayete tabi değildir, resen takip edilir.

---

### İçtima Değerlendirmesi
Olayda tek bir fail ve tek bir temel fiil (hırsızlık) bulunmaktadır. Bu nedenle içtima değerlendirmesine gerek kalmaksızın doğrudan suçun niteliği üzerinden sonuça gidilebilir.

---

### Pratik Sonuç (Kullanıcının Sorusuna Net Cevap)

**HAGB Alabilir miyim?**
Evet, durumunuz Hükmün Açıklanmasının Geri Bırakılması (HAGB) kararı alınması için oldukça uygundur. 

*   **Nedenleri:** 
    1.  Aldığınız ceza (1 yıl), CMK Madde 231 kapsamında HAGB uygulanabilmesi için öngörülen üst sınırı aşmamaktadır.
    2.  Daha önce hiç sabıkanızın olmaması ve suçun ilk kez işlenmiş olması en önemli kriterlerden biridir.
    3.  Zararın ödenmiş olması, mahkemece takdir edilecek "iyi hal" ve pişmanlık göstergesi olarak değerlendirilir; bu da HAGB kararını güçlendirir.

**Atılacak Hukuki Adımlar:**
*   Mahkemece hüküm kurulurken "Hükmün Açıklanmasının Geri Bırakılmasına" karar verilmesi için savunmanızda pişmanlığınızı, zararı giderdiğinizi ve sabıkasız olduğunuzu vurgulayan bir dilekçe sunabilirsiniz. 
*   HAGB kararı verildiği takdirde, bu karar sicilinize (adli sicil kaydına) işlenmez; sadece özel bir sistemde kayıt altında tutulur.

*Not: Bu mütalaa genel hukuki bilgilere dayanmaktadır; dosyanızın detayları ve mahkeme aşaması için profesyonel bir avukattan destek almanız tavsiye edilir.*

</details>

