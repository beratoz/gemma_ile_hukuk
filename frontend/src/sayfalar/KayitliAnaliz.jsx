import { useEffect, useMemo, useState } from 'react'
import { Link, useNavigate, useParams } from 'react-router'
import { Pencil, RotateCcw, Trash2 } from 'lucide-react'
import AnalizBelgesi from '../components/AnalizBelgesi'
import AsamaCizelgesi from '../components/AsamaCizelgesi'
import DosyaSecici from '../components/DosyaSecici'
import OlayFormu from '../components/OlayFormu'
import {
  Alan,
  Bildirim,
  Dugme,
  IkonDugmesi,
  OnayPenceresi,
  Pencere,
  SayfaBasligi,
  VeriHatasi,
  Yukleniyor,
} from '../components/arayuz'
import { useAnaliz, useSayfaBasligi } from '../durum/baglamlar'
import { api } from '../lib/api'
import { uzunTarih } from '../lib/tarih'
import { useVeri } from '../lib/useVeri'

const MAKS_SORU = 2000

function belgeyeCevir(kayit) {
  return {
    durum: kayit.tamamlandi ? 'tamam' : 'durduruldu',
    soru: kayit.soru,
    ekSoru: kayit.ek_soru,
    ekBilgi: kayit.ek_bilgi,
    mutalaa: kayit.mutalaa,
    kavramlar: kayit.kavramlar,
    referanslar: kayit.referanslar,
    atiflar: kayit.atiflar,
    kaynaksizAraliklar: kayit.kaynaksiz_araliklar,
    model: kayit.model,
  }
}

function BaslikPenceresi({ ilkBaslik, kaydet, kapat, hata }) {
  const [baslik, setBaslik] = useState(ilkBaslik)

  function gonder(olay) {
    olay.preventDefault()
    kaydet(baslik)
  }

  return (
    <Pencere baslik="Analizin adı" kapat={kapat}>
      <form onSubmit={gonder}>
        <Alan etiket="Ad">
          {(id) => (
            <input
              id={id}
              className="girdi"
              value={baslik}
              onChange={(olay) => setBaslik(olay.target.value)}
              maxLength={160}
              required
              autoFocus
            />
          )}
        </Alan>
        {hata && (
          <Bildirim tur="hata" className="mt-4">
            {hata}
          </Bildirim>
        )}
        <div className="mt-5 flex justify-end gap-2">
          <Dugme onClick={kapat}>Vazgeç</Dugme>
          <Dugme type="submit" tur="birincil">
            Kaydet
          </Dugme>
        </div>
      </form>
    </Pencere>
  )
}

export default function KayitliAnaliz() {
  const { id } = useParams()
  const git = useNavigate()
  const { analiz: aktif, goruldu } = useAnaliz()
  const yeniBiten = aktif?.kayit?.id === id
  const { veri: kayit, hata, yukleniyor, yenile, degistir } = useVeri(
    `/analizler/${id}`,
    yeniBiten ? aktif.kayit : undefined,
  )
  const [pencere, setPencere] = useState('')
  const [islemHatasi, setIslemHatasi] = useState('')
  const belge = useMemo(() => (kayit ? belgeyeCevir(kayit) : null), [kayit])
  useSayfaBasligi(kayit?.baslik || 'Analiz')

  const gorulmedi = yeniBiten && !aktif.goruldu
  useEffect(() => {
    if (gorulmedi) {
      goruldu()
    }
  }, [gorulmedi, goruldu])

  function pencereAc(ad) {
    setIslemHatasi('')
    setPencere(ad)
  }

  async function guncelle(degisen) {
    try {
      degistir(await api.guncelle(`/analizler/${id}`, degisen))
      pencereAc('')
    } catch (yeniHata) {
      setIslemHatasi(yeniHata.message)
    }
  }

  async function sil() {
    try {
      await api.sil(`/analizler/${id}`)
      git('/analizler', { replace: true })
    } catch (yeniHata) {
      setIslemHatasi(yeniHata.message)
    }
  }

  if (yukleniyor) {
    return <Yukleniyor />
  }
  if (hata) {
    return <VeriHatasi mesaj={hata} yenile={yenile} />
  }

  const dosyaAlani = (
    <Alan etiket="Dosya" className="yazdirma-gizle">
      {(alanId) => (
        <>
          <DosyaSecici id={alanId} deger={kayit.dosya_id} degistir={(dosyaId) => guncelle({ dosya_id: dosyaId })} />
          {kayit.dosya_id && (
            <Link
              to={`/dosyalar/${kayit.dosya_id}`}
              className="mt-1 inline-block py-1 text-[0.9375rem] text-yesil underline underline-offset-[3px]"
            >
              Dosyaya git
            </Link>
          )}
        </>
      )}
    </Alan>
  )

  return (
    <>
      <SayfaBasligi baslik={kayit.baslik} aciklama={uzunTarih(kayit.olusturma)}>
        <IkonDugmesi ikon={Pencil} ad="Adını değiştir" onClick={() => pencereAc('baslik')} />
        <IkonDugmesi ikon={Trash2} ad="Analizi sil" onClick={() => pencereAc('sil')} />
        <Dugme ikon={RotateCcw} onClick={() => pencereAc('yeniden')}>
          Düzenleyip yeniden analiz et
        </Dugme>
      </SayfaBasligi>
      {islemHatasi && !pencere && (
        <Bildirim tur="hata" className="mb-6">
          {islemHatasi}
        </Bildirim>
      )}

      <AnalizBelgesi
        analiz={belge}
        baslik={kayit.baslik}
        tarih={kayit.olusturma}
        dosyaAdi={kayit.dosya_adi || ''}
        yanUst={dosyaAlani}
        yanAlt={yeniBiten && <AsamaCizelgesi analiz={aktif} />}
      />

      {pencere === 'baslik' && (
        <BaslikPenceresi
          ilkBaslik={kayit.baslik}
          kaydet={(baslik) => guncelle({ baslik })}
          kapat={() => pencereAc('')}
          hata={islemHatasi}
        />
      )}
      {pencere === 'yeniden' && (
        <Pencere baslik="Düzenleyip yeniden analiz et" kapat={() => pencereAc('')} genislik="max-w-3xl">
          <p className="mb-4 text-soluk">Yeni analiz ayrıca kaydedilir; bu analiz değişmez.</p>
          <OlayFormu
            ilkSoru={[kayit.soru, kayit.ek_bilgi].filter(Boolean).join('\n').slice(0, MAKS_SORU)}
            ilkDosyaId={kayit.dosya_id}
          />
        </Pencere>
      )}
      {pencere === 'sil' && (
        <OnayPenceresi
          baslik="Analiz silinsin mi?"
          onayMetni="Analizi sil"
          onayla={sil}
          kapat={() => pencereAc('')}
          hata={islemHatasi}
        >
          Olay metni ve mütalaa kalıcı olarak silinecek.
        </OnayPenceresi>
      )}
    </>
  )
}
