// Eski surumle ayni anahtar: kullanicinin "kaydetme" secimi korunur.
const KAYIT_ANAHTARI = 'tck-hukuk-save-enabled'

export function otomatikKayitAcikMi() {
  try {
    return localStorage.getItem(KAYIT_ANAHTARI) !== 'off'
  } catch {
    return true
  }
}

export function otomatikKaydiAyarla(acik) {
  try {
    localStorage.setItem(KAYIT_ANAHTARI, acik ? 'on' : 'off')
  } catch {
    // Depolama kapaliysa secim yalnizca bu oturumda gecerlidir.
  }
}
