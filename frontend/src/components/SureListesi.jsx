import { useState } from 'react'
import { Link } from 'react-router'
import { Trash2 } from 'lucide-react'
import { api } from '../lib/api'
import { gunluTarih, kalanGun, kalanGunMetni } from '../lib/tarih'
import { Bildirim, IkonDugmesi, OnayPenceresi } from './arayuz'

const YAKIN_GUN = 3

function aciliyetSinifi(sure, gun) {
  if (sure.tamamlandi) {
    return 'text-soluk'
  }
  if (gun <= 0) {
    return 'font-semibold text-hata'
  }
  return gun <= YAKIN_GUN ? 'font-semibold text-uyari' : 'text-soluk'
}

function SureSatiri({ sure, degisti, dosyaGoster, silmeyiAc, hataBildir }) {
  const gun = kalanGun(sure.son_gun)

  async function tamamlandiyiDegistir(olay) {
    try {
      await api.guncelle(`/sureler/${sure.id}`, { tamamlandi: olay.target.checked })
      degisti()
    } catch (hata) {
      hataBildir(hata.message)
    }
  }

  return (
    <li className="flex items-start gap-3 border-b border-cizgi py-3">
      <input
        type="checkbox"
        checked={sure.tamamlandi}
        onChange={tamamlandiyiDegistir}
        aria-label={`${sure.ad}: yapıldı`}
        className="mt-1 size-5 shrink-0 accent-yesil"
      />
      <div className="min-w-0 flex-1">
        <p className={`font-medium ${sure.tamamlandi ? 'text-soluk line-through' : ''}`}>{sure.ad}</p>
        <p className="text-[0.9375rem] text-soluk">
          {gunluTarih(sure.son_gun)}
          {sure.dayanak && ` · ${sure.dayanak}`}
        </p>
        {dosyaGoster && sure.dosya_id && (
          <Link to={`/dosyalar/${sure.dosya_id}`} className="text-[0.9375rem] text-yesil underline underline-offset-[3px]">
            {sure.dosya_adi}
          </Link>
        )}
        {sure.aciklama && <p className="mt-0.5 whitespace-pre-line text-[0.9375rem] text-soluk">{sure.aciklama}</p>}
      </div>
      <span className={`shrink-0 pt-0.5 text-[0.9375rem] tabular-nums ${aciliyetSinifi(sure, gun)}`}>
        {sure.tamamlandi ? 'Yapıldı' : kalanGunMetni(gun)}
      </span>
      {silmeyiAc && <IkonDugmesi ikon={Trash2} ad={`${sure.ad} süresini sil`} onClick={silmeyiAc} className="-mr-2 -mt-1.5" />}
    </li>
  )
}

export default function SureListesi({ sureler, degisti, dosyaGoster = true, silinebilir = true }) {
  const [silinecek, setSilinecek] = useState(null)
  const [hata, setHata] = useState('')

  async function sil() {
    try {
      await api.sil(`/sureler/${silinecek.id}`)
      setSilinecek(null)
      degisti()
    } catch (yeniHata) {
      setHata(yeniHata.message)
    }
  }

  return (
    <>
      {hata && !silinecek && (
        <Bildirim tur="hata" className="my-2">
          {hata}
        </Bildirim>
      )}
      <ul>
        {sureler.map((sure) => (
          <SureSatiri
            key={sure.id}
            sure={sure}
            degisti={degisti}
            dosyaGoster={dosyaGoster}
            silmeyiAc={silinebilir ? () => setSilinecek(sure) : null}
            hataBildir={setHata}
          />
        ))}
      </ul>
      {silinecek && (
        <OnayPenceresi
          baslik="Süre silinsin mi?"
          onayMetni="Süreyi sil"
          onayla={sil}
          kapat={() => setSilinecek(null)}
          hata={hata}
        >
          “{silinecek.ad}” ({gunluTarih(silinecek.son_gun)}) takip listesinden kalıcı olarak silinecek.
        </OnayPenceresi>
      )}
    </>
  )
}
