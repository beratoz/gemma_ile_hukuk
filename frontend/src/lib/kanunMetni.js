// Veri setinde bentler tek satirda durur. Okunur olsun diye "a)", "b)" ve "1."
// ile baslayan her bent ayri satira alinir. Metnin kendisi degismez.
const BENT_BASI = /(?<=[;:,.]\d{0,3})\s+(?=(?:[a-zçğıöşü]|\d{1,2})\)\s|\d{1,2}\.\s+[(A-ZÇĞİÖŞÜ])/gu
const HARFLI_BENT = /^(?:[a-zçğıöşü]|\d{1,2})\)\s/u
const NUMARALI_BENT = /^\d{1,2}\.\s/

export function bentlereBol(metin) {
  return metin.split(BENT_BASI).map((satir) => {
    let duzey = 0
    if (HARFLI_BENT.test(satir)) {
      duzey = 1
    } else if (NUMARALI_BENT.test(satir)) {
      duzey = 2
    }
    return { metin: satir, duzey }
  })
}
