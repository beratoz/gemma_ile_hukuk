import { createContext, useContext, useEffect } from 'react'

export const AnalizBaglami = createContext(null)
export const MaddeBaglami = createContext(null)

// Calisan analiz sayfa degisince de surer; bu yuzden uygulama duzeyinde tutulur.
export const useAnaliz = () => useContext(AnalizBaglami)

// Herhangi bir atifa tiklaninca madde metnini yan panelde acar.
export const useMaddePaneli = () => useContext(MaddeBaglami)

export function useSayfaBasligi(baslik) {
  useEffect(() => {
    document.title = baslik ? `${baslik} · TCK Hukuk Asistanı` : 'TCK Hukuk Asistanı'
  }, [baslik])
}
