// Panelde gosterilen analiz adimlari; kodlar backend/pipeline.py'deki "adim" alanidir.
export const ADIMLAR = [
  { kod: 'kavram', ad: 'Olay hukuki kavramlara çevriliyor', bitti: 'Olay hukuki kavramlara çevrildi', yapan: 'Dil modeli' },
  { kod: 'arama', ad: 'Kanun kaynakları aranıyor', bitti: 'Kanun kaynakları arandı', yapan: 'Arama' },
  { kod: 'kapsam', ad: 'Atlanan suç var mı bakılıyor', bitti: 'Atlanan suç kontrol edildi', yapan: 'Dil modeli' },
  { kod: 'mutalaa', ad: 'Mütalaa yazılıyor', bitti: 'Mütalaa yazıldı', yapan: 'Dil modeli' },
  { kod: 'denetim', ad: 'Atıflar denetleniyor', bitti: 'Atıflar kanunla karşılaştırıldı', yapan: 'Kural' },
]

// durum: calisiyor | ek_soru | tamam | yetersiz | hata | durduruldu
export function yeniAnaliz(istek, zaman) {
  return {
    ...istek,
    durum: 'calisiyor',
    baslangic: zaman,
    bitis: null,
    adim: 'sira',
    adimBaslangiclari: {},
    kavramlar: [],
    referanslar: [],
    mutalaa: '',
    atiflar: null,
    kaynaksizAraliklar: [],
    model: '',
    sorulan: '',
    hata: '',
    kayit: null,
    kayitHatasi: '',
    goruldu: false,
  }
}

export function analizIndirgeyici(analiz, olay) {
  if (olay.tur === 'basla') {
    return yeniAnaliz(olay.istek, olay.zaman)
  }
  if (!analiz) {
    return analiz
  }

  switch (olay.tur) {
    case 'ilerleme':
      return {
        ...analiz,
        adim: olay.adim,
        adimBaslangiclari: { ...analiz.adimBaslangiclari, [olay.adim]: olay.zaman },
      }
    case 'kaynaklar':
      return { ...analiz, kavramlar: olay.kavramlar, referanslar: olay.referanslar }
    case 'parca':
      return { ...analiz, mutalaa: analiz.mutalaa + olay.metin }
    case 'sonuc':
      return sonucuIsle(analiz, olay.sonuc, olay.zaman)
    case 'hata':
      return { ...analiz, durum: olay.durduruldu ? 'durduruldu' : 'hata', hata: olay.mesaj, bitis: olay.zaman }
    case 'kaydedildi':
      return { ...analiz, kayit: olay.kayit, kayitHatasi: '' }
    case 'goruldu':
      return { ...analiz, goruldu: true }
    case 'kayit_hatasi':
      return { ...analiz, kayitHatasi: olay.mesaj }
    default:
      return analiz
  }
}

function sonucuIsle(analiz, sonuc, zaman) {
  const ortak = {
    ...analiz,
    bitis: zaman,
    kavramlar: sonuc.cikarilan_kavramlar,
    referanslar: sonuc.bulunan_madde_numaralari,
  }
  if (sonuc.ek_soru) {
    return { ...ortak, durum: 'ek_soru', sorulan: sonuc.ek_soru }
  }
  if (!sonuc.model) {
    return { ...ortak, durum: 'yetersiz', mutalaa: sonuc.mutalaa }
  }
  return {
    ...ortak,
    durum: 'tamam',
    mutalaa: sonuc.mutalaa,
    atiflar: sonuc.atiflar,
    kaynaksizAraliklar: sonuc.kaynaksiz_araliklar,
    model: sonuc.model,
  }
}

// API'nin POST /analizler govdesi
export function kayitGovdesi(analiz) {
  return {
    dosya_id: analiz.dosyaId || null,
    soru: analiz.soru,
    ek_soru: analiz.ekSoru || '',
    ek_bilgi: analiz.ekBilgi || '',
    mutalaa: analiz.mutalaa,
    kavramlar: analiz.kavramlar,
    referanslar: analiz.referanslar,
    kaynaksiz_araliklar: analiz.kaynaksizAraliklar,
    model: analiz.model,
    tamamlandi: analiz.durum === 'tamam',
  }
}
