// Onceki surum analizleri tarayicida sohbet olarak tutuyordu. Bu dosya onlari
// panel kaydina cevirir; eski kayit silinmez.
const GECMIS_ANAHTARI = 'tck-hukuk-chat-v1'
const AKTARIM_ANAHTARI = 'tck-hukuk-ice-aktarildi'

const MAKS_SORU = 2000
const MAKS_EK_BILGI = 1200

export function mesajlariAnalizeCevir(mesajlar) {
  const analizler = []
  let soru = ''
  let bekleyenEkSoru = null

  for (const mesaj of mesajlar) {
    if (typeof mesaj?.content !== 'string') {
      continue
    }
    if (mesaj.role === 'user') {
      soru = mesaj.content
      continue
    }
    if (mesaj.role !== 'assistant') {
      continue
    }
    if (mesaj.clarification) {
      bekleyenEkSoru = mesaj.clarification
      continue
    }

    const referanslar = mesaj.meta?.bulunan_madde_numaralari || []
    const tamMi = mesaj.status === undefined || mesaj.status === 'complete'
    if (tamMi && mesaj.content && soru && referanslar.length) {
      const olay = bekleyenEkSoru ? bekleyenEkSoru.originalQuestion : soru
      analizler.push({
        soru: olay.slice(0, MAKS_SORU),
        ek_soru: bekleyenEkSoru?.question || '',
        ek_bilgi: bekleyenEkSoru ? soru.slice(0, MAKS_EK_BILGI) : '',
        mutalaa: mesaj.content,
        kavramlar: mesaj.meta?.cikarilan_kavramlar || [],
        referanslar,
      })
    }
    bekleyenEkSoru = null
  }
  return analizler
}

export function eskiAnalizleriYukle() {
  try {
    if (localStorage.getItem(AKTARIM_ANAHTARI)) {
      return []
    }
    const mesajlar = JSON.parse(localStorage.getItem(GECMIS_ANAHTARI) || '[]')
    return Array.isArray(mesajlar) ? mesajlariAnalizeCevir(mesajlar) : []
  } catch {
    return []
  }
}

export function aktarimiBitir() {
  try {
    localStorage.setItem(AKTARIM_ANAHTARI, '1')
  } catch {
    // Depolama kapaliysa oneri sonraki acilista yeniden gorunur.
  }
}
