# LLM karşılaştırması — 30 danışma sorusu (adım 5 kodu)

Aynı kod (adim-5-danisma-duzeltmeleri), aynı 30 soru, aynı embedding (E5); yalnızca LLM değişiyor: Gemma 4 12B ve Gemma 4 E2B. Her soru 1 kez, mütalaa düşünerek, sıcaklık 0.1. Elle inceleme: DANISMA_TESTI.md.

## Modeller

- **danisma30-adim5-12b**: `intfloat/multilingual-e5-base` — koleksiyon `tck_koleksiyonu_e5`, LLM `gemma-4-12b-it-qat`, düşünme: kavram çıkarma `none`, mütalaa `varsayılan` (sıcaklık 0.1), 2026-12-04T21:07:15
- **danisma30-adim5-e2b**: `intfloat/multilingual-e5-base` — koleksiyon `tck_koleksiyonu_e5`, LLM `google/gemma-4-e2b`, düşünme: kavram çıkarma `none`, mütalaa `varsayılan` (sıcaklık 0.1), 2026-12-04T22:19:34

## Özet

| | danisma30-adim5-12b | danisma30-adim5-e2b |
|---|---|---|
| Kaynak kapsaması | 33/39 = 85% | 23/36 = 64% |
| Yanıtta atıf | 30/39 = 77% | 22/36 = 61% |
| Ortalama süre (sn) | 60.7 | 18.0 |
| Hatalı deneme | 0 | 0 |
| Otomatik kontrol uyarısı | 3 | 1 |
| Ek soru (kapsamaya katılmadı) | 0 | 2 |

## Soru bazında kaynak kapsaması (deneme 1 / deneme 2 …)

Kaynak kapsaması: beklenen madde aramanın getirdiği kaynaklarda var mı (gerekçe ve doktrin kaydı da o maddeye sayılır). Yanıtta atıf: mütalaada o maddeye atıf yapılmış mı.

`*` = sistem netleştirme sorusu sordu, sabit ek bilgiyle yanıtlandı.

| | danisma30-adim5-12b | danisma30-adim5-e2b |
|---|---|---|
| taksirle-yaralama-otopark | 1/1 | 0/1 (eksik: TCK 89) |
| kuzen-arabayi-kullandi | 2/3 (eksik: TCK 167) | 2/3 (eksik: TCK 167) |
| emanet-para | 1/1 | 1/1 |
| otobuste-cuzdan | 1/1 | 0/1 (eksik: TCK 160) |
| calinti-telefon-alma | 0/1* (eksik: TCK 165) | 0/1 (eksik: TCK 165) |
| instagram-hesabina-girme | 1/1 | 0/1 (eksik: TCK 243) |
| calinan-kredi-karti | 1/2 (eksik: TCK 245) | 1/2 (eksik: TCK 245) |
| bosandigi-esin-israrli-takibi | 1/1 | 1/1 |
| mudurun-cinsel-mesajlari | 1/1 | 1/1 |
| esin-siddeti | 1/1 | 1/1 |
| bicakla-olum-tehdidi | 1/1 | 1/1 |
| dugunde-havaya-ates | 1/1 | 0/1 (eksik: TCK 170) |
| tarlaya-tecavuz | 0/1 (eksik: TCK 154) | 0/1 (eksik: TCK 154) |
| cocugu-geri-getirmeme | 1/1 | 1/1 |
| asilsiz-hirsizlik-sucu | 1/1 | 0/1 (eksik: TCK 267) |
| yalan-tanik-istegi | 1/1 | ek soru |
| sahte-hastane-raporu | 1/1 | 1/1 |
| ogulda-esrar | 1/1 | 1/1 |
| trafik-polisine-para | 1/1 | 1/1 |
| polisle-itisme | 1/1 | 1/1 |
| soyunma-odasinda-kamera | 1/1 | 1/1 |
| bicakla-karin-yarasi | 3/3 | 3/3 |
| santiyede-is-kazasi | 1/1 | 1/1 |
| twitterda-hedef-gosterme | 2/2 | 2/2 |
| kasadan-para-alma | 1/2 (eksik: TCK 43) | 0/2 (eksik: TCK 155|TCK 141, TCK 43) |
| hagb-denetim-suresinde-yeni-dava | 1/1 | 1/1 |
| gozalti-suresi | 1/2 (eksik: CMK 154) | ek soru |
| komsu-kavgasinda-uzlastirma | 1/1 | 1/1 |
| karsiliksiz-cek | 1/1* | 1/1 |
| gece-bicakla-gasp | 2/2 | 0/2 (eksik: TCK 148, TCK 149) |
