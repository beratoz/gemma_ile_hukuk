const MADDE_REFERANSI = /(TCK|CMK|CGTIK|TCK_GEREKCE|TCK_DOKTRIN)\s+Madde\s+(\d+(?:\/\d+)?)/gi

// Mutalaada gecen madde referanslarini ilk gorulme sirasiyla, tekrarsiz dondurur.
// Ornek: "TCK Madde 151'e gore... CMK Madde 91 uyarinca" -> ["TCK 151", "CMK 91"]
export function kullanilanMaddeleriBul(metin) {
  if (!metin) {
    return []
  }

  const maddeler = []
  for (const eslesme of metin.matchAll(MADDE_REFERANSI)) {
    const madde = `${eslesme[1].toUpperCase()} ${eslesme[2]}`
    if (!maddeler.includes(madde)) {
      maddeler.push(madde)
    }
  }
  return maddeler
}
