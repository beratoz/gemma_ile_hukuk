import { useMemo, useRef, useState } from 'react'
import { Copy, Download, Printer } from 'lucide-react'
import { atifYazisi, referansiOku } from '../lib/atif'
import { wordIndir } from '../lib/disaAktar'
import AtifBaglantisi from './AtifBaglantisi'
import AtifDenetimi from './AtifDenetimi'
import MutalaaMetni from './MutalaaMetni'
import UsulTablosu from './UsulTablosu'
import { Bildirim, Dugme } from './arayuz'

const MAKS_USUL_MADDESI = 15

function benzersizTckMaddeleri(atiflar) {
  const numaralar = atiflar.filter((atif) => atif.kaynak.startsWith('TCK')).map((atif) => atif.no)
  return [...new Set(numaralar)].slice(0, MAKS_USUL_MADDESI)
}

function Eylemler({ analiz, baslik, tarih, dosyaAdi, mutalaaKutusu }) {
  const [bilgi, setBilgi] = useState(null)

  async function dene(islem, basariMetni) {
    try {
      await islem()
      setBilgi({ metin: basariMetni })
    } catch {
      setBilgi({ hata: true, metin: 'İşlem tamamlanamadı. Yeniden deneyin.' })
    }
  }

  const kopyala = () => dene(() => navigator.clipboard.writeText(mutalaaKutusu.current.innerText), 'Mütalaa kopyalandı.')
  const indir = () =>
    dene(
      () =>
        wordIndir({
          baslik,
          dosyaAdi,
          tarih,
          soru: analiz.soru,
          ekSoru: analiz.ekSoru,
          ekBilgi: analiz.ekBilgi,
          mutalaaOgesi: mutalaaKutusu.current,
          atiflar: analiz.atiflar,
        }),
      'Word belgesi hazırlandı.',
    )

  return (
    <div className="yazdirma-gizle mt-5 flex flex-wrap items-center gap-2">
      <Dugme ikon={Download} onClick={indir}>
        Word indir
      </Dugme>
      <Dugme ikon={Copy} onClick={kopyala}>
        Kopyala
      </Dugme>
      <Dugme ikon={Printer} onClick={() => window.print()}>
        Yazdır
      </Dugme>
      {bilgi && (
        <span role="status" className={`text-[0.9375rem] ${bilgi.hata ? 'text-hata' : 'text-yesil'}`}>
          {bilgi.metin}
        </span>
      )}
    </div>
  )
}

function Kaynaklar({ kavramlar, referanslar }) {
  return (
    <section aria-labelledby="kaynaklar">
      <h2 id="kaynaklar" className="font-semibold">
        Modele verilen kaynaklar
      </h2>
      <ul className="mt-1.5 flex flex-wrap gap-x-3 gap-y-1 text-[0.9375rem]">
        {referanslar.map((referans) => {
          const atif = referansiOku(referans)
          return (
            <li key={referans}>
              <AtifBaglantisi atif={atif}>{atifYazisi(atif)}</AtifBaglantisi>
            </li>
          )
        })}
      </ul>
      {kavramlar.length > 0 && (
        <p className="mt-2 text-[0.9375rem] text-soluk">Aranan kavramlar: {kavramlar.join(', ')}</p>
      )}
    </section>
  )
}

// Analiz belgesi: suren, yeni biten ve kayitli analizler ayni gorunumu kullanir.
// Usul tablosu kaynaklar bulunur bulunmaz gorunur; mutalaa yazilirken okunabilir.
export default function AnalizBelgesi({ analiz, baslik, tarih, dosyaAdi = '', yanUst, yanAlt }) {
  const mutalaaKutusu = useRef(null)
  const suruyor = analiz.durum === 'calisiyor'

  const aramadaBulunan = useMemo(
    () => benzersizTckMaddeleri(analiz.referanslar.map(referansiOku)),
    [analiz.referanslar],
  )
  const mutalaadaGecen = useMemo(() => benzersizTckMaddeleri(analiz.atiflar || []), [analiz.atiflar])

  return (
    <div className="kapsayici">
      <div className="analiz-izgara">
        <div className="min-w-0 space-y-9">
          <section aria-labelledby="olay">
            <h2 id="olay" className="text-xl font-semibold">
              Olay
            </h2>
            <p className="mt-2 max-w-[68ch] whitespace-pre-line leading-relaxed">{analiz.soru}</p>
            {analiz.ekSoru && (
              <dl className="mt-3 max-w-[68ch] leading-relaxed">
                <dt className="text-soluk">{analiz.ekSoru}</dt>
                <dd>{analiz.ekBilgi || 'Ek bilgi verilmedi.'}</dd>
              </dl>
            )}
          </section>

          {analiz.referanslar.length > 0 && <UsulTablosu oncelikli={mutalaadaGecen} diger={aramadaBulunan} />}

          {(analiz.mutalaa || suruyor) && (
            <section aria-labelledby="mutalaa">
              <h2 id="mutalaa" className="text-xl font-semibold">
                Mütalaa
              </h2>
              <p className="mb-4 mt-1 max-w-[68ch] text-[0.9375rem] text-soluk">
                {analiz.model ? `${analiz.model.split('/').at(-1)} modeli yazdı.` : 'Dil modeli yazar.'} Taslaktır; altı
                çizili atıflara tıklayıp kanun metniyle karşılaştırın.
              </p>
              <div ref={mutalaaKutusu} aria-busy={suruyor}>
                {analiz.mutalaa ? (
                  <MutalaaMetni metin={analiz.mutalaa} atiflar={analiz.atiflar} />
                ) : (
                  <p className="suruyor text-soluk">Mütalaa hazırlanıyor…</p>
                )}
              </div>
              {['hata', 'durduruldu'].includes(analiz.durum) && (
                <Bildirim className="mt-4">Bu metin yarım kaldı.</Bildirim>
              )}
              {analiz.atiflar && (
                <Eylemler
                  analiz={analiz}
                  baslik={baslik}
                  tarih={tarih}
                  dosyaAdi={dosyaAdi}
                  mutalaaKutusu={mutalaaKutusu}
                />
              )}
            </section>
          )}
        </div>

        <div className="analiz-yan min-w-0 space-y-7">
          {yanUst}
          {analiz.atiflar && <AtifDenetimi atiflar={analiz.atiflar} kaynaksizAraliklar={analiz.kaynaksizAraliklar} />}
          {analiz.referanslar.length > 0 && (
            <Kaynaklar kavramlar={analiz.kavramlar} referanslar={analiz.referanslar} />
          )}
          {yanAlt}
        </div>
      </div>
    </div>
  )
}
