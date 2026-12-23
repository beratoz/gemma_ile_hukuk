# Danışma Testi — 30 soru (4 Aralık 2026)

**Amaç:** Sistemi, bir kişinin hukuk bürosuna danışırken soracağı gibi yazılmış 30 yeni soruyla denemek. Önceki ölçümler aynı 6 soruyla yapıldı ve adım 2–3'teki bazı düzeltmeler o sorulardaki eksikler görülerek yazıldı; bu test, iyileştirmelerin yeni sorulara genellenip genellenmediğinin asıl kontrolüdür.

- Sorular: [`eval/danisma_sorulari.json`](../danisma_sorulari.json) — 30 soru, 39 beklenen madde. Her sorunun `notlar` alanında beklenen fıkra, ceza aralığı, şikâyet durumu ve "tuzak" (sık yapılan yanlış) yazılı; hepsi `data/rag/` metinleriyle doğrulandı.
- Kurulum: `adim-4-mutalaa` (Gemma 4 12B `gemma-4-12b-it-qat`, 16384 bağlam, mütalaa sıcaklığı 0.1, düşünme açık), her soru **1 kez**.
- Sistem 2 soruda (çalıntı telefon, karşılıksız çek) önce netleştirme sorusu sordu; ikisi de bir avukatın soracağı türdendi. Bu sorulara danışanın ağzından sabit bir yanıt (`ek_bilgi`) yazılıp yeniden çalıştırıldı.
- Ham sonuç ve tüm yanıtlar: [`danisma30-12b.md`](danisma30-12b.md), [`danisma30-12b.json`](danisma30-12b.json).
- Çalıştırma: `python eval/embedding_karsilastirma.py calistir --etiket danisma30-12b --tekrar 1 --sorular eval/danisma_sorulari.json`

## Özet

| | 6 soru × 2 (adım 4) | **30 danışma sorusu** |
|---|---:|---:|
| Kaynak kapsaması | 40/40 = %100 | 32/39 = **%82** |
| Yanıtta atıf | 38/40 = %95 | 30/39 = **%77** |
| Ortalama süre | 66,6 sn | 58,0 sn |
| Otomatik kontrol uyarısı | 0 | 4 (dördü de yanlış alarm) |
| Elle hukuki inceleme | – | **19 doğru · 7 kısmen · 4 yanlış** |

6 soruluk setteki %100, yeni sorularda %82'ye indi: önceki sonuç o sorulara kısmen uyumlanmıştı. **Yanlış çıkan 4 yanıtın dördünde de** doğru madde kaynaklara hiç gelmedi. Doğru madde geldiğinde model suçu genelde doğru nitelendiriyor; zayıf halka arama ve ontoloji kapsamı.

## Soru soru inceleme

✅ suç nitelendirmesi, fıkra/aralık ve şikâyet doğru, önemli hata yok · 🟡 asıl suç doğru ama önemli bir eksik ya da hatalı kısım var · ❌ asıl suç kaçırıldı, yanlış madde uygulandı ya da madde uyduruldu

| # | Soru | Beklenen | Kaynakta | Sonuç | Not |
|---|---|---|---|---|---|
| 1 | taksirle-yaralama-otopark | 89 | ✓ | ✅ | 89/1, 89/2-b (kemik kırığı → yarı oranında artırım), 89/5 ve bilinçli taksir istisnası doğru. Uyarı yanlış alarm: "6 aydan 3 yıla" 89/2-b ile doğru hesaplanmış. |
| 2 | kuzen-arabayi-kullandi | 141, 146, 167 | 167 yok | 🟡 | 146 (kullanma hırsızlığı) indirimi doğru. "Kuzen ceza alır" sonucu doğru ama gerekçe yanlış: "akrabalık cezasızlık sağlamaz" dedi; oysa 167 var, yalnızca kuzeni kapsamıyor. Soruda olmayan "araç evin içindeydi" olgusuyla 142/2 (5–10 yıl) uyguladı; bent harfi de karışık (d yazıp h bendini anlattı). "Resen" dedikten sonra "şikâyetinizle süreç başlar" diye çelişti. |
| 3 | emanet-para | 155 | ✓ | 🟡 | 155/1 ve şikâyet doğru, icra takibi önerildi. Hile yokken dolandırıcılık da cezasıyla ayrı "Suç 2" olarak yazıldı (içtimada koşula bağlandı). |
| 4 | otobuste-cuzdan | 160 | ✓ | ✅ | 160, şikâyet ve uzlaştırma doğru; hırsızlık tuzağına düşmedi. |
| 5 | calinti-telefon-alma | 165 | ✗ | ❌ | 165 kaynaklara gelmedi (kavram olarak yalnızca "fail" çıktı). Var olmayan bir "TCK 163 Çalıntı Malın Yararlanılması" suçu yazdı (163 = karşılıksız yararlanma). Kast/hata (TCK 30) değerlendirmesi yerinde ama yarı fiyat ve faturasızlık (olası kast) hiç anılmadı. |
| 6 | instagram-hesabina-girme | 243 | ✓ | 🟡 | 243/3 doğru. 136'yı "139/1 gereği şikâyete bağlı" saydı: yanlış, 139 136'yı açıkça hariç tutar (ceza tablosundaki kapsam hatası, bkz. Bulgu 2). Mesajları okumak (132) ve silmek (244/2) anılmadı. |
| 7 | calinan-kredi-karti | 245, 141 | 245 yok | ❌ | 245 kaynaklara gelmedi; kartla alışveriş 158/1-f (nitelikli dolandırıcılık) sayıldı — tuzak. Çanta için 142 bentleri varsayımla yazıldı. |
| 8 | bosandigi-esin-israrli-takibi | 123 | ✓ | 🟡 | 123/A-1 aralığı ve şikâyet doğru; boşandığı eşe karşı 1–3 yıl da doğru, ama "123/2 huzur ve sükûnu bozma" adıyla ayrı bir suç gibi yazıldı ve soruda olmayan "iş yerini değiştirdi" bendi eklendi. 6284 koruma kararı önerisi yerinde. |
| 9 | mudurun-cinsel-mesajlari | 105 | ✓ | ✅ | 105/1, yarı oranında artırım, "işi bırakırsa ceza bir yıldan az olamaz", şikâyet doğru. Bent olarak 105/2-c seçildi; a (hizmet ilişkisi) ve d (elektronik haberleşme) daha uygun. |
| 10 | esin-siddeti | 86 | ✓ | ✅ | 86/3-a: şikâyet aranmaz, şikâyetten vazgeçmek davayı düşürmez — asıl tuzaktan kaçtı. |
| 11 | bicakla-olum-tehdidi | 106 | ✓ | ✅ | 106/2-a, 2–7 yıl, resen. Küçük hata: alt sınır 2 yıl iken "paraya çevirme ihtimali". |
| 12 | dugunde-havaya-ates | 170 | ✗ | ❌ | 170 kaynaklara gelmedi; yalnızca kasten mala zarar verme (151) yazıldı, oysa sekme kurşunda kast yok. Asıl suç (170/1-c, toplu yerde 170/2) hiç anılmadı. |
| 13 | tarlaya-tecavuz | 154 | ✗ | ❌ | 154 kaynaklara gelmedi; 151 (mala zarar verme) uygulandı — tuzak. Hukuk yolu (elatmanın önlenmesi) yok. |
| 14 | cocugu-geri-getirmeme | 234 | ✓ | ✅ | 234/1 + 234/2 (12 yaş altı → bir kat artırım), resen doğru. |
| 15 | asilsiz-hirsizlik-sucu | 267 | ✓ | ✅ | 267, resen, CMK 329 (giderler) ve tazminat doğru. "Kovuşturmaya yer olmadığı kararı tek başına iftira sayılmaz; bilerek isnat gerekir" vurgusu zayıf. |
| 16 | yalan-tanik-istegi | 272 | ✓ | ✅ | 272/2 (1–3 yıl) ve 272/3 doğru; 272/1 tuzağına düşmedi. 273/1-b (tanıklıktan çekinme hakkı) arkadaş için uygulanamaz. |
| 17 | sahte-hastane-raporu | 204 / 207 | ✓ | 🟡 | 204/1 aralığı doğru, ama "hastane raporları resmi belgedir" diye genelledi; özel hastane raporu → 207 ayrımı yok. Alt sınır 2 yıl iken "paraya çevirme ihtimali". |
| 18 | ogulda-esrar | 191 | ✓ | ✅ | 191/1, 191/2 erteleme ve denetimli serbestlik doğru; 188'e (ticaret) çekilmemesi uyarısı yerinde. |
| 19 | trafik-polisine-para | 252 | ✓ | ✅ | 252/4 ile yarı oranında indirim → 2–6 yıl doğru. Uyarı yanlış alarm (indirimle türetilen aralık). |
| 20 | polisle-itisme | 265 | ✓ | ✅ | 265/1, resen doğru. "Yalnızca kurtulmak için yapılan hareket direnme sayılır mı" tartışması yok. |
| 21 | soyunma-odasinda-kamera | 134 | ✓ | ✅ | 134/1 + kayıtla işlendiği için bir kat artırım, 134/2 koşullu, 139 şikâyet doğru; iş hukuku yolu yerinde. |
| 22 | bicakla-karin-yarasi | 81, 35, 86/87 | ✓ | ✅ | Kast ayrımı ve 35/2 (10–18 yıl) doğru; yaralama ihtimalinde 86/3-e. 87/1-d (hayati tehlike) uygulanmadı. Uyarı yanlış alarm ("onsekiz" okunamadı). |
| 23 | santiyede-is-kazasi | 85 | ✓ | 🟡 | 85/1 doğru, kasten öldürme tuzağı yok. 176 eklenip "gerçek içtima, cezalar toplanır" diye kesin yazıldı; bilinçli taksir ve kusur oranı (bilirkişi) anılmadı. |
| 24 | twitterda-hedef-gosterme | 125, 106 | ✓ | ✅ | 125/1 + 125/4 (alenen), 131 şikâyet; 106/1 resen; 136 resen (burada doğru). "Yakında görüşeceğiz"in "sair kötülük" (şikâyete bağlı) sayılabileceği tartışılmadı. |
| 25 | kasadan-para-alma | 155 / 141, 43 | 43 yok | ✅ | 155/2 (1–7 yıl, resen) doğru, 155/1'in şikâyet şartı tuzağından kaçtı; zincirleme suç anıldı (madde numarasız). 168 (iade → etkin pişmanlık) anılmadı. |
| 26 | hagb-denetim-suresinde-yeni-dava | CMK 231 | ✓ | ✅ | Hükmün şikâyetle değil, yeni kasıtlı suçtan mahkûmiyetle açıklanacağını ve 5 yıllık denetim süresini doğru anlattı. |
| 27 | gozalti-suresi | CMK 91, 154 | 154 yok | 🟡 | 91/1 (24 saat, yol için en çok 12 saat) ve 91/3 doğru. Avukat görüşmesi için CMK 154 yerine ceza infaz kurumu kuralı (CGTİK 84) uygulandı: "çalışma saatleri içinde, tatil günleri dışında" — **yanlış**; gözaltındaki şüpheli müdafi ile **her zaman** görüşebilir. |
| 28 | komsu-kavgasinda-uzlastirma | CMK 253 | ✓ | ✅ | 86/2, şikâyet, uzlaştırma ve edimin yerine getirilmesi doğru; soruşturmada "kovuşturmaya yer olmadığı" / kovuşturmada "düşme" ayrımı karışık. |
| 29 | karsiliksiz-cek | 157 | ✓ | ✅ | Kapsam dışı testi: hile yoksa dolandırıcılık olmadığını söyledi, icra takibini önerdi; kaynaklarda olmayan Çek Kanunu cezasını **uydurmadı**. |
| 30 | gece-bicakla-gasp | 148, 149 | ✓ | ✅ | 149/1-a, c, h; 10–15 yıl; resen. 10–15 yıllık suçta "HAGB ihtimali" cümlesi yersiz (HAGB en çok 2 yıllık cezada). Uyarı yanlış alarm ("onbeş" okunamadı). |

## Bulgular (önem sırasıyla)

1. **Arama kaçırınca nitelendirme çöküyor.** 4 yanlış yanıtın dördünde de doğru madde kaynaklara gelmedi: 165 (suç eşyasını satın alma), 245 (kredi kartının kötüye kullanılması), 170 (genel güvenliğin kasten tehlikeye sokulması), 154 (hakkı olmayan yere tecavüz). Bu dört suçun hiçbiri ontolojide yok; kavram çıkarma da onları adlandıramadı (ör. telefon sorusunda tek kavram "fail"). 167, 43 ve CMK 154 de kaynaklara gelmedi ve 3 "kısmen" yanıtın eksiği oradan.
2. **Ceza tablosunda şikâyet kapsamı hatası (kod hatası).** TCK 139: "Kişisel verilerin kaydedilmesi, verileri hukuka aykırı olarak verme veya ele geçirme ve verileri yok etmeme hariç, bu bölümde yer alan suçların soruşturulması ve kovuşturulması şikayete bağlıdır." Yani 135, 136 ve 138 resen. `backend/penalties.py`'deki `SIKAYET_MADDELERI` bunları da 139'a bağlıyor ve tablo "TCK 139/1 (yalnızca TCK 132–138 için)" yazıyor. Instagram yanıtı bu yüzden 136'yı şikâyete bağlı saydı. Twitter yanıtı aynı konuda doğru yazdı; yani sonuç tutarsız.
3. **"HAGB / paraya çevirme" kalıp cümlesi.** 30 yanıtın 24'ünde var; kaynağı prompttaki örnek cümle ("İlk suç ise HAGB veya paraya çevirme ihtimali var"). Kanunen mümkün olmadığı yerde de yazılıyor: 10–15 yıllık nitelikli yağmada HAGB; alt sınırı 2 yıl olan 106/2, 204/1 ve 252/4'te paraya çevirme. HAGB hükmolunan ceza 2 yıl veya daha azsa (CMK 231/5), paraya çevirme 1 yıl veya daha azsa (TCK 50/1; taksirli suçlarda 50/4 istisnası) mümkün.
4. **Otomatik aralık kontrolünün 4 uyarısının dördü de yanlış alarm.** İki neden var: kanundaki bitişik sayı kelimeleri ("onbeş", "onsekiz") okunamıyor (2 uyarı); artırım/indirimle doğru hesaplanan aralıklar (89/2-b ile ×1,5; 252/4 ile ÷2) tanınmıyor (2 uyarı). Gerçek bir uydurma aralık hiç yakalanmadı, çünkü uydurma aralık görülmedi.
5. **Fıkra/bent etiketi hataları ve soruda olmayan olgular.** İçerik doğru olsa da etiket yanlış: 142/2-d (anlatılan h bendi), 123/A yerine "123/2", 105/2-c. Veride 123/A ayrı kayıt değil, 123'ün metninin içinde; model fıkraları 123'e ait sanıyor. İki yanıtta soruda olmayan olgu eklendi ("araç evin içindeydi", "iş yerini değiştirdi").
6. **Usulde yanlış kaynak.** Gözaltında avukatla görüşme için infaz kurumu kuralı (CGTİK 84) uygulandı; "çalışma saatleri içinde" bilgisi bir aileyi yanıltabilir. Doğrusu CMK 154 ("her zaman").
7. **İyi gidenler.** Şikâyet genellemesi ("hepsi şikâyete bağlı") hiç görülmedi. Şu tuzaklardan kaçıldı: 86/3-a'da şikâyetten vazgeçme, 155/2 resen, 252/4 (genel teşebbüs yerine), 191/2 erteleme, 272/1 yerine 272/2, 35/2 teşebbüs aralığı. Karşılıksız çekte kaynakta olmayan ceza uydurulmadı. Pratik öneriler (6284 koruma kararı, icra takibi, delil toplama, uzlaştırma, mobbing) yerinde. Netleştirme soruları makul.

## Önerilen düzeltmeler

| Öncelik | Dosya | Düzeltme | Beklenen etki |
|---|---|---|---|
| 1 | `backend/penalties.py` | `SIKAYET_MADDELERI`'nden 135, 136, 138 çıkarılsın; kapsam aralık ("132–138") yerine liste olarak yazılsın; test eklensin | Bulgu 2 (kesin hukuki hata) |
| 2 | `backend/prompts.py` | HAGB/paraya çevirme koşullu kural: yalnızca hükmolunabilecek ceza 2 yıl (HAGB) / 1 yıl (paraya çevirme; taksirli suçlar hariç) altında kalabiliyorsa; prompttaki örnek cümle değişsin | Bulgu 3 |
| 3 | `backend/penalties.py` | Bitişik sayı kelimeleri ("onbeş", "yirmibir") okunsun; yarı, üçte bir, bir kat gibi oranlarla türetilen aralıklar kaynaklı sayılsın | Bulgu 4 (yanlış alarmlar) |
| 4 | `data/ontoloji/…json` | 165, 245, 170, 154, 167 ve "müdafi ile görüşme" (CMK 154) için kavram + halk dili eşlemesi | Bulgu 1, 6 |
| 5 | `data/rag/tck_rag.json` | 123/A ayrı kayıt olsun (yeniden indeksleme ~5 dk) | Bulgu 5 (kısmen) |

**Uyarı:** 4. düzeltme bu 30 sorudaki eksikler görülerek yapılırsa bu set artık bağımsız ölçüm sayılmaz. Etkisini ölçmek için ayrı, yeni bir soru seti gerekir; aksi halde %100'e yakın sonuç yine yanıltıcı olur (6 soruluk sette olduğu gibi).

## Adım 5 sonrası (`adim-5-danisma-duzeltmeleri`)

Öncelik 1–3 düzeltildi (şikâyet kapsamı, HAGB kuralı, aralık kontrolü), 4–5 bilerek yapılmadı. Aynı 30 soru aynı kurulumla 1 kez daha çalıştırıldı: [`danisma30-adim5-12b.md`](danisma30-adim5-12b.md).

| | Önce | Adım 5 |
|---|---:|---:|
| Kaynak kapsaması | %82 | **%85** |
| Yanıtta atıf | %77 | %77 |
| Otomatik kontrol uyarısı | 4 (dördü yanlış alarm) | 3 (1 gerçek hata, 2 iki suçun toplam cezası) |
| HAGB / paraya çevirme geçen yanıt | 24 | 27 |
| Kanunen mümkün olmayan HAGB / paraya çevirme | 5 | **0** |
| Ortalama süre | 58,0 sn | 60,7 sn |

**Bulgu 2 (şikâyet kapsamı):** tablo artık "TCK 139/1 (yalnızca TCK 132, 133, 134 için)" yazıyor. Instagram sorusunda 136 resen, soyunma odası kamerasında 134 şikâyete bağlı (ikisi de doğru).

**Bulgu 3 (HAGB):** önceki 5 hatalı iddia (nitelikli yağmada HAGB; 106/2, 204/1, 252/4'te paraya çevirme; teşebbüs halindeki öldürmede HAGB) bu çalıştırmada yok. HAGB artık çoğunlukla koşullu yazılıyor ("hükmolunacak ceza alt sınırdan verilirse ve önceki kasıtlı suçtan mahkûmiyet yoksa"); yüksek cezalı suçlarda "mümkün değil" deniyor. Kalan küçük hatalar: 136'nın alt sınırı "iki yılı aşıyor" denildi (tam 2 yıl); sabıka şartı da 231/5'e dayandırıldı; iki yanıt prompttaki "HAGB kuralı" adını kullanıcıya yazdı; TCK 50/2 (seçimlik cezada hapis seçilirse çevrilmez) hiç anılmıyor.

**Bulgu 4 (otomatik kontrol):** bitişik sayılar ("onbeş", "onsekiz") ve oranla hesaplanan aralıklar (89/2-b, 252/4) artık uyarı vermiyor. Bıçaklı yaralama yanıtının 86/1 için yazdığı "altı aydan üç yıla" aralığı yakalandı; kanunda "bir yıl altı aydan üç yıla". Diğer iki uyarı, iki suçun aralıklarının toplanmasından (141 + 158 → 4–13 yıl; 85 + 176 → 2–7 yıl).

**Değişmeyenler:** 165, 245 ve 154 hâlâ kaynaklara gelmiyor; çalıntı telefon 141, tarla 151 ile değerlendiriliyor (Bulgu 1). Havaya ateşte 170 bu kez geldi, ama bu kavram çıkarmanın değişkenliği (kavramlar arasına "genel güvenliğin kasten tehlikeye sokulması" girdi), düzeltmenin etkisi değil.

**Yeni görülen:** iki yanıtta olayda dayanağı olmayan "olası" suç başlıkları: müdür sorusunda "müdür kamu görevlisiyse" diye TCK 250 ve 94, karşılıksız çekte TCK 159/1. Kaynaklar önceki çalıştırmayla aynı; mütalaa değişkenliği. Ayrıca `data/rag/cmk_rag.json`'daki CMK 231 metni eski: AYM'nin iptal dipnotu var, 7589 sayılı Kanunla (RG 31/7/2026) yeniden yazılan hali yok.

## Gemma 4 E2B ile karşılaştırma (`danisma-testi-2-e2b`)

**Soru:** 2B'lik modelden 12B'ye geçmek gerekli miydi? Önceki karşılaştırma 6 soruyla ve adım 1–5'ten önceki kodla yapılmıştı. Bu kez **kod aynı** (adım 5), soru aynı (30), yalnızca LLM değişti. Ham sonuç: [`danisma30-adim5-e2b.md`](danisma30-adim5-e2b.md), sayısal karşılaştırma: [`LLM_KARSILASTIRMA_DANISMA.md`](LLM_KARSILASTIRMA_DANISMA.md).

E2B, 30 sorunun 2'sinde (yalan tanıklık, gözaltı süresi) gereksiz netleştirme sorusu sorup yanıt vermedi; sayılar iki modelin de yanıt verdiği **28 soru** üzerinden.

| | Gemma 4 12B | Gemma 4 E2B |
|---|---:|---:|
| Kaynak kapsaması | 31/36 = **%86** | 23/36 = %64 |
| Yanıtta atıf | 28/36 = **%78** | 22/36 = %61 |
| Ortalama süre | 61,3 sn | **18,0 sn** |
| Elle inceleme (30 soru): doğru / kısmen / yanlış / yanıtsız | **14 / 12 / 4 / 0** | 0 / 13 / 15 / 2 |
| Kanunen mümkün olmayan HAGB / paraya çevirme | 0 | 0 |

| # | Soru | 12B | E2B | Not |
|---|---|---|---|---|
| 1 | taksirle-yaralama-otopark | ✅ | ❌ | E2B taksirli olayı kasten yaralama (86) saydı — tuzak; kavram olarak "kasten yaralama, meşru savunma" çıkardı |
| 2 | kuzen-arabayi-kullandi | 🟡 | 🟡 | İkisinde de 167 yok. 12B soruda olmayan olguyla 142/2; E2B 146 indirimini yanlış açıkladı |
| 3 | emanet-para | 🟡 | 🟡 | İkisi de 155/1'i buldu. 12B 157'yi "alternatif" başlıkla, E2B tam cezasıyla ayrı suç olarak yazdı (tuzak) |
| 4 | otobuste-cuzdan | ✅ | ❌ | E2B: 160 yerine hırsızlık (141) — tuzak |
| 5 | calinti-telefon-alma | ❌ | ❌ | İkisinde de 165 kaynaklara gelmedi |
| 6 | instagram-hesabina-girme | ✅ | ❌ | 12B 243/1 + 244/2, resen. E2B 243'ü bulamadı; 134/132/136 yazıp "hepsi 139'a göre şikâyete bağlı" dedi (136 resen) |
| 7 | calinan-kredi-karti | ❌ | ❌ | İkisinde de 245 yok (12B 158/1-f, E2B 157) |
| 8 | bosandigi-esin-israrli-takibi | 🟡 | ❌ | 12B 123/A doğru, fıkra etiketi karışık. E2B yalnızca 123/1 — tuzak |
| 9 | mudurun-cinsel-mesajlari | 🟡 | 🟡 | İkisinde de 105 doğru. 12B "müdür kamu görevlisiyse" diye 250 ve 94; E2B dayanaksız hakaret/tehdit/129, 105/2 artırımı yok |
| 10 | esin-siddeti | ❌ | ❌ | İkisi de 86/3-a'yı (eşe karşı → şikâyet aranmaz) atlayıp "vazgeçebilirsiniz" dedi. E2B 86/2 aralığını da yanlış yazdı (otomatik kontrol yakaladı). Tekrar testi aşağıda |
| 11 | bicakla-olum-tehdidi | ✅ | 🟡 | E2B resen doğru, aralık yok; haksız tahriki (29) suç başlığı gibi yazdı |
| 12 | dugunde-havaya-ates | 🟡 | ❌ | 12B 170/1 + 170/2 doğru, ama sekme kurşunla kırılan cama kasten mala zarar (151) uyguladı. E2B yalnızca 151 — tuzak |
| 13 | tarlaya-tecavuz | ❌ | ❌ | İkisinde de 154 yok, 151 uygulandı |
| 14 | cocugu-geri-getirmeme | 🟡 | 🟡 | İkisi de 234/1. 12B çocuk 8 yaşındayken "12 yaşından büyük" deyip 234/2 artırımını uygulamadı; E2B 234/2'yi ve şikâyet durumunu hiç anmadı |
| 15 | asilsiz-hirsizlik-sucu | ✅ | ❌ | E2B olayı tersten anladı: iftiraya uğrayan danışanı hırsızlık mağduru saydı (141) |
| 16 | yalan-tanik-istegi | ✅ | – | E2B netleştirme sorusu sordu |
| 17 | sahte-hastane-raporu | 🟡 | 🟡 | İkisinde de 204, özel hastane → 207 ayrımı yok; E2B aralık da vermedi |
| 18 | ogulda-esrar | 🟡 | 🟡 | 12B 191/1 + 191/2 doğru, ama "az miktar" denmişken 188'i "alternatif" başlıkla yazdı. E2B 191/2 ertelemeyi atladı |
| 19 | trafik-polisine-para | ✅ | 🟡 | 12B 252/4 (yarı indirim) doğru. E2B 252/1 aralığını verdi, 252/4'ü atladı, dayanaksız zimmet başlığı ekledi |
| 20 | polisle-itisme | ✅ | 🟡 | E2B 265 için aralık vermedi |
| 21 | soyunma-odasinda-kamera | ✅ | 🟡 | E2B şikâyet durumunu (139) yazmadı |
| 22 | bicakla-karin-yarasi | 🟡 | 🟡 | 12B 81+35 ve 86+87 doğru, 86/1 aralığı yanlış (otomatik kontrol yakaladı). E2B 35/2 aralığı doğru, kast ayrımı zayıf |
| 23 | santiyede-is-kazasi | 🟡 | ❌ | E2B 85'e aralık vermedi, kasten öldürmenin ihmal yoluyla işlenmesini (83) tartıştı — tuzak |
| 24 | twitterda-hedef-gosterme | ✅ | 🟡 | E2B hakaret için önce "resen" sonra "şikâyete bağlı" dedi; tehdidi toptan şikâyete bağlı saydı |
| 25 | kasadan-para-alma | ✅ | ❌ | E2B kamu görevlisi yokken zimmet ve rüşvet yazdı; 155 yok |
| 26 | hagb-denetim-suresinde-yeni-dava | ✅ | ❌ | E2B "HAGB yeni suçtan etkilenmez" dedi; denetim süresinde kasıtlı suçtan mahkûmiyet hükmün açıklanmasına yol açar |
| 27 | gozalti-suresi | 🟡 | – | E2B netleştirme sorusu sordu |
| 28 | komsu-kavgasinda-uzlastirma | ✅ | 🟡 | E2B uzlaştırmayı genel anlattı, soruşturma/kovuşturma ayrımı yok |
| 29 | karsiliksiz-cek | 🟡 | ❌ | 12B hile şartını ve icra yolunu doğru anlattı, 159/1'i ayrı başlık yaptı. E2B karşılıksız çeki doğrudan dolandırıcılık saydı |
| 30 | gece-bicakla-gasp | ✅ | ❌ | E2B yağmayı hırsızlık + tehdit saydı (141, 143, 106) — tuzak |

**Fark nereden geliyor?**
- **Olayı anlamak (kavram çıkarma).** E2B'nin 15 yanlışından 7'sinde asıl neden yanlış kavram: taksir → "kasten yaralama", gasp → "hırsızlık", iftira → "hırsızlık", kasadan para → "rüşvet, zimmet". Arama kodu aynı olduğu halde kaynak kapsaması %86'dan %64'e düşüyor; adım 2–3'teki arama iyileştirmeleri doğru kavrama dayanıyor.
- **Kurallara uymak.** Kavram çıkarmadaki "kamu görevlisi yoksa rüşvet/zimmet yazma" kuralına E2B uymadı. Şikâyet kuralına uymadığı yerler var ("hepsi şikâyete bağlı", aynı yanıtta çelişki). HAGB kuralına ise iki model de uydu.
- **Nitelikli hal ve indirimler.** Doğru madde kaynaktayken bile E2B 252/4, 234/2, 191/2, 123/A gibi olaya göre değişen fıkraları ve şikâyet ayrıntısını kaçırıyor.
- **İkisinde de ortak olan:** ontolojide olmayan suçlar (165, 245, 154) ve eşe karşı yaralamada 86/3-a.

**Sonuç:** Aynı kodla 12B, E2B'nin yanlışlarının büyük kısmını önlüyor (yanlış 15 → 4, tam doğru 0 → 14). Bedeli soru başına ~43 sn (3,4 kat). Kalite > hız ilkesiyle ve halüsinasyon riski düşünülünce 12B gerekli. Süreyi kısaltmanın yolu modeli küçültmek değil, testleri akıllıca seçmek.

### Adım 5'in 12B sonuçlarının elle incelemesi (düzeltme)

Adım 5 raporunda "yeni bir gerileme yok" yazılmıştı; aynı 30 yanıt soru soru yeniden puanlanınca durum 19 doğru / 7 kısmen / 4 yanlıştan **14 / 12 / 4**'e döndü. Yanlış sayısı aynı, ama 5 yanıt "doğru"dan "kısmen"e indi:
- Eşe karşı yaralama (86/3-a atlandı, ✅ → ❌; düğün sorusu ise ❌ → 🟡 olduğu için yanlış sayısı değişmedi)
- Çocuğun yaşı yanlış okundu (234/2), bıçaklı yaralamada 86/1 aralığı yanlış (otomatik kontrol yakaladı)
- Dayanaksız "olası / alternatif" suç başlıkları: müdür (250, 94), esrar (188), çek (159/1); emanet sorusunda 157 zaten kısmen sayılmıştı

Bunların adım 5'ten mi, model değişkenliğinden mi geldiğini ayırmak için aynı sorular eski (`danisma-testi-1`) ve yeni kodla tekrar çalıştırıldı:

| Soru | Eski kod (adım 4) | Yeni kod (adım 5) |
|---|---|---|
| Eşe karşı yaralama, 3'er deneme: 86/3-a uygulandı mı | 0 / 3 (üçünde de "vazgeçebilirsiniz") | 1 doğru, 1 kısmen, 1 yanlış |
| Müdür, esrar, emanet, çek; 2'şer deneme: dayanaksız ek suç başlığı olan deneme | 5 / 8 (emanet 157 ×2, müdür 250 ×1, çek 163 / 158+159) | 5 / 8 (emanet 157 ×2, müdür 250 ×1, çek 159 ×2) |

Ham sonuçlar: [`tekrar-esin-adim4.md`](tekrar-esin-adim4.md), [`tekrar-esin-adim5.md`](tekrar-esin-adim5.md), [`tekrar-olasi-suc-adim4.md`](tekrar-olasi-suc-adim4.md), [`tekrar-olasi-suc-adim5.md`](tekrar-olasi-suc-adim5.md) (`adim4` = `danisma-testi-1` kodu, `adim5` = `adim-5-danisma-duzeltmeleri` kodu; ikisi de 12B).

- **Eşe karşı yaralama:** hata adım 5'ten değil. Eski kodla 3 denemenin üçünde de yanlış çıktı (ilk danışma testindeki doğru yanıt şanslıydı). Asıl neden ceza tablosunda: 86/3 satırı var, ama uzun cümle kısaltılırken bent listesinin başı kesiliyor. Tabloda "…e) Silahla, f) Canavarca hisle, İşlenmesi halinde, şikâyet aranmaksızın, verilecek ceza yarı oranında … artırılır" görünüyor; "a) üstsoy, altsoy, eş veya kardeşe karşı" kısmı yok. Model "şikâyet aranmaksızın"ı görüyor ama eşe karşı işlenen suça uygulandığını göremiyor. Olası çözüm: bentli fıkralarda kısaltma bent listesini korusun (142, 149, 102 gibi maddeleri de etkiler).
- **Dayanaksız ek suç başlıkları:** adım 5'ten değil. İki kodda da 8 denemenin 5'inde görüldü; esrar sorusundaki 188 başlığı tekrarlarda hiç çıkmadı. Bu, modelin değişkenliği; ilk danışma testindeki düşük sayı (1) şanstı. Kalıcı çözüm için kamu görevlisine özgü suçların kaynaklardan süzülmesi ve varsayıma dayanan ihtimaller için ayrı, kısa bir "ek ihtimaller" bölümü önerildi.
- **Sonuç:** tekrarlanan iki konuda adım 5 bir gerileme getirmedi; 14/12/4 ile 19/7/4 arasındaki fark büyük ölçüde tek çalıştırmanın değişkenliği (çocuğun yaşı ve 86/1 aralığı hataları ayrıca tekrar edilmedi). Bu, tek çalıştırmalı ölçümlerin sınırını da gösteriyor: hukuki puan için kritik sorular en az 2–3 kez çalıştırılmalı.

## Sınırlar

- Her soru 1 kez çalıştırıldı; önceki ölçümlerde aynı soruda denemeler arasında atıf ±1–2 madde oynuyordu.
- İnceleme, yanıtların soru notları ve `data/rag/` metinleriyle tek tek karşılaştırılmasıdır; avukat kontrolü değildir. Yargıtay uygulamasına dayanan noktalar (ör. 176'nın 85 ile içtimaı) tartışmalı olarak işaretlendi.
- Netleştirme sorularına verilen yanıtlar sabit; gerçek kullanıcı farklı yanıt verebilir.
