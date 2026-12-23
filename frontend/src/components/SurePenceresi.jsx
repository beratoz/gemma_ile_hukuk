import { useState } from 'react'
import { api } from '../lib/api'
import { Alan, Bildirim, Dugme, Pencere } from './arayuz'
import DosyaSecici from './DosyaSecici'

// Hesaplanan veya elle girilen bir sureyi takip listesine ekler (durusma gunu da olabilir).
export default function SurePenceresi({ ilkDegerler = {}, dosyaId = null, kapat, eklendi }) {
  const [alanlar, setAlanlar] = useState({
    ad: '',
    son_gun: '',
    dayanak: '',
    aciklama: '',
    ...ilkDegerler,
    dosya_id: dosyaId,
  })
  const [hata, setHata] = useState('')

  const degistir = (ad) => (olay) => setAlanlar((onceki) => ({ ...onceki, [ad]: olay.target.value }))

  async function kaydet(olay) {
    olay.preventDefault()
    try {
      await api.ekle('/sureler', alanlar)
      eklendi()
    } catch (yeniHata) {
      setHata(yeniHata.message)
    }
  }

  return (
    <Pencere baslik="Takibe ekle" kapat={kapat}>
      <form onSubmit={kaydet} className="space-y-4">
        <Alan etiket="Ad">
          {(id) => (
            <input
              id={id}
              className="girdi"
              value={alanlar.ad}
              onChange={degistir('ad')}
              maxLength={160}
              required
              placeholder="İstinaf başvurusu, duruşma…"
            />
          )}
        </Alan>
        <Alan etiket="Son gün">
          {(id) => (
            <input id={id} type="date" className="girdi" value={alanlar.son_gun} onChange={degistir('son_gun')} required />
          )}
        </Alan>
        <Alan etiket="Dosya">
          {(id) => (
            <DosyaSecici
              id={id}
              deger={alanlar.dosya_id}
              degistir={(deger) => setAlanlar((onceki) => ({ ...onceki, dosya_id: deger }))}
            />
          )}
        </Alan>
        <Alan etiket="Not">
          {(id) => (
            <textarea id={id} rows={2} className="girdi" value={alanlar.aciklama} onChange={degistir('aciklama')} maxLength={2000} />
          )}
        </Alan>
        {hata && <Bildirim tur="hata">{hata}</Bildirim>}
        <div className="flex justify-end gap-2">
          <Dugme onClick={kapat}>Vazgeç</Dugme>
          <Dugme type="submit" tur="birincil">
            Takibe ekle
          </Dugme>
        </div>
      </form>
    </Pencere>
  )
}
