import { useEffect, useState } from 'react'
import { Link, NavLink, Outlet, useLocation } from 'react-router'
import { BookOpen, CalendarClock, FileText, FolderOpen, House, Search } from 'lucide-react'
import { useAnaliz, useMaddePaneli } from '../durum/baglamlar'
import { kisaTarih } from '../lib/tarih'
import { useVeri } from '../lib/useVeri'
import HizliArama from './HizliArama'
import MaddePaneli from './MaddePaneli'

const DURUM_YENILEME_MS = 60_000

const MENU = [
  { yol: '/', ad: 'Ana sayfa', ikon: House },
  { yol: '/analizler', ad: 'Analizler', ikon: FileText },
  { yol: '/dosyalar', ad: 'Dosyalar', ikon: FolderOpen },
  { yol: '/mevzuat', ad: 'Mevzuat', ikon: BookOpen },
  { yol: '/sureler', ad: 'Süreler', ikon: CalendarClock },
]

const ANALIZ_DURUM_METINLERI = {
  calisiyor: 'Analiz sürüyor',
  ek_soru: 'Analiz yanıtınızı bekliyor',
  tamam: 'Analiz hazır',
  yetersiz: 'Analiz için bilgi eksik',
  hata: 'Analiz tamamlanamadı',
  durduruldu: 'Analiz durduruldu',
}

function SistemDurumu() {
  const { veri: saglik, hata, yenile } = useVeri('/health')
  const { veri: mevzuat } = useVeri('/mevzuat/durum')

  useEffect(() => {
    const sayac = setInterval(yenile, DURUM_YENILEME_MS)
    return () => clearInterval(sayac)
  }, [yenile])

  let baglanti = { metin: 'Bağlantı denetleniyor…', renk: 'bg-cizgi' }
  if (hata) {
    baglanti = { metin: 'API’ye ulaşılamıyor', renk: 'bg-hata' }
  } else if (saglik && !saglik.lm_studio_reachable) {
    baglanti = { metin: 'LM Studio kapalı; analiz yapılamaz', renk: 'bg-hata' }
  } else if (saglik) {
    baglanti = { metin: `LM Studio açık: ${mevzuat?.model.split('/').at(-1) || 'yerel model'}`, renk: 'bg-yesil' }
  }

  return (
    <div className="space-y-1.5 text-sm text-soluk">
      <p className="flex items-start gap-2" role="status">
        <span className={`mt-[0.4rem] size-2 shrink-0 rounded-full ${baglanti.renk}`} aria-hidden="true" />
        {baglanti.metin}
      </p>
      {mevzuat && <p>Mevzuat metinleri {kisaTarih(mevzuat.veri_tarihi)} tarihli</p>}
      <p>Eğitim amaçlıdır; hukuki danışmanlık yerine geçmez.</p>
    </div>
  )
}

function AnalizBildirimi() {
  const { analiz } = useAnaliz()
  const { pathname } = useLocation()
  if (!analiz || analiz.goruldu || pathname === '/analiz') {
    return null
  }
  return (
    <Link
      to="/analiz"
      className="flex items-center gap-2 rounded bg-yesil px-3 py-2 text-[0.9375rem] font-medium text-white hover:bg-yesil-koyu"
    >
      <span className={`size-2 rounded-full bg-white ${analiz.durum === 'calisiyor' ? 'suruyor' : ''}`} aria-hidden="true" />
      {ANALIZ_DURUM_METINLERI[analiz.durum]}
    </Link>
  )
}

function YanMenu({ aramayiAc }) {
  return (
    <aside className="yazdirma-gizle sticky top-0 hidden h-dvh flex-col gap-5 overflow-y-auto border-r border-cizgi px-4 py-5 lg:flex">
      <Link to="/" className="px-2 text-lg font-semibold leading-tight">
        TCK Hukuk Asistanı
      </Link>
      <button
        type="button"
        onClick={aramayiAc}
        className="flex items-center gap-2 rounded border border-cizgi bg-kagit px-3 py-2 text-left text-[0.9375rem] text-soluk hover:border-yesil"
      >
        <Search size={16} aria-hidden="true" />
        <span className="flex-1">Madde ara</span>
        <kbd className="font-sans text-sm">Ctrl K</kbd>
      </button>
      <nav aria-label="Ana menü">
        <ul className="space-y-0.5">
          {MENU.map(({ yol, ad, ikon: Ikon }) => (
            <li key={yol}>
              <NavLink
                to={yol}
                end={yol === '/'}
                className={({ isActive }) =>
                  `flex items-center gap-3 rounded px-3 py-2 ${isActive ? 'bg-yesil-acik font-semibold text-yesil-koyu' : 'hover:bg-yesil-acik/60'}`
                }
              >
                <Ikon size={18} aria-hidden="true" />
                {ad}
              </NavLink>
            </li>
          ))}
        </ul>
      </nav>
      <AnalizBildirimi />
      <div className="mt-auto px-2">
        <SistemDurumu />
      </div>
    </aside>
  )
}

function MobilUst({ aramayiAc }) {
  return (
    <header className="yazdirma-gizle border-b border-cizgi px-4 py-2 lg:hidden">
      <div className="flex items-center justify-between gap-3">
        <Link to="/" className="font-semibold">
          TCK Hukuk Asistanı
        </Link>
        <button
          type="button"
          onClick={aramayiAc}
          className="flex min-h-11 items-center gap-2 rounded border border-cizgi bg-kagit px-3 text-[0.9375rem] text-soluk"
        >
          <Search size={16} aria-hidden="true" />
          Madde ara
        </button>
      </div>
      <div className="mt-2 empty:hidden">
        <AnalizBildirimi />
      </div>
    </header>
  )
}

function MobilAlt() {
  return (
    <nav
      aria-label="Ana menü"
      className="yazdirma-gizle fixed inset-x-0 bottom-0 z-20 border-t border-cizgi bg-kagit pb-[env(safe-area-inset-bottom)] lg:hidden"
    >
      <ul className="grid grid-cols-5">
        {MENU.map(({ yol, ad, ikon: Ikon }) => (
          <li key={yol}>
            <NavLink
              to={yol}
              end={yol === '/'}
              className={({ isActive }) =>
                `flex min-h-14 flex-col items-center justify-center gap-0.5 text-[0.8125rem] ${isActive ? 'font-semibold text-yesil' : 'text-soluk'}`
              }
            >
              <Ikon size={20} aria-hidden="true" />
              {ad}
            </NavLink>
          </li>
        ))}
      </ul>
    </nav>
  )
}

export default function Kabuk() {
  const [aramaAcik, setAramaAcik] = useState(false)
  const { madde } = useMaddePaneli()
  const { pathname } = useLocation()

  useEffect(() => {
    window.scrollTo(0, 0)
  }, [pathname])

  useEffect(() => {
    function tusaBasildi(olay) {
      if ((olay.ctrlKey || olay.metaKey) && olay.key.toLowerCase() === 'k') {
        olay.preventDefault()
        setAramaAcik(true)
      }
    }
    document.addEventListener('keydown', tusaBasildi)
    return () => document.removeEventListener('keydown', tusaBasildi)
  }, [])

  const sutunlar = madde ? 'xl:grid-cols-[15rem_minmax(0,1fr)_29rem]' : ''
  return (
    <div className={`lg:grid lg:grid-cols-[15rem_minmax(0,1fr)] ${sutunlar} print:!block`}>
      <YanMenu aramayiAc={() => setAramaAcik(true)} />
      <div className="min-w-0">
        <MobilUst aramayiAc={() => setAramaAcik(true)} />
        <main className="mx-auto max-w-[72rem] px-4 pb-28 pt-6 sm:px-8 lg:pb-16 lg:pt-10 print:p-0">
          <Outlet />
        </main>
      </div>
      <MaddePaneli />
      <MobilAlt />
      {aramaAcik && <HizliArama kapat={() => setAramaAcik(false)} />}
    </div>
  )
}
