import { useEffect, useState } from 'react'
import { useMaddePaneli } from '../durum/baglamlar'
import { useGecikmeli } from '../lib/useGecikmeli'
import { useVeri } from '../lib/useVeri'
import AramaSonuclari from './AramaSonuclari'
import { Pencere, VeriHatasi } from './arayuz'

// Ctrl+K: hangi sayfada olunursa olunsun maddeye ulasmak icin.
export default function HizliArama({ kapat }) {
  const [girdi, setGirdi] = useState('')
  const sorgu = useGecikmeli(girdi.trim())
  const { ac } = useMaddePaneli()
  const { veri, hata, yukleniyor, yenile } = useVeri(
    sorgu ? `/mevzuat/ara?limit=8&q=${encodeURIComponent(sorgu)}` : null,
  )
  const [acilacakSorgu, setAcilacakSorgu] = useState('')
  const ilkSonuc = veri?.sonuclar[0]

  // Enter, sonuc gelmeden basilmis olabilir; o sorgunun ilk sonucu gelince acilir.
  useEffect(() => {
    if (ilkSonuc && acilacakSorgu === sorgu) {
      kapat()
      ac(ilkSonuc)
    }
  }, [acilacakSorgu, sorgu, ilkSonuc, ac, kapat])

  function sec(sonuc) {
    kapat()
    ac(sonuc)
  }

  function ilkiniAc(olay) {
    olay.preventDefault()
    setAcilacakSorgu(girdi.trim())
  }

  return (
    <Pencere baslik="Madde ara" kapat={kapat} genislik="max-w-2xl">
      <form onSubmit={ilkiniAc}>
        <input
          type="search"
          value={girdi}
          onChange={(olay) => setGirdi(olay.target.value)}
          aria-label="Madde numarası veya konu"
          placeholder="86/2, CMK 100, tutuklama nedenleri…"
          className="girdi !py-3 text-lg"
        />
      </form>
      <div className="mt-3 max-h-[60vh] min-h-24 overflow-y-auto">
        {!sorgu && <p className="text-soluk">Numara yazarsanız madde doğrudan gelir. Enter ilk sonucu açar.</p>}
        {hata && <VeriHatasi mesaj={hata} yenile={yenile} />}
        {yukleniyor && <p className="text-soluk">Aranıyor…</p>}
        {veri && !ilkSonuc && <p className="text-soluk">Eşleşen madde yok. Başka bir kelime deneyin.</p>}
        {veri && <AramaSonuclari sonuclar={veri.sonuclar} sec={sec} />}
      </div>
    </Pencere>
  )
}
