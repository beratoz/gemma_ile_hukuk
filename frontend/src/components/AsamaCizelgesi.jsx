import { useEffect, useState } from 'react'
import { Check, Circle, CircleDot, X } from 'lucide-react'
import { ADIMLAR } from '../durum/analizDurumu'
import { gecenSure } from '../lib/tarih'

function useSimdi(calisiyor) {
  const [simdi, setSimdi] = useState(() => Date.now())
  useEffect(() => {
    if (!calisiyor) {
      return
    }
    const sayac = setInterval(() => setSimdi(Date.now()), 1000)
    return () => clearInterval(sayac)
  }, [calisiyor])
  return simdi
}

function adimlariHesapla(analiz, simdi) {
  const bitis = analiz.bitis ?? Math.max(simdi, analiz.baslangic)
  return ADIMLAR.map((adim, sira) => {
    const baslangic = analiz.adimBaslangiclari[adim.kod]
    if (!baslangic) {
      return { ...adim, hal: 'bekliyor' }
    }
    const sonraki = ADIMLAR.slice(sira + 1)
      .map((diger) => analiz.adimBaslangiclari[diger.kod])
      .find(Boolean)
    const suruyorMu = !sonraki && analiz.durum === 'calisiyor'
    const yarimMi = !sonraki && ['hata', 'durduruldu'].includes(analiz.durum)
    let hal = 'bitti'
    if (suruyorMu) {
      hal = 'suruyor'
    } else if (yarimMi) {
      hal = 'yarim'
    }
    return { ...adim, hal, saniye: Math.max(0, ((sonraki ?? bitis) - baslangic) / 1000) }
  })
}

const HAL_IKONLARI = {
  bitti: <Check size={18} className="text-yesil" aria-label="Tamamlandı" />,
  suruyor: <CircleDot size={18} className="suruyor text-yesil" aria-label="Sürüyor" />,
  yarim: <X size={18} className="text-hata" aria-label="Tamamlanmadı" />,
  bekliyor: <Circle size={18} className="text-cizgi" aria-label="Bekliyor" />,
}

// Analizi yuruten adimlar: hangisini dil modeli, hangisini arama veya kural yapiyor.
export default function AsamaCizelgesi({ analiz }) {
  const simdi = useSimdi(analiz.durum === 'calisiyor')
  const adimlar = adimlariHesapla(analiz, simdi)
  const toplam = ((analiz.bitis ?? Math.max(simdi, analiz.baslangic)) - analiz.baslangic) / 1000

  return (
    <section aria-labelledby="analiz-adimlari" className="yazdirma-gizle">
      <div className="flex items-baseline justify-between gap-3">
        <h2 id="analiz-adimlari" className="font-semibold">
          Analiz adımları
        </h2>
        <span className="tabular-nums text-soluk">{gecenSure(toplam)}</span>
      </div>
      {analiz.durum === 'calisiyor' && analiz.adim === 'sira' && (
        <p className="mt-1 text-[0.9375rem] text-soluk">Sıradaki analizin bitmesi bekleniyor…</p>
      )}
      <ol className="mt-2 space-y-2.5">
        {adimlar.map((adim) => (
          <li key={adim.kod} className="flex gap-2.5 text-[0.9375rem]">
            <span className="mt-0.5 shrink-0">{HAL_IKONLARI[adim.hal]}</span>
            <span className={`min-w-0 flex-1 leading-snug ${adim.hal === 'bekliyor' ? 'text-soluk' : ''}`}>
              {adim.hal === 'bitti' ? adim.bitti : adim.ad}
              <span className="block text-sm text-soluk">{adim.yapan}</span>
            </span>
            {adim.saniye !== undefined && (
              <span className="shrink-0 text-sm tabular-nums text-soluk">{gecenSure(adim.saniye)}</span>
            )}
          </li>
        ))}
      </ol>
    </section>
  )
}
