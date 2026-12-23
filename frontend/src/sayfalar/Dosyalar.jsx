import { useState } from 'react'
import { useNavigate } from 'react-router'
import { Plus } from 'lucide-react'
import DosyaListesi from '../components/DosyaListesi'
import DosyaPenceresi from '../components/DosyaPenceresi'
import { Dugme, SayfaBasligi, VeriHatasi, Yukleniyor } from '../components/arayuz'
import { useSayfaBasligi } from '../durum/baglamlar'
import { useVeri } from '../lib/useVeri'

export default function Dosyalar() {
  useSayfaBasligi('Dosyalar')
  const git = useNavigate()
  const { veri, hata, yukleniyor, yenile } = useVeri('/dosyalar')
  const [pencereAcik, setPencereAcik] = useState(false)

  const dosyalar = veri?.dosyalar || []
  const aciklar = dosyalar.filter((dosya) => !dosya.kapali)
  const kapalilar = dosyalar.filter((dosya) => dosya.kapali)

  return (
    <div className="max-w-[56rem]">
      <SayfaBasligi baslik="Dosyalar" aciklama="Bir dosyanın analizleri, süreleri, maddeleri ve notları bir arada.">
        <Dugme tur="birincil" ikon={Plus} onClick={() => setPencereAcik(true)}>
          Yeni dosya
        </Dugme>
      </SayfaBasligi>

      {hata && <VeriHatasi mesaj={hata} yenile={yenile} />}
      {yukleniyor && <Yukleniyor />}
      {veri && aciklar.length === 0 && (
        <p className="py-3 text-soluk">Açık dosya yok. “Yeni dosya” ile ilk dosyanızı açın.</p>
      )}
      <DosyaListesi dosyalar={aciklar} />
      {kapalilar.length > 0 && (
        <details className="mt-8">
          <summary className="cursor-pointer font-medium text-yesil">Kapalı dosyalar ({kapalilar.length})</summary>
          <DosyaListesi dosyalar={kapalilar} />
        </details>
      )}

      {pencereAcik && (
        <DosyaPenceresi kapat={() => setPencereAcik(false)} kaydedildi={(dosya) => git(`/dosyalar/${dosya.id}`)} />
      )}
    </div>
  )
}
