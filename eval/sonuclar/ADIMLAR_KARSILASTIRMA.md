# İyileştirme adımları — Gemma 4 12B

Aynı 6 soru × 2, E5 embedding, Gemma 4 12B (düşünerek mütalaa, sıcaklık 0.1). gemma4-12b = adim-0.

## Modeller

- **gemma4-12b**: `intfloat/multilingual-e5-base` — koleksiyon `tck_koleksiyonu_e5`, LLM `gemma-4-12b-it-qat`, düşünme: kavram çıkarma `none`, mütalaa `varsayılan` (sıcaklık 0.1), 2026-12-04T16:52:38
- **adim1-12b**: `intfloat/multilingual-e5-base` — koleksiyon `tck_koleksiyonu_e5`, LLM `gemma-4-12b-it-qat`, düşünme: kavram çıkarma `none`, mütalaa `varsayılan` (sıcaklık 0.1), 2026-12-04T17:34:48
- **adim2-12b**: `intfloat/multilingual-e5-base` — koleksiyon `tck_koleksiyonu_e5`, LLM `gemma-4-12b-it-qat`, düşünme: kavram çıkarma `none`, mütalaa `varsayılan` (sıcaklık 0.1), 2026-12-04T17:53:17
- **adim3-12b**: `intfloat/multilingual-e5-base` — koleksiyon `tck_koleksiyonu_e5`, LLM `gemma-4-12b-it-qat`, düşünme: kavram çıkarma `none`, mütalaa `varsayılan` (sıcaklık 0.1), 2026-12-04T18:17:39
- **adim4-son-12b**: `intfloat/multilingual-e5-base` — koleksiyon `tck_koleksiyonu_e5`, LLM `gemma-4-12b-it-qat`, düşünme: kavram çıkarma `none`, mütalaa `varsayılan` (sıcaklık 0.1), 2026-12-04T19:09:18
- **adim5-12b**: `intfloat/multilingual-e5-base` — koleksiyon `tck_koleksiyonu_e5`, LLM `gemma-4-12b-it-qat`, düşünme: kavram çıkarma `none`, mütalaa `varsayılan` (sıcaklık 0.1), 2026-12-04T21:37:36

## Özet

| | gemma4-12b | adim1-12b | adim2-12b | adim3-12b | adim4-son-12b | adim5-12b |
|---|---|---|---|---|---|---|
| Kaynak kapsaması | 26/40 = 65% | 28/40 = 70% | 40/40 = 100% | 40/40 = 100% | 40/40 = 100% | 40/40 = 100% |
| Yanıtta atıf | 28/40 = 70% | 27/40 = 68% | 39/40 = 98% | 37/40 = 92% | 38/40 = 95% | 37/40 = 92% |
| Ortalama süre (sn) | 56.7 | 58.5 | 55.4 | 63.4 | 66.6 | 62.8 |
| Hatalı deneme | 0 | 0 | 0 | 0 | 0 | 0 |
| Otomatik kontrol uyarısı | 0 | 0 | 1 | 2 | 0 | 0 |
| Ek soru (kapsamaya katılmadı) | 0 | 0 | 0 | 0 | 0 | 0 |

## Soru bazında kaynak kapsaması (deneme 1 / deneme 2 …)

Kaynak kapsaması: beklenen madde aramanın getirdiği kaynaklarda var mı (gerekçe ve doktrin kaydı da o maddeye sayılır). Yanıtta atıf: mütalaada o maddeye atıf yapılmış mı.

`*` = sistem netleştirme sorusu sordu, sabit ek bilgiyle yanıtlandı.

| | gemma4-12b | adim1-12b | adim2-12b | adim3-12b | adim4-son-12b | adim5-12b |
|---|---|---|---|---|---|---|
| kavga-kufur-tokat | 3/4 / 3/4 (eksik: TCK 129) | 3/4 / 3/4 (eksik: TCK 129) | 4/4 / 4/4 | 4/4 / 4/4 | 4/4 / 4/4 | 4/4 / 4/4 |
| gece-konut-hirsizlik | 4/5 / 4/5 (eksik: TCK 143) | 4/5 / 4/5 (eksik: TCK 143) | 5/5 / 5/5 | 5/5 / 5/5 | 5/5 / 5/5 | 5/5 / 5/5 |
| fotograf-santaj | 1/3 / 1/3 (eksik: TCK 106, TCK 107) | 1/3 / 3/3 (eksik: TCK 107, TCK 134) | 3/3 / 3/3 | 3/3 / 3/3 | 3/3 / 3/3 | 3/3 / 3/3 |
| internet-dolandiricilik | 2/2 / 2/2 | 2/2 / 2/2 | 2/2 / 2/2 | 2/2 / 2/2 | 2/2 / 2/2 | 2/2 / 2/2 |
| mesru-savunma-baston | 2/4 / 2/4 (eksik: TCK 27, TCK 87) | 2/4 / 2/4 (eksik: TCK 27, TCK 87) | 4/4 / 4/4 | 4/4 / 4/4 | 4/4 / 4/4 | 4/4 / 4/4 |
| hagb-ilk-suc | 1/2 / 1/2 (eksik: TCK 51) | 1/2 / 1/2* (eksik: TCK 51) | 2/2 / 2/2 | 2/2 / 2/2 | 2/2 / 2/2 | 2/2 / 2/2 |
