import { useMaddePaneli } from '../durum/baglamlar'
import { atifYazisi } from '../lib/atif'

const DURUM_STILLERI = {
  kaynakli: 'text-yesil decoration-yesil/40 hover:decoration-yesil',
  kaynak_disi: 'text-uyari decoration-uyari/60 decoration-dashed',
  veride_yok: 'text-uyari decoration-uyari/60 decoration-dashed',
  gecersiz: 'text-hata decoration-hata decoration-wavy',
}

const DURUM_IPUCLARI = {
  kaynak_disi: 'Modele verilen kaynaklar arasında değildi',
  veride_yok: 'Metni veri setinde yok',
  gecersiz: 'Kanunda böyle bir madde veya fıkra yok',
}

// Madde atfi. Tiklaninca kanun metni yan panelde acilir.
export default function AtifBaglantisi({ atif, durum = 'kaynakli', children }) {
  const { ac } = useMaddePaneli()
  return (
    <button
      type="button"
      onClick={() => ac(atif)}
      title={DURUM_IPUCLARI[durum]}
      className={`inline cursor-pointer text-left font-medium underline underline-offset-[3px] ${DURUM_STILLERI[durum]}`}
    >
      {children || atifYazisi(atif)}
    </button>
  )
}
