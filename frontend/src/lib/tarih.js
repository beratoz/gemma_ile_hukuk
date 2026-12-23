const GUN_MS = 86_400_000

const uzunBicim = new Intl.DateTimeFormat('tr-TR', { day: 'numeric', month: 'long', year: 'numeric' })
const gunluBicim = new Intl.DateTimeFormat('tr-TR', { day: 'numeric', month: 'long', year: 'numeric', weekday: 'long' })
const kisaBicim = new Intl.DateTimeFormat('tr-TR', { day: 'numeric', month: 'short', year: 'numeric' })

// "2026-12-24" yerel gun olarak okunur; new Date("2026-12-24") UTC sayar ve gun kayabilir.
export function gunuOku(metin) {
  const [yil, ay, gun] = metin.slice(0, 10).split('-').map(Number)
  return new Date(yil, ay - 1, gun)
}

export function bugunMetni(simdi = new Date()) {
  const iki = (sayi) => String(sayi).padStart(2, '0')
  return `${simdi.getFullYear()}-${iki(simdi.getMonth() + 1)}-${iki(simdi.getDate())}`
}

export const uzunTarih = (metin) => uzunBicim.format(gunuOku(metin))
export const gunluTarih = (metin) => gunluBicim.format(gunuOku(metin))
export const kisaTarih = (metin) => kisaBicim.format(gunuOku(metin))

export function kalanGun(sonGun, simdi = new Date()) {
  const bugun = gunuOku(bugunMetni(simdi))
  return Math.round((gunuOku(sonGun) - bugun) / GUN_MS)
}

export function kalanGunMetni(gun) {
  if (gun === 0) {
    return 'Bugün son gün'
  }
  if (gun === 1) {
    return 'Yarın son gün'
  }
  return gun > 0 ? `${gun} gün kaldı` : `${-gun} gün geçti`
}

export function gecenSure(saniye) {
  const dakika = Math.floor(saniye / 60)
  const kalan = Math.floor(saniye % 60)
  return dakika ? `${dakika} dk ${kalan} sn` : `${kalan} sn`
}
