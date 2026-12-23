# Hukukçu Paneli: Gereksinim Analizi

23 Aralık 2026. Panelin neden bu ekranlardan oluştuğunu açıklar.

Anket oranları web araması sonuçlarından alındı; raporların tamamı okunmadı. Anketlerin çoğu hukuk yazılımı satan şirketlere aittir ve Türkiye'yi kapsamaz.

## Araştırmada öne çıkanlar

- **Uydurma veya yanlış atıf en büyük kaygı.** LexisNexis UK araştırmasında hukukçuların %83'ü, Paragon Legal anketinde %57'si, LexisNexis Asya-Pasifik anketinde %63'ü bunu belirtiyor ([Legal Cheek, Şubat 2026](https://www.legalcheek.com/2026/02/lawyers-are-using-ai-despite-lacking-trust-in-it-research-finds/), [Legal Cheek, Eylül 2026](https://www.legalcheek.com/2026/09/hallucinations-top-lawyers-ai-worry-list-research-finds/), [Lawyers Weekly](https://www.lawyersweekly.com.au/biglaw/44959-ai-s-next-test-for-apac-law-firms-building-trust-improving-efficiency)).
- **İkinci kaygı gizlilik.** Aynı anketlerde oran %51 ile %57 arasında.
- **Türkiye'deki avukat yazılımları** dosya takibi, süre hesaplama ve hatırlatma, e-tebligat, kaynak gösterme ve belge dışa aktarma etrafında toplanıyor ([Hukuki Haber](https://www.hukukihaber.net/avukatlar-davatekte-neler-yapabilir), [App Store'daki bir avukat uygulaması](https://apps.apple.com/us/app/avukat/id6757653261), [Kadim Hukuk](https://kadimhukuk.com.tr/makale/avukatlar-icin-2026-yilinin-en-iyi-8-yapay-zeka-araci/)).

## İhtiyaçtan ekrana

| İhtiyaç | Panelde karşılığı |
|---|---|
| Atıfların doğrulanması | Her atıf kanun verisiyle karşılaştırılır: madde ve fıkra var mı, modele verildi mi, yazılan suç adı maddeyle uyuşuyor mu |
| Kaynağı görme | Atıfa tıklanınca maddenin tam metni yanda açılır, ilgili fıkra vurgulanır |
| Güvenilir ceza ve usul bilgisi | Ceza aralığı, şikâyet, uzlaştırma, önödeme ve zamanaşımı dil modeline sorulmaz; kanun metninden kurallarla çıkarılır |
| Güncel mevzuat | Veri setinden sonra değişen maddelerde uyarı görünür |
| Süre kaçırmama | CMK sürelerini tatil, adli tatil ve e-tebligatla hesaplar, adımlarını gösterir, takibe ekler |
| İşin dosyaya bağlanması | Dosyada analizler, süreler, maddeler ve notlar bir arada durur |
| Gizlilik | Kayıtlar bu bilgisayardaki SQLite dosyasındadır; API yalnızca izinli adreslerden gelen isteği kabul eder |
| Çıktı alma | Word belgesi (atıf denetimi ekli), kopyalama ve yazdırma |
| Modelin ne yaptığını anlama | Adım çizelgesi her adımı kimin yaptığını gösterir: dil modeli, arama veya kural |

## Bilinçli olarak yapılmayanlar

- **Dilekçe yazdırma:** Küçük yerel model mütalaada bile madde adlarını karıştırıyor. Dilekçe, denetimi daha zor bir hata kaynağı olurdu.
- **İçtihat arama:** Veri setinde Yargıtay kararları koleksiyonu yok.
- **UYAP/UETS bağlantısı ve UDF çıktısı:** Yerel çalışma ilkesinin ve bu sürümün dışında.

## Hukuki dayanaklar ve sınırlar

- Mevzuat metinleri 7571 sayılı Kanun (24/12/2025) değişikliklerini içerir. Sonraki değişiklikler ([7589](https://www.resmigazete.gov.tr/eskiler/2026/07/20260731-1.htm) ve 7593 sayılı Kanunlar ile Anayasa Mahkemesi iptalleri) metne işlenmedi; `data/mevzuat_durumu.json` içinde uyarı olarak tutulur.
- İnfaz kaynağı [2006 tarihli Tüzük](https://www.lexpera.com.tr/mevzuat/tuzukler/ceza-infaz-kurumlarinin-yonetimi-ile-ceza-ve-guvenlik-tedbirlerinin-infazi-hakkinda-tuzuk-2006-10218)'tür; yürürlükten kalkmıştır ve panel bunu belirtir.
- Atıf denetimi maddenin varlığını ve adını ölçer, hukuki yorumun doğruluğunu ölçmez.
- Tutuklu işlerde adli tatil uzaması tartışmalı olduğu için ([ayrıntı](https://www.hukukihaber.net/adli-tatilde-tutuklu-isler-yonunden-sureler-isler-mi-aym-karari-ile-guncellenmis)) panel erken tarihi verir.
