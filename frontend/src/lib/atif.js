// backend/atiflar.py icindeki ATIF_DESENI ile ayni bicimleri tanir:
// "TCK Madde 125/1", "TCK m. 86", "TCK'nın 129. maddesi", "CMK 231/5"
const ATIF_DESENI =
  /(?<![\p{L}\p{N}_])(TCK|CMK|CGTIK)(?:['’]?\s?(?:nın|nin|nun|nün|na|ne|ya|ye|da|de))?\s*(?:madde(?:si)?|md?\.)?\s*(\d{1,3})(?!\d)(?:\s*\/\s*(\d{1,2})(?!\d))?/giu

const ATIF_ADRESI = '#atif/'
const BOLUNMEYEN_DUGUMLER = ['link', 'code', 'inlineCode']

export const KAYNAK_ADLARI = {
  TCK: 'TCK',
  CMK: 'CMK',
  CGTIK: 'İnfaz Tüzüğü',
  TCK_GEREKCE: 'TCK gerekçesi',
  TCK_DOKTRIN: 'TCK doktrin',
}

export const atifAnahtari = ({ kaynak, no, fikra }) => `${kaynak}/${no}${fikra ? `/${fikra}` : ''}`

export const atifYazisi = ({ kaynak, no, fikra }) =>
  `${KAYNAK_ADLARI[kaynak] || kaynak} ${no}${fikra ? `/${fikra}` : ''}`

export function referansiOku(referans) {
  const [kaynak, no] = referans.split(' ')
  return { kaynak, no: Number(no), fikra: null }
}

// Metni duz parcalara ve atiflara boler.
export function metniBol(metin) {
  const parcalar = []
  let konum = 0
  for (const eslesme of metin.matchAll(ATIF_DESENI)) {
    if (eslesme.index > konum) {
      parcalar.push({ metin: metin.slice(konum, eslesme.index) })
    }
    parcalar.push({
      metin: eslesme[0],
      atif: {
        kaynak: eslesme[1].toUpperCase(),
        no: Number(eslesme[2]),
        fikra: eslesme[3] ? Number(eslesme[3]) : null,
      },
    })
    konum = eslesme.index + eslesme[0].length
  }
  if (konum < metin.length) {
    parcalar.push({ metin: metin.slice(konum) })
  }
  return parcalar
}

// Remark eklentisi: metindeki atiflari "#atif/TCK/86/2" baglantisina cevirir.
export function remarkAtif() {
  return function donustur(dugum) {
    if (!dugum.children || BOLUNMEYEN_DUGUMLER.includes(dugum.type)) {
      return
    }
    dugum.children = dugum.children.flatMap((cocuk) => {
      if (cocuk.type !== 'text') {
        donustur(cocuk)
        return [cocuk]
      }
      return metniBol(cocuk.value).map((parca) => {
        const yazi = { type: 'text', value: parca.metin }
        if (!parca.atif) {
          return yazi
        }
        return { type: 'link', url: ATIF_ADRESI + atifAnahtari(parca.atif), children: [yazi] }
      })
    })
  }
}

export function atifAdresiniOku(adres) {
  if (!adres?.startsWith(ATIF_ADRESI)) {
    return null
  }
  const [kaynak, no, fikra] = adres.slice(ATIF_ADRESI.length).split('/')
  return { kaynak, no: Number(no), fikra: fikra ? Number(fikra) : null }
}
