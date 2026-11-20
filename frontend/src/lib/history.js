// Sohbet gecmisi tarayicinin localStorage alaninda tutulur (sunucuya gitmez).
export const GECMIS_ANAHTARI = 'tck-hukuk-chat-v1'
export const KAYIT_ANAHTARI = 'tck-hukuk-save-enabled'
export const MAKS_MESAJ = 100

const GECERLI_ROLLER = ['user', 'assistant', 'error']

export function mesajlariYukle() {
  try {
    if (localStorage.getItem(KAYIT_ANAHTARI) === 'off') {
      return []
    }

    const kayitli = JSON.parse(localStorage.getItem(GECMIS_ANAHTARI) || '[]')
    if (!Array.isArray(kayitli)) {
      return []
    }

    const gecerliMesajlar = kayitli.filter(
      (mesaj) => mesaj && typeof mesaj.content === 'string' && GECERLI_ROLLER.includes(mesaj.role),
    )

    return gecerliMesajlar.slice(-MAKS_MESAJ).map((mesaj) => ({
      ...mesaj,
      id: mesaj.id || crypto.randomUUID(),
      status: mesaj.status === 'streaming' ? 'incomplete' : mesaj.status,
    }))
  } catch {
    return []
  }
}

export function kayitTercihiniYukle() {
  try {
    return localStorage.getItem(KAYIT_ANAHTARI) !== 'off'
  } catch {
    return false
  }
}
