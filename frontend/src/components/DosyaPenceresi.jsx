import { useState } from 'react'
import { api } from '../lib/api'
import { Alan, Bildirim, Dugme, Pencere } from './arayuz'

const SIFATLAR = ['Şüpheli müdafii', 'Sanık müdafii', 'Mağdur vekili', 'Katılan vekili', 'Şikâyetçi vekili']
const ASAMALAR = ['Soruşturma', 'Kovuşturma', 'İstinaf', 'Temyiz', 'İnfaz']

const BOS_DOSYA = { ad: '', esas_no: '', mahkeme: '', muvekkil: '', sifat: '', asama: '' }

function Secenekler({ liste }) {
  return (
    <>
      <option value="">Belirtilmedi</option>
      {liste.map((secenek) => (
        <option key={secenek}>{secenek}</option>
      ))}
    </>
  )
}

// Yeni dosya acar veya var olan dosyanin bilgilerini duzenler.
export default function DosyaPenceresi({ dosya, kapat, kaydedildi }) {
  const [alanlar, setAlanlar] = useState(() =>
    Object.fromEntries(Object.keys(BOS_DOSYA).map((ad) => [ad, dosya?.[ad] ?? ''])),
  )
  const [hata, setHata] = useState('')

  const degistir = (ad) => (olay) => setAlanlar((onceki) => ({ ...onceki, [ad]: olay.target.value }))

  async function kaydet(olay) {
    olay.preventDefault()
    try {
      const kayit = dosya
        ? await api.guncelle(`/dosyalar/${dosya.id}`, alanlar)
        : await api.ekle('/dosyalar', alanlar)
      kaydedildi(kayit)
    } catch (yeniHata) {
      setHata(yeniHata.message)
    }
  }

  return (
    <Pencere baslik={dosya ? 'Dosya bilgileri' : 'Yeni dosya'} kapat={kapat}>
      <form onSubmit={kaydet} className="space-y-4">
        <Alan etiket="Dosya adı">
          {(id) => (
            <input id={id} className="girdi" value={alanlar.ad} onChange={degistir('ad')} maxLength={160} required />
          )}
        </Alan>
        <div className="grid gap-4 sm:grid-cols-2">
          <Alan etiket="Esas / soruşturma no">
            {(id) => (
              <input
                id={id}
                className="girdi"
                value={alanlar.esas_no}
                onChange={degistir('esas_no')}
                maxLength={60}
                placeholder="2026/123 E."
              />
            )}
          </Alan>
          <Alan etiket="Mahkeme veya savcılık">
            {(id) => (
              <input id={id} className="girdi" value={alanlar.mahkeme} onChange={degistir('mahkeme')} maxLength={160} />
            )}
          </Alan>
          <Alan etiket="Müvekkil">
            {(id) => (
              <input id={id} className="girdi" value={alanlar.muvekkil} onChange={degistir('muvekkil')} maxLength={160} />
            )}
          </Alan>
          <Alan etiket="Sıfatınız">
            {(id) => (
              <select id={id} className="girdi" value={alanlar.sifat} onChange={degistir('sifat')}>
                <Secenekler liste={SIFATLAR} />
              </select>
            )}
          </Alan>
          <Alan etiket="Aşama">
            {(id) => (
              <select id={id} className="girdi" value={alanlar.asama} onChange={degistir('asama')}>
                <Secenekler liste={ASAMALAR} />
              </select>
            )}
          </Alan>
        </div>
        {hata && <Bildirim tur="hata">{hata}</Bildirim>}
        <div className="flex justify-end gap-2">
          <Dugme onClick={kapat}>Vazgeç</Dugme>
          <Dugme type="submit" tur="birincil">
            {dosya ? 'Kaydet' : 'Dosyayı aç'}
          </Dugme>
        </div>
      </form>
    </Pencere>
  )
}
