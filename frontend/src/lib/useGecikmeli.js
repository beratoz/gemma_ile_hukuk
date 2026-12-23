import { useEffect, useState } from 'react'

const BEKLEME_MS = 250

// Yazma durunca degisen deger: her tusta arama istegi gonderilmesini onler.
export function useGecikmeli(deger) {
  const [gecikmeli, setGecikmeli] = useState(deger)
  useEffect(() => {
    const zamanlayici = setTimeout(() => setGecikmeli(deger), BEKLEME_MS)
    return () => clearTimeout(zamanlayici)
  }, [deger])
  return gecikmeli
}
