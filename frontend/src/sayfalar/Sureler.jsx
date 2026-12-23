import { useState } from 'react'
import { useSearchParams } from 'react-router'
import { Plus } from 'lucide-react'
import AtifBaglantisi from '../components/AtifBaglantisi'
import SureListesi from '../components/SureListesi'
import SurePenceresi from '../components/SurePenceresi'
import { Alan, Bildirim, Bolum, Dugme, SayfaBasligi, VeriHatasi, Yukleniyor } from '../components/arayuz'
import { useSayfaBasligi } from '../durum/baglamlar'
import { api } from '../lib/api'
import { atifYazisi } from '../lib/atif'
import { bugunMetni, gunluTarih, kalanGun, kalanGunMetni } from '../lib/tarih'
import { useVeri } from '../lib/useVeri'

function Secenek({ ad, aciklama, ...kalan }) {
  return (
    <label className="flex cursor-pointer items-start gap-2.5">
      <input type="checkbox" className="mt-0.5 size-5 shrink-0 accent-yesil" {...kalan} />
      <span>
        {ad}
        <span className="block text-[0.9375rem] text-soluk">{aciklama}</span>
      </span>
    </label>
  )
}

function HesapSonucu({ sonuc, takibeEkle }) {
  const gun = kalanGun(sonuc.son_gun)
  return (
    <div aria-live="polite" className="rounded-lg bg-kagit p-5">
      <p className="text-soluk">{sonuc.ad} için son gün</p>
      <p className="mt-1 text-[1.75rem] font-semibold leading-tight">{gunluTarih(sonuc.son_gun)}</p>
      <p className={`mt-1 ${gun <= 3 ? 'font-semibold text-hata' : 'text-soluk'}`}>{kalanGunMetni(gun)}</p>

      {sonuc.uyarilar.map((uyari) => (
        <Bildirim key={uyari} className="mt-3">
          {uyari}
        </Bildirim>
      ))}

      <h3 className="mt-5 font-semibold">Nasıl hesaplandı</h3>
      <ol className="mt-1.5 list-decimal space-y-1.5 pl-5 text-[0.9375rem]">
        {sonuc.adimlar.map((adim) => (
          <li key={adim}>{adim}</li>
        ))}
      </ol>
      <p className="mt-3 text-[0.9375rem]">
        Dayanak: <AtifBaglantisi atif={sonuc.dayanak} />
      </p>
      <Dugme tur="birincil" className="mt-5" onClick={takibeEkle}>
        Takibe ekle
      </Dugme>
    </div>
  )
}

function Hesaplayici({ turler, takibeEkle }) {
  const [form, setForm] = useState({ kod: turler[0].kod, baslangic: bugunMetni(), e_tebligat: false, tutuklu: false })
  const [sonuc, setSonuc] = useState(null)
  const [hata, setHata] = useState('')
  const tur = turler.find((aday) => aday.kod === form.kod)

  function degistir(degisen) {
    setForm((onceki) => ({ ...onceki, ...degisen }))
    setSonuc(null)
  }

  async function hesapla(olay) {
    olay.preventDefault()
    try {
      setSonuc(await api.ekle('/sureler/hesapla', form))
      setHata('')
    } catch (yeniHata) {
      setHata(yeniHata.message)
    }
  }

  return (
    <div className="grid grid-cols-1 gap-8 lg:grid-cols-2">
      <form onSubmit={hesapla} className="space-y-4">
        <Alan etiket="İşlem">
          {(id) => (
            <select id={id} className="girdi" value={form.kod} onChange={(olay) => degistir({ kod: olay.target.value })}>
              {turler.map((aday) => (
                <option key={aday.kod} value={aday.kod}>
                  {aday.ad} ({aday.sure})
                </option>
              ))}
            </select>
          )}
        </Alan>
        <Alan etiket={form.e_tebligat && tur.tebligat ? 'e-Tebligatın hesaba ulaştığı gün' : tur.baslangic}>
          {(id) => (
            <input
              id={id}
              type="date"
              required
              className="girdi"
              value={form.baslangic}
              onChange={(olay) => degistir({ baslangic: olay.target.value })}
            />
          )}
        </Alan>
        {tur.tebligat && (
          <Secenek
            ad="e-Tebligat (UETS)"
            aciklama="Ulaştığı günü izleyen beşinci günün sonunda yapılmış sayılır."
            checked={form.e_tebligat}
            onChange={(olay) => degistir({ e_tebligat: olay.target.checked })}
          />
        )}
        {tur.adli_tatil && (
          <Secenek
            ad="Tutuklu iş"
            aciklama="Adli tatil uzaması uygulanmaz; erken tarih verilir."
            checked={form.tutuklu}
            onChange={(olay) => degistir({ tutuklu: olay.target.checked })}
          />
        )}
        {hata && <Bildirim tur="hata">{hata}</Bildirim>}
        <Dugme type="submit" tur="birincil">
          Son günü hesapla
        </Dugme>
        <p className="text-[0.9375rem] text-soluk">
          Yardımcı hesaptır. Tebliğ tarihini ve özel durumları dosyadan doğrulayın.
        </p>
      </form>
      {sonuc && (
        <HesapSonucu
          sonuc={sonuc}
          takibeEkle={() =>
            takibeEkle({ ad: sonuc.ad, son_gun: sonuc.son_gun, dayanak: atifYazisi(sonuc.dayanak) })
          }
        />
      )}
    </div>
  )
}

export default function Sureler() {
  useSayfaBasligi('Süreler')
  const [parametreler] = useSearchParams()
  const dosyaId = parametreler.get('dosya')
  const turler = useVeri('/sureler/turler')
  const liste = useVeri('/sureler')
  const [eklenecek, setEklenecek] = useState(null)

  const sureler = liste.veri?.sureler || []
  const aciklar = sureler.filter((sure) => !sure.tamamlandi)
  const bitenler = sureler.filter((sure) => sure.tamamlandi)

  return (
    <div className="max-w-[60rem] space-y-12">
      <div>
        <SayfaBasligi
          baslik="Süreler"
          aciklama="Ceza yargılamasındaki kanun yolu ve itiraz sürelerini hesaplar; tatil, adli tatil ve e-tebligatı dikkate alır."
        />
        {turler.hata && <VeriHatasi mesaj={turler.hata} yenile={turler.yenile} />}
        {turler.yukleniyor && <Yukleniyor />}
        {turler.veri && <Hesaplayici turler={turler.veri.turler} takibeEkle={setEklenecek} />}
      </div>

      <Bolum
        baslik="Takip edilenler"
        eylem={
          <Dugme tur="sade" ikon={Plus} onClick={() => setEklenecek({})}>
            Elle ekle
          </Dugme>
        }
      >
        {liste.hata && <VeriHatasi mesaj={liste.hata} yenile={liste.yenile} />}
        {liste.veri && aciklar.length === 0 && <p className="py-3 text-soluk">Takip edilen süre yok.</p>}
        <SureListesi sureler={aciklar} degisti={liste.yenile} />
        {bitenler.length > 0 && (
          <details className="mt-4">
            <summary className="cursor-pointer font-medium text-yesil">Yapılanlar ({bitenler.length})</summary>
            <SureListesi sureler={bitenler} degisti={liste.yenile} />
          </details>
        )}
      </Bolum>

      {eklenecek && (
        <SurePenceresi
          ilkDegerler={eklenecek}
          dosyaId={dosyaId}
          kapat={() => setEklenecek(null)}
          eklendi={() => {
            setEklenecek(null)
            liste.yenile()
          }}
        />
      )}
    </div>
  )
}
