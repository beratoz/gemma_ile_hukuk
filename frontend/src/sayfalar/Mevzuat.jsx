import { useEffect, useMemo, useRef } from 'react'
import { Link, useNavigate, useParams, useSearchParams } from 'react-router'
import AramaSonuclari from '../components/AramaSonuclari'
import MaddeIcerigi from '../components/MaddeIcerigi'
import { Bildirim, SayfaBasligi, VeriHatasi, Yukleniyor } from '../components/arayuz'
import { useSayfaBasligi } from '../durum/baglamlar'
import { KAYNAK_ADLARI } from '../lib/atif'
import { kisaTarih } from '../lib/tarih'
import { useGecikmeli } from '../lib/useGecikmeli'
import { useVeri } from '../lib/useVeri'

const KAYNAKLAR = Object.keys(KAYNAK_ADLARI)

function bolumlereGrupla(maddeler) {
  const gruplar = []
  for (const madde of maddeler) {
    const ad = madde.bolum || madde.kisim || madde.kitap
    if (!gruplar.length || gruplar.at(-1).ad !== ad) {
      gruplar.push({ ad, maddeler: [] })
    }
    gruplar.at(-1).maddeler.push(madde)
  }
  return gruplar
}

function Icindekiler({ kaynak, no }) {
  const { veri, hata, yukleniyor, yenile } = useVeri(`/mevzuat/${kaynak}`)
  const gruplar = useMemo(() => bolumlereGrupla(veri?.maddeler || []), [veri])
  const secili = useRef(null)

  useEffect(() => {
    secili.current?.scrollIntoView({ block: 'nearest' })
  }, [no, veri])

  if (yukleniyor) {
    return <Yukleniyor />
  }
  if (hata) {
    return <VeriHatasi mesaj={hata} yenile={yenile} />
  }
  return gruplar.map((grup, sira) => (
    <section key={sira} className="mb-4">
      {grup.ad && <h2 className="px-2 pb-1 text-[0.9375rem] font-semibold">{grup.ad}</h2>}
      <ul>
        {grup.maddeler.map((madde) => (
          <li key={madde.no}>
            <Link
              ref={madde.no === no ? secili : undefined}
              to={`/mevzuat/${kaynak}/${madde.no}`}
              aria-current={madde.no === no ? 'page' : undefined}
              className={`flex gap-3 rounded px-2 py-1.5 text-[0.9375rem] hover:bg-yesil-acik ${madde.no === no ? 'bg-yesil-acik font-medium' : ''}`}
            >
              <span className="w-8 shrink-0 text-right tabular-nums text-soluk">{madde.no}</span>
              <span className={madde.mulga ? 'text-soluk line-through' : ''}>
                {madde.baslik}
                {madde.degisti && <span className="text-sm text-uyari"> · sonradan değişti</span>}
              </span>
            </Link>
          </li>
        ))}
      </ul>
    </section>
  ))
}

function VeriDurumu() {
  const { veri: durum } = useVeri('/mevzuat/durum')
  if (!durum) {
    return null
  }
  return (
    <div className="max-w-[60ch] space-y-4">
      <h2 className="text-xl font-semibold">Metinlerin güncelliği</h2>
      <p>
        {durum.veri_aciklamasi} Resmî metinle en son {kisaTarih(durum.kontrol_tarihi)} tarihinde karşılaştırıldı.
      </p>
      <Bildirim>
        <p className="font-semibold">Veri setinden sonra değişen maddeler</p>
        <ul className="mt-1 space-y-1">
          {durum.sonraki_degisiklikler.map((degisiklik, sira) => (
            <li key={sira}>
              <Link to={`/mevzuat/${degisiklik.kaynak}/${degisiklik.madde}`} className="font-medium underline underline-offset-2">
                {degisiklik.kaynak} {degisiklik.madde}
              </Link>
              : {degisiklik.ozet} ({kisaTarih(degisiklik.yururluk)})
            </li>
          ))}
        </ul>
      </Bildirim>
      {durum.kaynaklar
        .filter((kaynak) => kaynak.uyari)
        .map((kaynak) => (
          <Bildirim key={kaynak.kod}>{kaynak.uyari}</Bildirim>
        ))}
    </div>
  )
}

export default function Mevzuat() {
  const { kaynak: adresKaynagi, no: adresNo } = useParams()
  const kaynak = KAYNAKLAR.includes(adresKaynagi) ? adresKaynagi : 'TCK'
  const no = Number(adresNo) || null
  const git = useNavigate()
  const [parametreler, setParametreler] = useSearchParams()
  const girdi = parametreler.get('q') || ''
  const fikra = Number(parametreler.get('fikra')) || null
  const sorgu = useGecikmeli(girdi.trim())
  const arama = useVeri(sorgu ? `/mevzuat/ara?limit=30&kaynak=${kaynak}&q=${encodeURIComponent(sorgu)}` : null)
  useSayfaBasligi(no ? `${KAYNAK_ADLARI[kaynak]} ${no}` : 'Mevzuat')

  function maddeyeGit(atif) {
    const yeni = new URLSearchParams(girdi ? { q: girdi } : {})
    if (atif.fikra) {
      yeni.set('fikra', atif.fikra)
    }
    git({ pathname: `/mevzuat/${atif.kaynak}/${atif.no}`, search: yeni.toString() })
  }

  function aramayiDegistir(olay) {
    const deger = olay.target.value
    setParametreler(deger ? { q: deger } : {}, { replace: true })
  }

  return (
    <>
      <div className={no ? 'hidden lg:block' : ''}>
        <SayfaBasligi baslik="Mevzuat" />
      </div>
      <div className="grid grid-cols-1 gap-10 lg:grid-cols-[20rem_minmax(0,1fr)]">
        <div className={`min-w-0 lg:sticky lg:top-6 lg:block lg:self-start ${no ? 'hidden' : ''}`}>
          <div className="mb-3 space-y-2">
            <select
              value={kaynak}
              onChange={(olay) => git({ pathname: `/mevzuat/${olay.target.value}`, search: girdi && `?q=${encodeURIComponent(girdi)}` })}
              aria-label="Kaynak"
              className="girdi"
            >
              {KAYNAKLAR.map((kod) => (
                <option key={kod} value={kod}>
                  {KAYNAK_ADLARI[kod]}
                </option>
              ))}
            </select>
            <input
              type="search"
              value={girdi}
              onChange={aramayiDegistir}
              aria-label={`${KAYNAK_ADLARI[kaynak]} içinde ara`}
              placeholder="Numara veya konu"
              className="girdi"
            />
          </div>
          <nav aria-label="Maddeler" className="-mx-2 px-2 lg:h-[calc(100dvh-15rem)] lg:overflow-y-auto">
            {!sorgu && <Icindekiler kaynak={kaynak} no={no} />}
            {arama.yukleniyor && <Yukleniyor metin="Aranıyor…" />}
            {arama.hata && <VeriHatasi mesaj={arama.hata} yenile={arama.yenile} />}
            {arama.veri?.sonuclar.length === 0 && (
              <p className="text-soluk">Bu kaynakta eşleşen madde yok. Başka bir kelime deneyin.</p>
            )}
            {arama.veri && (
              <AramaSonuclari sonuclar={arama.veri.sonuclar} sec={maddeyeGit} secili={no ? { kaynak, no } : null} />
            )}
          </nav>
        </div>

        <div className={`min-w-0 max-w-[46rem] ${no ? '' : 'hidden lg:block'}`}>
          {no ? (
            <>
              <Link
                to={{ pathname: `/mevzuat/${kaynak}`, search: girdi && `?q=${encodeURIComponent(girdi)}` }}
                className="mb-3 inline-block py-1 text-yesil underline underline-offset-[3px] lg:hidden"
              >
                Maddelere dön
              </Link>
              <MaddeIcerigi atif={{ kaynak, no, fikra }} git={maddeyeGit} />
            </>
          ) : (
            <VeriDurumu />
          )}
        </div>
      </div>
    </>
  )
}
