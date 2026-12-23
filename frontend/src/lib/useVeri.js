import { useCallback, useEffect, useState } from 'react'
import { api } from './api'

// Bir API yolunu okur. Yol degisince eski yanit gosterilmez; bilesen kapaninca istek iptal edilir.
// yol null ise istek yapilmaz. baslangicVerisi elde varsa ilk gosterimde beklenmez.
export function useVeri(yol, baslangicVerisi) {
  const [yanit, setYanit] = useState({ yol: null, veri: undefined, hata: '' })
  const [surum, setSurum] = useState(0)

  useEffect(() => {
    if (!yol) {
      return
    }
    const kontrol = new AbortController()
    api
      .al(yol, kontrol.signal)
      .then((veri) => setYanit({ yol, veri, hata: '' }))
      .catch((hata) => {
        if (!kontrol.signal.aborted) {
          setYanit({ yol, veri: undefined, hata: hata.message })
        }
      })
    return () => kontrol.abort()
  }, [yol, surum])

  const yenile = useCallback(() => setSurum((onceki) => onceki + 1), [])
  const degistir = useCallback((veri) => setYanit({ yol, veri, hata: '' }), [yol])

  const guncelMi = Boolean(yol) && yanit.yol === yol
  const veri = guncelMi ? yanit.veri : baslangicVerisi
  const hata = guncelMi ? yanit.hata : ''
  return { veri, hata, yukleniyor: Boolean(yol) && veri === undefined && !hata, yenile, degistir }
}
