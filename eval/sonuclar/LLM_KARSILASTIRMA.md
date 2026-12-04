# LLM karşılaştırması

Aynı sorular, aynı embedding (E5); yalnızca LLM değişiyor (ikisi de düşünme açık).

## Modeller

- **e5-base**: `intfloat/multilingual-e5-base` — koleksiyon `tck_koleksiyonu_e5`, LLM `google/gemma-4-e2b`, düşünme: kavram çıkarma `none`, mütalaa `varsayılan`, 2026-12-04T14:55:24
- **gemma4-12b**: `intfloat/multilingual-e5-base` — koleksiyon `tck_koleksiyonu_e5`, LLM `gemma-4-12b-it-qat`, düşünme: kavram çıkarma `none`, mütalaa `varsayılan`, 2026-12-04T16:52:38

## Özet

| | e5-base | gemma4-12b |
|---|---|---|
| Kaynak kapsaması | 27/40 = 68% | 26/40 = 65% |
| Yanıtta atıf | 26/40 = 65% | 28/40 = 70% |
| Ortalama süre (sn) | 19.5 | 56.7 |
| Hatalı deneme | 0 | 0 |
| Otomatik kontrol uyarısı | 0 | 0 |
| Ek soru (kapsamaya katılmadı) | 0 | 0 |

## Soru bazında kaynak kapsaması (deneme 1 / deneme 2 …)

Kaynak kapsaması: beklenen madde aramanın getirdiği kaynaklarda var mı (gerekçe ve doktrin kaydı da o maddeye sayılır). Yanıtta atıf: mütalaada o maddeye atıf yapılmış mı.

`*` = sistem netleştirme sorusu sordu, sabit ek bilgiyle yanıtlandı.

| | e5-base | gemma4-12b |
|---|---|---|
| kavga-kufur-tokat | 2/4 / 3/4 (eksik: TCK 129, TCK 29) | 3/4 / 3/4 (eksik: TCK 129) |
| gece-konut-hirsizlik | 4/5 / 4/5 (eksik: TCK 143) | 4/5 / 4/5 (eksik: TCK 143) |
| fotograf-santaj | 3/3 / 3/3 | 1/3 / 1/3 (eksik: TCK 106, TCK 107) |
| internet-dolandiricilik | 2/2 / 2/2 | 2/2 / 2/2 |
| mesru-savunma-baston | 1/4 / 1/4 (eksik: TCK 27, TCK 86, TCK 87) | 2/4 / 2/4 (eksik: TCK 27, TCK 87) |
| hagb-ilk-suc | 1/2* / 1/2* (eksik: TCK 51) | 1/2 / 1/2 (eksik: TCK 51) |
