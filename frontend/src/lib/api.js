// API adresi: VITE_API_URL analiz ucunu gosterir (".../api/v1/analyze"); panel uclari ayni koktedir.
export const ANALIZ_ADRESI = import.meta.env?.VITE_API_URL || 'http://localhost:8000/api/v1/analyze'
export const API_KOKU = ANALIZ_ADRESI.replace(/\/analyze\/?$/, '')

const BAGLANTI_HATASI = 'Sunucuya ulaşılamadı. API’nin çalıştığını kontrol edip yeniden deneyin.'

// Kanun metni oturum boyunca degismez; ayni madde ikinci kez istenmez.
const mevzuatOnbellegi = new Map()

export function hataMetni(yanit, govde) {
  if (typeof govde?.detail === 'string') {
    return govde.detail
  }
  if (Array.isArray(govde?.detail)) {
    return 'Girilen bilgilerden biri geçerli değil. Alanları kontrol edin.'
  }
  return `Sunucu hatası: HTTP ${yanit.status}`
}

async function istekGonder(yontem, yol, govde, sinyal) {
  let yanit
  try {
    yanit = await fetch(API_KOKU + yol, {
      method: yontem,
      signal: sinyal,
      headers: govde === undefined ? undefined : { 'Content-Type': 'application/json' },
      body: govde === undefined ? undefined : JSON.stringify(govde),
    })
  } catch (hata) {
    if (hata.name === 'AbortError') {
      throw hata
    }
    throw new Error(BAGLANTI_HATASI, { cause: hata })
  }

  if (yanit.status === 204) {
    return null
  }
  const veri = await yanit.json().catch(() => null)
  if (!yanit.ok) {
    const hata = new Error(hataMetni(yanit, veri))
    hata.durum = yanit.status
    throw hata
  }
  return veri
}

function onbellegeAlinirMi(yol) {
  return yol.startsWith('/mevzuat/') && !yol.startsWith('/mevzuat/ara')
}

export const api = {
  async al(yol, sinyal) {
    if (mevzuatOnbellegi.has(yol)) {
      return mevzuatOnbellegi.get(yol)
    }
    const veri = await istekGonder('GET', yol, undefined, sinyal)
    if (onbellegeAlinirMi(yol)) {
      mevzuatOnbellegi.set(yol, veri)
    }
    return veri
  },
  ekle: (yol, govde) => istekGonder('POST', yol, govde),
  guncelle: (yol, govde) => istekGonder('PATCH', yol, govde),
  koy: (yol) => istekGonder('PUT', yol),
  sil: (yol) => istekGonder('DELETE', yol),
}
