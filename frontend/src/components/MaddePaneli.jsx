import { useEffect, useRef } from 'react'
import { Link } from 'react-router'
import { X } from 'lucide-react'
import { useMaddePaneli } from '../durum/baglamlar'
import { IkonDugmesi } from './arayuz'
import MaddeIcerigi from './MaddeIcerigi'

// Genis ekranda sayfanin yaninda sutun, dar ekranda sayfanin ustunde katman.
export default function MaddePaneli() {
  const { madde, ac, kapat } = useMaddePaneli()
  const panel = useRef(null)
  const acikMi = Boolean(madde)

  useEffect(() => {
    if (!acikMi) {
      return
    }
    const oncekiOdak = document.activeElement
    panel.current.focus({ preventScroll: true })

    function tusaBasildi(olay) {
      if (olay.key === 'Escape' && !document.querySelector('dialog[open]')) {
        kapat()
      }
    }
    document.addEventListener('keydown', tusaBasildi)
    return () => {
      document.removeEventListener('keydown', tusaBasildi)
      oncekiOdak?.focus?.({ preventScroll: true })
    }
  }, [acikMi, kapat])

  useEffect(() => {
    panel.current?.scrollTo({ top: 0 })
  }, [madde?.kaynak, madde?.no])

  if (!madde) {
    return null
  }

  return (
    <>
      <div className="yazdirma-gizle fixed inset-0 z-30 bg-murekkep/45 xl:hidden" onClick={kapat} />
      <aside
        ref={panel}
        tabIndex={-1}
        aria-label="Madde metni"
        className="yazdirma-gizle fixed inset-y-0 right-0 z-40 w-full max-w-[30rem] overflow-y-auto overscroll-contain bg-kagit px-5 pb-8 outline-none xl:sticky xl:top-0 xl:z-auto xl:h-dvh xl:max-w-none xl:border-l xl:border-cizgi"
      >
        <div className="sticky top-0 z-10 -mx-5 mb-2 flex items-center justify-between bg-kagit px-5 py-2">
          <Link
            to={`/mevzuat/${madde.kaynak}/${madde.no}`}
            onClick={kapat}
            className="text-[0.9375rem] text-yesil underline underline-offset-[3px]"
          >
            Mevzuat sayfasında aç
          </Link>
          <IkonDugmesi ikon={X} ad="Paneli kapat" onClick={kapat} className="-mr-2" />
        </div>
        <MaddeIcerigi atif={madde} git={ac} />
      </aside>
    </>
  )
}
