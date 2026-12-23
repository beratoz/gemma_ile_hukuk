import { useMemo, useState } from 'react'
import { MaddeBaglami } from './baglamlar'

export default function MaddeSaglayici({ children }) {
  const [madde, setMadde] = useState(null)

  const deger = useMemo(
    () => ({
      madde,
      ac: (atif) => setMadde({ kaynak: atif.kaynak, no: atif.no, fikra: atif.fikra ?? null }),
      kapat: () => setMadde(null),
    }),
    [madde],
  )
  return <MaddeBaglami value={deger}>{children}</MaddeBaglami>
}
