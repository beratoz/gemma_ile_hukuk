import { Link } from 'react-router'
import { atifYazisi, referansiOku } from '../lib/atif'
import { kisaTarih } from '../lib/tarih'

const GOSTERILEN_MADDE = 4

function maddeOzeti(referanslar) {
  const kanunMaddeleri = referanslar.filter((referans) => /^(TCK|CMK) /.test(referans))
  return kanunMaddeleri
    .slice(0, GOSTERILEN_MADDE)
    .map((referans) => atifYazisi(referansiOku(referans)))
    .join(', ')
}

export default function AnalizListesi({ analizler, dosyaGoster = true }) {
  return (
    <ul>
      {analizler.map((analiz) => (
        <li key={analiz.id} className="border-b border-cizgi">
          <Link to={`/analizler/${analiz.id}`} className="group flex items-baseline gap-4 py-3">
            <span className="min-w-0 flex-1">
              <span className="line-clamp-2 font-medium group-hover:text-yesil group-hover:underline group-hover:underline-offset-[3px]">
                {analiz.baslik}
              </span>
              <span className="block truncate text-[0.9375rem] text-soluk">
                {[dosyaGoster && analiz.dosya_adi, maddeOzeti(analiz.referanslar), !analiz.tamamlandi && 'Yarım kaldı']
                  .filter(Boolean)
                  .join(' · ')}
              </span>
            </span>
            <span className="shrink-0 text-[0.9375rem] tabular-nums text-soluk">{kisaTarih(analiz.olusturma)}</span>
          </Link>
        </li>
      ))}
    </ul>
  )
}
