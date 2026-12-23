# Adım 4 taslakları ve sıcaklık (Gemma 4 12B)

Aynı 6 soru × 2. adim4-12b: ilk taslak (ayrı 5. Kusurluluk adımı), sıcaklık 0.1; adim4-12b-t1: aynı taslak, sıcaklık 1.0 / top_p 0.95 / top_k 64; adim4-son-12b: kusurluluk 4. adımın içinde (seçilen son hal); adim4-alternatif-kurali-12b: son hal + 'alternatif değerlendirme' yasağı (geri alındı).

## Modeller

- **adim3-12b**: `intfloat/multilingual-e5-base` — koleksiyon `tck_koleksiyonu_e5`, LLM `gemma-4-12b-it-qat`, düşünme: kavram çıkarma `none`, mütalaa `varsayılan` (sıcaklık 0.1), 2026-12-04T18:17:39
- **adim4-12b**: `intfloat/multilingual-e5-base` — koleksiyon `tck_koleksiyonu_e5`, LLM `gemma-4-12b-it-qat`, düşünme: kavram çıkarma `none`, mütalaa `varsayılan` (sıcaklık 0.1), 2026-12-04T18:40:46
- **adim4-12b-t1**: `intfloat/multilingual-e5-base` — koleksiyon `tck_koleksiyonu_e5`, LLM `gemma-4-12b-it-qat`, düşünme: kavram çıkarma `none`, mütalaa `varsayılan` (sıcaklık 1.0, top_p 0.95, top_k 64), 2026-12-04T18:53:34
- **adim4-son-12b**: `intfloat/multilingual-e5-base` — koleksiyon `tck_koleksiyonu_e5`, LLM `gemma-4-12b-it-qat`, düşünme: kavram çıkarma `none`, mütalaa `varsayılan` (sıcaklık 0.1), 2026-12-04T19:09:18
- **adim4-alternatif-kurali-12b**: `intfloat/multilingual-e5-base` — koleksiyon `tck_koleksiyonu_e5`, LLM `gemma-4-12b-it-qat`, düşünme: kavram çıkarma `none`, mütalaa `varsayılan` (sıcaklık 0.1), 2026-12-04T19:23:55

## Özet

| | adim3-12b | adim4-12b | adim4-12b-t1 | adim4-son-12b | adim4-alternatif-kurali-12b |
|---|---|---|---|---|---|
| Kaynak kapsaması | 40/40 = 100% | 40/40 = 100% | 40/40 = 100% | 40/40 = 100% | 40/40 = 100% |
| Yanıtta atıf | 37/40 = 92% | 36/40 = 90% | 39/40 = 98% | 38/40 = 95% | 37/40 = 92% |
| Ortalama süre (sn) | 63.4 | 62.7 | 69.8 | 66.6 | 66.0 |
| Hatalı deneme | 0 | 0 | 0 | 0 | 0 |
| Otomatik kontrol uyarısı | 2 | 0 | 1 | 0 | 0 |
| Ek soru (kapsamaya katılmadı) | 0 | 0 | 0 | 0 | 0 |

## Soru bazında kaynak kapsaması (deneme 1 / deneme 2 …)

Kaynak kapsaması: beklenen madde aramanın getirdiği kaynaklarda var mı (gerekçe ve doktrin kaydı da o maddeye sayılır). Yanıtta atıf: mütalaada o maddeye atıf yapılmış mı.

`*` = sistem netleştirme sorusu sordu, sabit ek bilgiyle yanıtlandı.

| | adim3-12b | adim4-12b | adim4-12b-t1 | adim4-son-12b | adim4-alternatif-kurali-12b |
|---|---|---|---|---|---|
| kavga-kufur-tokat | 4/4 / 4/4 | 4/4 / 4/4 | 4/4 / 4/4 | 4/4 / 4/4 | 4/4 / 4/4 |
| gece-konut-hirsizlik | 5/5 / 5/5 | 5/5 / 5/5 | 5/5 / 5/5 | 5/5 / 5/5 | 5/5 / 5/5 |
| fotograf-santaj | 3/3 / 3/3 | 3/3 / 3/3 | 3/3 / 3/3 | 3/3 / 3/3 | 3/3 / 3/3 |
| internet-dolandiricilik | 2/2 / 2/2 | 2/2 / 2/2 | 2/2 / 2/2 | 2/2 / 2/2 | 2/2 / 2/2 |
| mesru-savunma-baston | 4/4 / 4/4 | 4/4 / 4/4 | 4/4 / 4/4 | 4/4 / 4/4 | 4/4 / 4/4 |
| hagb-ilk-suc | 2/2 / 2/2 | 2/2 / 2/2 | 2/2 / 2/2 | 2/2 / 2/2 | 2/2 / 2/2 |
