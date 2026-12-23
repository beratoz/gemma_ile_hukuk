import { useState } from 'react'
import { Link } from 'react-router'
import AnalizListesi from '../components/AnalizListesi'
import { Bildirim, Dugme, SayfaBasligi, VeriHatasi, Yukleniyor } from '../components/arayuz'
import { useSayfaBasligi } from '../durum/baglamlar'
import { api } from '../lib/api'
import { aktarimiBitir, eskiAnalizleriYukle } from '../lib/eskiSohbet'
import { otomatikKaydiAyarla, otomatikKayitAcikMi } from '../lib/tercih'
import { useVeri } from '../lib/useVeri'

const kucult = (metin) => (metin || '').toLocaleLowerCase('tr')

function EskiKayitlar({ aktarildi }) {
  const [analizler, setAnalizler] = useState(eskiAnalizleriYukle)
  const [hata, setHata] = useState('')

  if (!analizler.length) {
    return null
  }

  function bitir() {
    aktarimiBitir()
    setAnalizler([])
  }

  async function aktar() {
    const kalanlar = [...analizler]
    try {
      while (kalanlar.length) {
        await api.ekle('/analizler', kalanlar[0])
        kalanlar.shift()
      }
      bitir()
    } catch (yeniHata) {
      setAnalizler(kalanlar)
      setHata(`${kalanlar.length} analiz aktarılamadı. ${yeniHata.message}`)
    }
    aktarildi()
  }

  return (
    <Bildirim tur="bilgi" className="mb-6">
      <p>Bu tarayıcıda önceki sürümden kalan {analizler.length} analiz var. Eski kayıt silinmeden buraya kopyalanır.</p>
      {hata && <p className="mt-1 text-hata">{hata}</p>}
      <div className="mt-2 flex flex-wrap gap-2">
        <Dugme tur="birincil" onClick={aktar}>
          Buraya aktar
        </Dugme>
        <Dugme tur="sade" onClick={bitir}>
          Bir daha sorma
        </Dugme>
      </div>
    </Bildirim>
  )
}

export default function Analizler() {
  useSayfaBasligi('Analizler')
  const { veri, hata, yukleniyor, yenile } = useVeri('/analizler')
  const [suzgec, setSuzgec] = useState('')
  const [otomatik, setOtomatik] = useState(otomatikKayitAcikMi)

  function otomatigiDegistir(olay) {
    setOtomatik(olay.target.checked)
    otomatikKaydiAyarla(olay.target.checked)
  }

  const aranan = kucult(suzgec.trim())
  const analizler = (veri?.analizler || []).filter((analiz) =>
    kucult(`${analiz.baslik} ${analiz.dosya_adi || ''} ${analiz.referanslar.join(' ')}`).includes(aranan),
  )

  return (
    <div className="max-w-[56rem]">
      <SayfaBasligi baslik="Analizler" aciklama="Kayıtlar yalnızca bu bilgisayarda tutulur.">
        <label className="flex min-h-10 cursor-pointer items-center gap-2 text-[0.9375rem]">
          <input type="checkbox" checked={otomatik} onChange={otomatigiDegistir} className="size-5 accent-yesil" />
          Biten analizleri kaydet
        </label>
      </SayfaBasligi>
      <EskiKayitlar aktarildi={yenile} />

      {hata && <VeriHatasi mesaj={hata} yenile={yenile} />}
      {yukleniyor && <Yukleniyor />}
      {veri?.analizler.length === 0 && (
        <p className="text-soluk">
          Henüz analiz yok.{' '}
          <Link to="/" className="text-yesil underline underline-offset-[3px]">
            İlk olayı yazın
          </Link>
        </p>
      )}
      {veri?.analizler.length > 0 && (
        <>
          <input
            type="search"
            value={suzgec}
            onChange={(olay) => setSuzgec(olay.target.value)}
            aria-label="Analizlerde ara"
            placeholder="Olay, dosya adı veya madde (ör. TCK 86)"
            className="girdi mb-2"
          />
          {analizler.length ? (
            <AnalizListesi analizler={analizler} />
          ) : (
            <p className="py-3 text-soluk">“{suzgec}” ile eşleşen analiz yok.</p>
          )}
        </>
      )}
    </div>
  )
}
