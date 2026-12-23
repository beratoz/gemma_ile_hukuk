import { useEffect, useRef, useState } from 'react'
import { Link, useNavigate, useParams } from 'react-router'
import { Pencil, Plus, Trash2, X } from 'lucide-react'
import AnalizListesi from '../components/AnalizListesi'
import AtifBaglantisi from '../components/AtifBaglantisi'
import DosyaPenceresi from '../components/DosyaPenceresi'
import OlayFormu from '../components/OlayFormu'
import SureListesi from '../components/SureListesi'
import SurePenceresi from '../components/SurePenceresi'
import {
  Bildirim,
  Bolum,
  Dugme,
  IkonDugmesi,
  OnayPenceresi,
  SayfaBasligi,
  VeriHatasi,
  Yukleniyor,
} from '../components/arayuz'
import { useSayfaBasligi } from '../durum/baglamlar'
import { api } from '../lib/api'
import { useVeri } from '../lib/useVeri'

const NOT_KAYIT_GECIKMESI_MS = 800

const NOT_DURUMLARI = {
  yaziliyor: 'Kaydediliyor…',
  kaydedildi: 'Kaydedildi',
}

// Notlar yazma durunca kendiliginden kaydedilir; sayfadan cikarken bekleyen metin de gonderilir.
function Notlar({ dosyaId, ilkNot }) {
  const [metin, setMetin] = useState(ilkNot)
  const [durum, setDurum] = useState('')
  const [hata, setHata] = useState('')
  const bekleyen = useRef(null)
  const zamanlayici = useRef(null)

  useEffect(() => {
    return () => {
      clearTimeout(zamanlayici.current)
      if (bekleyen.current !== null) {
        api.guncelle(`/dosyalar/${dosyaId}`, { notlar: bekleyen.current }).catch(() => {})
      }
    }
  }, [dosyaId])

  async function kaydet() {
    const gonderilen = bekleyen.current
    try {
      await api.guncelle(`/dosyalar/${dosyaId}`, { notlar: gonderilen })
      if (bekleyen.current === gonderilen) {
        bekleyen.current = null
        setDurum('kaydedildi')
      }
      setHata('')
    } catch (yeniHata) {
      setDurum('')
      setHata(`Not kaydedilemedi. ${yeniHata.message}`)
    }
  }

  function degistir(olay) {
    setMetin(olay.target.value)
    setDurum('yaziliyor')
    bekleyen.current = olay.target.value
    clearTimeout(zamanlayici.current)
    zamanlayici.current = setTimeout(kaydet, NOT_KAYIT_GECIKMESI_MS)
  }

  return (
    <Bolum
      baslik="Notlar"
      eylem={
        <span role="status" className="text-[0.9375rem] text-soluk">
          {NOT_DURUMLARI[durum]}
        </span>
      }
    >
      <textarea
        value={metin}
        onChange={degistir}
        aria-label="Dosya notları"
        rows={8}
        maxLength={50_000}
        placeholder="Görüşme notu, delil listesi, yapılacaklar…"
        className="girdi mt-2 resize-y leading-relaxed"
      />
      {hata && (
        <Bildirim tur="hata" className="mt-2">
          {hata}
        </Bildirim>
      )}
    </Bolum>
  )
}

function Maddeler({ dosya, yenile }) {
  const [hata, setHata] = useState('')

  async function kaldir(madde) {
    try {
      await api.sil(`/dosyalar/${dosya.id}/maddeler/${madde.kaynak}/${madde.no}`)
      yenile()
    } catch (yeniHata) {
      setHata(yeniHata.message)
    }
  }

  return (
    <Bolum baslik="Maddeler">
      {hata && <Bildirim tur="hata">{hata}</Bildirim>}
      {dosya.maddeler.length ? (
        <ul>
          {dosya.maddeler.map((madde) => (
            <li key={`${madde.kaynak}-${madde.no}`} className="flex items-center gap-2 border-b border-cizgi py-1.5">
              <span className="min-w-0 flex-1">
                <AtifBaglantisi atif={madde} /> <span className="text-soluk">{madde.baslik}</span>
              </span>
              <IkonDugmesi
                ikon={X}
                ad={`${madde.kaynak} ${madde.no} maddesini dosyadan çıkar`}
                onClick={() => kaldir(madde)}
              />
            </li>
          ))}
        </ul>
      ) : (
        <p className="py-3 text-soluk">Bir madde metnini açıp “Dosyaya ekle” ile buraya sabitleyebilirsiniz.</p>
      )}
    </Bolum>
  )
}

function silmeOzeti(dosya) {
  const parcalar = [
    dosya.analizler.length && `${dosya.analizler.length} analiz`,
    dosya.sureler.length && `${dosya.sureler.length} süre`,
    dosya.notlar && 'notlar',
  ].filter(Boolean)
  return parcalar.length ? `Dosyayla birlikte ${parcalar.join(', ')} da silinecek.` : 'Dosya boş.'
}

function DosyaSayfasi({ dosya, yenile, degistir }) {
  const git = useNavigate()
  const [pencere, setPencere] = useState('')
  const [formAcik, setFormAcik] = useState(false)
  const [hata, setHata] = useState('')

  const bilgiler = [dosya.esas_no, dosya.mahkeme, dosya.muvekkil, dosya.sifat, dosya.asama].filter(Boolean).join(' · ')

  async function kapaliligiDegistir() {
    try {
      degistir(await api.guncelle(`/dosyalar/${dosya.id}`, { kapali: !dosya.kapali }))
      setHata('')
    } catch (yeniHata) {
      setHata(yeniHata.message)
    }
  }

  async function sil() {
    try {
      await api.sil(`/dosyalar/${dosya.id}`)
      git('/dosyalar', { replace: true })
    } catch (yeniHata) {
      setHata(yeniHata.message)
    }
  }

  return (
    <>
      <Link to="/dosyalar" className="mb-2 inline-block text-[0.9375rem] text-yesil underline underline-offset-[3px]">
        Bütün dosyalar
      </Link>
      <SayfaBasligi baslik={dosya.ad} aciklama={bilgiler || 'Esas no, mahkeme ve müvekkil bilgisi girilmedi.'}>
        <IkonDugmesi ikon={Trash2} ad="Dosyayı sil" onClick={() => setPencere('sil')} />
        <Dugme onClick={kapaliligiDegistir}>{dosya.kapali ? 'Yeniden aç' : 'Dosyayı kapat'}</Dugme>
        <Dugme ikon={Pencil} onClick={() => setPencere('bilgiler')}>
          Bilgileri düzenle
        </Dugme>
      </SayfaBasligi>
      {hata && !pencere && (
        <Bildirim tur="hata" className="mb-6">
          {hata}
        </Bildirim>
      )}
      {dosya.kapali && (
        <Bildirim tur="bilgi" className="mb-6">
          Bu dosya kapalı. Ana sayfada ve dosya seçiminde görünmez.
        </Bildirim>
      )}

      <div className="kapsayici">
        <div className="dosya-izgara">
          <div className="min-w-0 space-y-9">
            <Bolum
              baslik="Analizler"
              eylem={
                <Dugme tur="sade" ikon={formAcik ? X : Plus} onClick={() => setFormAcik(!formAcik)}>
                  {formAcik ? 'Vazgeç' : 'Yeni analiz'}
                </Dugme>
              }
            >
              {formAcik && (
                <div className="my-4">
                  <OlayFormu ilkDosyaId={dosya.id} dosyaSabit />
                </div>
              )}
              {dosya.analizler.length ? (
                <AnalizListesi analizler={dosya.analizler} dosyaGoster={false} />
              ) : (
                !formAcik && <p className="py-3 text-soluk">Bu dosyada analiz yok.</p>
              )}
            </Bolum>
            <Notlar key={dosya.id} dosyaId={dosya.id} ilkNot={dosya.notlar} />
          </div>

          <div className="min-w-0 space-y-9">
            <Bolum
              baslik="Süreler"
              eylem={
                <Dugme tur="sade" ikon={Plus} onClick={() => setPencere('sure')}>
                  Süre ekle
                </Dugme>
              }
            >
              {dosya.sureler.length ? (
                <SureListesi sureler={dosya.sureler} degisti={yenile} dosyaGoster={false} />
              ) : (
                <p className="py-3 text-soluk">
                  Süre yok. Tebliğ tarihinden hesaplamak için{' '}
                  <Link to={`/sureler?dosya=${dosya.id}`} className="text-yesil underline underline-offset-[3px]">
                    hesaplayıcıyı açın
                  </Link>
                  .
                </p>
              )}
            </Bolum>
            <Maddeler dosya={dosya} yenile={yenile} />
          </div>
        </div>
      </div>

      {pencere === 'bilgiler' && (
        <DosyaPenceresi
          dosya={dosya}
          kapat={() => setPencere('')}
          kaydedildi={(yeniDosya) => {
            degistir(yeniDosya)
            setPencere('')
          }}
        />
      )}
      {pencere === 'sure' && (
        <SurePenceresi
          dosyaId={dosya.id}
          kapat={() => setPencere('')}
          eklendi={() => {
            setPencere('')
            yenile()
          }}
        />
      )}
      {pencere === 'sil' && (
        <OnayPenceresi
          baslik={`“${dosya.ad}” silinsin mi?`}
          onayMetni="Dosyayı sil"
          onayla={sil}
          kapat={() => setPencere('')}
          hata={hata}
        >
          {silmeOzeti(dosya)} Bu işlem geri alınamaz. Yalnızca listeden kaldırmak için dosyayı kapatabilirsiniz.
        </OnayPenceresi>
      )}
    </>
  )
}

export default function DosyaDetay() {
  const { id } = useParams()
  const { veri: dosya, hata, yukleniyor, yenile, degistir } = useVeri(`/dosyalar/${id}`)
  useSayfaBasligi(dosya?.ad || 'Dosya')

  if (yukleniyor) {
    return <Yukleniyor />
  }
  if (hata) {
    return <VeriHatasi mesaj={hata} yenile={yenile} />
  }
  return <DosyaSayfasi key={dosya.id} dosya={dosya} yenile={yenile} degistir={degistir} />
}
