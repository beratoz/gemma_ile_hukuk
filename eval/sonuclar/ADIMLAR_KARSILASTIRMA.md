# İyileştirme adımları karşılaştırması

Aynı 6 soru × 2, aynı embedding (E5) ve LLM (Gemma 4 12B); yalnızca kod adımı değişiyor.

## Modeller

- **gemma4-12b**: `intfloat/multilingual-e5-base` — koleksiyon `tck_koleksiyonu_e5`, LLM `gemma-4-12b-it-qat`, düşünme: kavram çıkarma `none`, mütalaa `varsayılan`, 2026-12-04T16:52:38
- **adim1-12b**: `intfloat/multilingual-e5-base` — koleksiyon `tck_koleksiyonu_e5`, LLM `gemma-4-12b-it-qat`, düşünme: kavram çıkarma `none`, mütalaa `varsayılan`, 2026-12-04T17:34:48

## Özet

| | gemma4-12b | adim1-12b |
|---|---|---|
| Kaynak kapsaması | 26/40 = 65% | 28/40 = 70% |
| Yanıtta atıf | 28/40 = 70% | 27/40 = 68% |
| Ortalama süre (sn) | 56.7 | 58.5 |
| Hatalı deneme | 0 | 0 |
| Otomatik kontrol uyarısı | 0 | 0 |
| Ek soru (kapsamaya katılmadı) | 0 | 0 |

## Soru bazında kaynak kapsaması (deneme 1 / deneme 2 …)

Kaynak kapsaması: beklenen madde aramanın getirdiği kaynaklarda var mı (gerekçe ve doktrin kaydı da o maddeye sayılır). Yanıtta atıf: mütalaada o maddeye atıf yapılmış mı.

`*` = sistem netleştirme sorusu sordu, sabit ek bilgiyle yanıtlandı.

| | gemma4-12b | adim1-12b |
|---|---|---|
| kavga-kufur-tokat | 3/4 / 3/4 (eksik: TCK 129) | 3/4 / 3/4 (eksik: TCK 129) |
| gece-konut-hirsizlik | 4/5 / 4/5 (eksik: TCK 143) | 4/5 / 4/5 (eksik: TCK 143) |
| fotograf-santaj | 1/3 / 1/3 (eksik: TCK 106, TCK 107) | 1/3 / 3/3 (eksik: TCK 107, TCK 134) |
| internet-dolandiricilik | 2/2 / 2/2 | 2/2 / 2/2 |
| mesru-savunma-baston | 2/4 / 2/4 (eksik: TCK 27, TCK 87) | 2/4 / 2/4 (eksik: TCK 27, TCK 87) |
| hagb-ilk-suc | 1/2 / 1/2 (eksik: TCK 51) | 1/2 / 1/2* (eksik: TCK 51) |
