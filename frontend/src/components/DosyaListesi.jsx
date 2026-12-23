import { Link } from 'react-router'
import { kalanGun, kalanGunMetni } from '../lib/tarih'

export default function DosyaListesi({ dosyalar }) {
  return (
    <ul>
      {dosyalar.map((dosya) => (
        <li key={dosya.id} className="border-b border-cizgi">
          <Link to={`/dosyalar/${dosya.id}`} className="group flex items-baseline gap-4 py-3">
            <span className="min-w-0 flex-1">
              <span className="block truncate font-medium group-hover:text-yesil group-hover:underline group-hover:underline-offset-[3px]">
                {dosya.ad}
              </span>
              <span className="block truncate text-[0.9375rem] text-soluk">
                {[dosya.esas_no, dosya.mahkeme, dosya.muvekkil, dosya.asama].filter(Boolean).join(' · ') ||
                  'Bilgi girilmedi'}
              </span>
            </span>
            {dosya.siradaki_sure && !dosya.kapali && (
              <span className="shrink-0 text-[0.9375rem] text-soluk">
                {kalanGunMetni(kalanGun(dosya.siradaki_sure))}
              </span>
            )}
          </Link>
        </li>
      ))}
    </ul>
  )
}
