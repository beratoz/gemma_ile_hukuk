import { useVeri } from '../lib/useVeri'

// Acik dosyalar arasindan secim. Bos deger "dosyasiz" anlamina gelir.
export default function DosyaSecici({ id, deger, degistir, bosMetin = 'Dosya seçilmedi', className = '' }) {
  const { veri } = useVeri('/dosyalar')
  const dosyalar = (veri?.dosyalar || []).filter((dosya) => !dosya.kapali || dosya.id === deger)
  return (
    <select
      id={id}
      value={deger || ''}
      onChange={(olay) => degistir(olay.target.value || null)}
      className={`girdi ${className}`}
    >
      <option value="">{bosMetin}</option>
      {dosyalar.map((dosya) => (
        <option key={dosya.id} value={dosya.id}>
          {dosya.ad}
          {dosya.esas_no && ` (${dosya.esas_no})`}
        </option>
      ))}
    </select>
  )
}
