import { useEffect, useId, useRef } from 'react'
import { TriangleAlert, X } from 'lucide-react'

const DUGME_TURLERI = {
  birincil: 'bg-yesil text-white hover:bg-yesil-koyu disabled:bg-cizgi disabled:text-soluk',
  ikincil: 'border border-cizgi bg-kagit text-murekkep hover:bg-zemin disabled:text-soluk',
  sade: 'text-yesil hover:bg-yesil-acik disabled:text-soluk',
  tehlike: 'bg-hata text-white hover:opacity-90',
}

export function Dugme({ tur = 'ikincil', ikon: Ikon, className = '', children, ...kalan }) {
  return (
    <button
      type="button"
      className={`inline-flex min-h-10 items-center justify-center gap-2 whitespace-nowrap rounded px-3.5 py-1.5 text-[0.9375rem] font-medium disabled:cursor-not-allowed ${DUGME_TURLERI[tur]} ${className}`}
      {...kalan}
    >
      {Ikon && <Ikon size={17} aria-hidden="true" />}
      {children}
    </button>
  )
}

export function IkonDugmesi({ ikon: Ikon, ad, className = '', ...kalan }) {
  return (
    <button
      type="button"
      aria-label={ad}
      title={ad}
      className={`inline-flex size-10 shrink-0 items-center justify-center rounded text-soluk hover:bg-yesil-acik hover:text-yesil disabled:opacity-40 ${className}`}
      {...kalan}
    >
      <Ikon size={18} aria-hidden="true" />
    </button>
  )
}

// Etiketli form alani. children, alanin id'sini alan bir fonksiyondur.
export function Alan({ etiket, aciklama, className = '', children }) {
  const id = useId()
  return (
    <div className={className}>
      <label htmlFor={id} className="mb-1 block text-[0.9375rem] font-medium">
        {etiket}
      </label>
      {children(id)}
      {aciklama && <p className="mt-1 text-sm text-soluk">{aciklama}</p>}
    </div>
  )
}

const BILDIRIM_TURLERI = {
  uyari: 'bg-uyari-acik text-uyari',
  hata: 'bg-hata-acik text-hata',
  bilgi: 'bg-yesil-acik text-yesil-koyu',
}

export function Bildirim({ tur = 'uyari', className = '', children }) {
  return (
    <div
      role={tur === 'hata' ? 'alert' : undefined}
      className={`flex items-start gap-2.5 rounded px-3.5 py-2.5 text-[0.9375rem] ${BILDIRIM_TURLERI[tur]} ${className}`}
    >
      {tur !== 'bilgi' && <TriangleAlert size={18} className="mt-0.5 shrink-0" aria-hidden="true" />}
      <div className="min-w-0 flex-1">{children}</div>
    </div>
  )
}

export function VeriHatasi({ mesaj, yenile }) {
  return (
    <Bildirim tur="hata">
      {mesaj}{' '}
      {yenile && (
        <button type="button" onClick={yenile} className="font-semibold underline underline-offset-2">
          Yeniden dene
        </button>
      )}
    </Bildirim>
  )
}

export function Yukleniyor({ metin = 'Yükleniyor…' }) {
  return (
    <p role="status" className="py-4 text-soluk">
      {metin}
    </p>
  )
}

export function SayfaBasligi({ baslik, aciklama, children }) {
  return (
    <header className="mb-6 flex flex-wrap items-start justify-between gap-x-6 gap-y-3">
      <div className="min-w-0 max-w-[68ch]">
        <h1 className="text-[1.75rem] font-semibold leading-tight">{baslik}</h1>
        {aciklama && <p className="mt-1.5 text-soluk">{aciklama}</p>}
      </div>
      {children && <div className="yazdirma-gizle flex flex-wrap gap-2">{children}</div>}
    </header>
  )
}

export function Bolum({ baslik, eylem, className = '', children }) {
  return (
    <section className={className}>
      <div className="mb-2 flex min-h-10 items-center justify-between gap-3 border-b border-murekkep/80">
        <h2 className="text-lg font-semibold">{baslik}</h2>
        {eylem}
      </div>
      {children}
    </section>
  )
}

// Tarayicinin kendi <dialog> ogesi: odak pencerede kalir, Esc kapatir.
export function Pencere({ baslik, kapat, genislik = 'max-w-lg', children }) {
  const pencere = useRef(null)
  const baslikId = useId()

  useEffect(() => {
    const oge = pencere.current
    oge.showModal()
    // showModal ilk dugmeye (Kapat) odaklanir; formlu pencerede ilk alana gec.
    oge.querySelector('input, select, textarea')?.focus()
    return () => oge.close()
  }, [])

  function arkaplanaTiklandi(olay) {
    if (olay.target === pencere.current) {
      kapat()
    }
  }

  return (
    <dialog
      ref={pencere}
      aria-labelledby={baslikId}
      onCancel={(olay) => {
        olay.preventDefault()
        kapat()
      }}
      onMouseDown={arkaplanaTiklandi}
      className={`m-auto w-[calc(100%-2rem)] ${genislik} rounded-lg bg-kagit p-0 text-murekkep shadow-xl`}
    >
      <div className="p-5">
        <div className="mb-4 flex items-start justify-between gap-4">
          <h2 id={baslikId} className="pt-1.5 text-xl font-semibold leading-snug">
            {baslik}
          </h2>
          <IkonDugmesi ikon={X} ad="Kapat" onClick={kapat} />
        </div>
        {children}
      </div>
    </dialog>
  )
}

export function OnayPenceresi({ baslik, onayMetni, onayla, kapat, hata, children }) {
  return (
    <Pencere baslik={baslik} kapat={kapat}>
      <div className="text-soluk">{children}</div>
      {hata && (
        <Bildirim tur="hata" className="mt-4">
          {hata}
        </Bildirim>
      )}
      <div className="mt-6 flex justify-end gap-2">
        <Dugme onClick={kapat}>Vazgeç</Dugme>
        <Dugme tur="tehlike" onClick={onayla}>
          {onayMetni}
        </Dugme>
      </div>
    </Pencere>
  )
}
