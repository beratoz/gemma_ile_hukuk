import { KAYNAK_ADLARI } from '../lib/atif'

export default function AramaSonuclari({ sonuclar, sec, secili }) {
  return (
    <ul>
      {sonuclar.map((sonuc) => {
        const seciliMi = secili && secili.kaynak === sonuc.kaynak && secili.no === sonuc.no
        return (
          <li key={`${sonuc.kaynak}-${sonuc.no}`} className="border-b border-cizgi last:border-0">
            <button
              type="button"
              onClick={() => sec({ kaynak: sonuc.kaynak, no: sonuc.no, fikra: sonuc.fikra })}
              aria-current={seciliMi || undefined}
              className={`w-full rounded px-2 py-2.5 text-left hover:bg-yesil-acik ${seciliMi ? 'bg-yesil-acik' : ''}`}
            >
              <span className="font-medium">
                {KAYNAK_ADLARI[sonuc.kaynak]} {sonuc.no}
                {sonuc.fikra && `/${sonuc.fikra}`} <span className="font-normal">{sonuc.baslik}</span>
              </span>
              {sonuc.degisti && <span className="text-sm text-uyari"> · sonradan değişti</span>}
              <span className="mt-0.5 line-clamp-2 text-[0.9375rem] text-soluk">{sonuc.alinti}</span>
            </button>
          </li>
        )
      })}
    </ul>
  )
}
