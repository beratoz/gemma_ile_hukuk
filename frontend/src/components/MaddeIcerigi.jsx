import { useEffect, useRef, useState } from 'react'
import { ChevronLeft, ChevronRight, Copy, ExternalLink } from 'lucide-react'
import { api } from '../lib/api'
import { KAYNAK_ADLARI, atifYazisi } from '../lib/atif'
import { bentlereBol } from '../lib/kanunMetni'
import { kisaTarih } from '../lib/tarih'
import { useVeri } from '../lib/useVeri'
import AtifBaglantisi from './AtifBaglantisi'
import DosyaSecici from './DosyaSecici'
import { Bildirim, Dugme, IkonDugmesi, VeriHatasi, Yukleniyor } from './arayuz'

const BENT_GIRINTILERI = ['', 'mt-1 pl-5', 'mt-1 pl-10']
const SABITLENEBILENLER = ['TCK', 'CMK', 'CGTIK']

function duzMetin(madde) {
  const fikralar = madde.fikralar.map((fikra) =>
    fikra.bolumler
      .filter((bolum) => bolum.tur === 'metin')
      .map((bolum) => bolum.metin)
      .join('\n'),
  )
  const numarali = fikralar.map((metin, sira) => {
    const no = madde.fikralar[sira].no
    return no ? `(${no}) ${metin}` : metin
  })
  return `${KAYNAK_ADLARI[madde.kaynak]} Madde ${madde.no} - ${madde.baslik}\n${numarali.join('\n') || madde.metin}`
}

function KanunMetni({ madde, seciliFikra }) {
  const secili = useRef(null)

  useEffect(() => {
    secili.current?.scrollIntoView({ block: 'nearest' })
  }, [madde, seciliFikra])

  if (!madde.fikralar.length) {
    return <p className="whitespace-pre-line font-serif text-[1.0625rem] leading-[1.65]">{madde.metin}</p>
  }
  return (
    <div className="space-y-3 font-serif text-[1.0625rem] leading-[1.65]">
      {madde.fikralar.map((fikra, sira) => {
        const seciliMi = seciliFikra !== null && fikra.no === seciliFikra
        return (
          <div
            key={sira}
            ref={seciliMi ? secili : undefined}
            className={seciliMi ? '-mx-3 rounded bg-yesil-acik px-3 py-2' : undefined}
          >
            {fikra.bolumler.map((bolum, bolumSirasi) =>
              bolum.tur === 'dipnot' ? (
                <p key={bolumSirasi} className="my-2 whitespace-pre-line font-sans text-sm leading-normal text-soluk">
                  {bolum.metin}
                </p>
              ) : (
                bentlereBol(bolum.metin).map((satir, satirSirasi) => (
                  <p key={`${bolumSirasi}-${satirSirasi}`} className={`whitespace-pre-line ${BENT_GIRINTILERI[satir.duzey]}`}>
                    {bolumSirasi === 0 && satirSirasi === 0 && fikra.no && <strong>({fikra.no}) </strong>}
                    {satir.metin}
                  </p>
                ))
              ),
            )}
          </div>
        )
      })}
    </div>
  )
}

function UsulOzeti({ usul }) {
  const satirlar = [
    ['Şikâyet', usul.sikayet.bagli ? 'Şikâyete bağlı hâli var' : 'Aranmaz'],
    ['Uzlaştırma', usul.uzlastirma.kapsamda ? `Kapsamda (${usul.uzlastirma.dayanak})` : `Kapsam dışı (${usul.uzlastirma.dayanak})`],
    ['Önödeme', usul.onodeme ? `Listede (${usul.onodeme.dayanak})` : 'Listede yok'],
  ]
  const zamanasimlari = [...new Set(usul.cezalar.filter((ceza) => ceza.zamanasimi).map((ceza) => ceza.zamanasimi.yil))]
  if (zamanasimlari.length) {
    satirlar.push(['Dava zamanaşımı', `${zamanasimlari.sort((a, b) => a - b).join(' veya ')} yıl, cezaya göre (TCK 66/1)`])
  }
  return (
    <dl className="grid grid-cols-[auto_minmax(0,1fr)] gap-x-4 gap-y-1 text-[0.9375rem]">
      {satirlar.map(([ad, deger]) => (
        <div key={ad} className="contents">
          <dt className="text-soluk">{ad}</dt>
          <dd>{deger}</dd>
        </div>
      ))}
      {usul.sikayet.dayanaklar.length > 0 && (
        <div className="contents">
          <dt className="text-soluk">Şikâyet dayanağı</dt>
          <dd className="flex flex-wrap gap-x-3">
            {usul.sikayet.dayanaklar.map((dayanak, sira) => (
              <AtifBaglantisi key={sira} atif={{ kaynak: 'TCK', no: dayanak.madde, fikra: dayanak.fikra }} />
            ))}
          </dd>
        </div>
      )}
    </dl>
  )
}

function UzunMetin({ baslik, metin }) {
  if (!metin) {
    return null
  }
  return (
    <details className="border-t border-cizgi py-3">
      <summary className="cursor-pointer font-medium text-yesil">{baslik}</summary>
      <p className="mt-2 whitespace-pre-line font-serif leading-[1.65]">{metin}</p>
    </details>
  )
}

function Sabitle({ madde }) {
  const [sonuc, setSonuc] = useState(null)

  async function sabitle(dosyaId) {
    if (!dosyaId) {
      return
    }
    try {
      await api.koy(`/dosyalar/${dosyaId}/maddeler/${madde.kaynak}/${madde.no}`)
      setSonuc({ metin: 'Madde dosyaya eklendi.' })
    } catch (hata) {
      setSonuc({ hata: true, metin: hata.message })
    }
  }

  return (
    <div className="min-w-0 flex-1">
      <DosyaSecici bosMetin="Dosyaya ekle…" degistir={sabitle} className="!min-h-10 !py-1.5 !text-[0.9375rem]" />
      {sonuc && (
        <p role="status" className={`mt-1 text-sm ${sonuc.hata ? 'text-hata' : 'text-yesil'}`}>
          {sonuc.metin}
        </p>
      )}
    </div>
  )
}

function KopyalaDugmesi({ metin }) {
  const [kopyalandi, setKopyalandi] = useState(false)
  async function kopyala() {
    await navigator.clipboard.writeText(metin)
    setKopyalandi(true)
    setTimeout(() => setKopyalandi(false), 2000)
  }
  return (
    <Dugme ikon={Copy} onClick={kopyala}>
      {kopyalandi ? 'Kopyalandı' : 'Kopyala'}
    </Dugme>
  )
}

// Bir maddenin metni, usul ozeti, gerekcesi ve doktrini. Hem yan panelde hem Mevzuat sayfasinda kullanilir.
export default function MaddeIcerigi({ atif, git, BaslikOgesi = 'h2' }) {
  const { kaynak, no, fikra } = atif
  const { veri: madde, hata, yukleniyor, yenile } = useVeri(`/mevzuat/${kaynak}/${no}`)
  const { veri: durum } = useVeri('/mevzuat/durum')
  const kaynakBilgisi = durum?.kaynaklar.find((kayit) => kayit.kod === kaynak)

  if (yukleniyor) {
    return <Yukleniyor />
  }
  if (hata) {
    return (
      <div className="space-y-3">
        <BaslikOgesi className="text-xl font-semibold">{atifYazisi({ kaynak, no })}</BaslikOgesi>
        <VeriHatasi mesaj={hata} yenile={yenile} />
        {kaynakBilgisi?.resmi_adres && <ResmiMetin adres={kaynakBilgisi.resmi_adres} />}
      </div>
    )
  }

  const fikraYok = fikra !== null && madde.fikralar.length > 0 && !madde.fikralar.some((kayit) => kayit.no === fikra)

  return (
    <article className="space-y-4">
      <div className="flex items-start justify-between gap-2">
        <div className="min-w-0">
          <p className="text-soluk">
            {kaynakBilgisi?.ad || KAYNAK_ADLARI[kaynak]}, madde {no}
          </p>
          <BaslikOgesi className="text-xl font-semibold leading-snug">{madde.baslik}</BaslikOgesi>
        </div>
        <div className="flex shrink-0">
          <IkonDugmesi
            ikon={ChevronLeft}
            ad="Önceki madde"
            disabled={!madde.onceki}
            onClick={() => git({ kaynak, no: madde.onceki, fikra: null })}
          />
          <IkonDugmesi
            ikon={ChevronRight}
            ad="Sonraki madde"
            disabled={!madde.sonraki}
            onClick={() => git({ kaynak, no: madde.sonraki, fikra: null })}
          />
        </div>
      </div>

      {madde.mulga && <Bildirim tur="hata">Bu madde yürürlükten kaldırılmış.</Bildirim>}
      {madde.guncellik.map((degisiklik) => (
        <Bildirim key={degisiklik.ozet}>
          Aşağıdaki metin güncel değil. {degisiklik.ozet} ({kisaTarih(degisiklik.yururluk)})
        </Bildirim>
      ))}
      {madde.kaynak_uyarisi && <Bildirim>{madde.kaynak_uyarisi}</Bildirim>}
      {fikraYok && (
        <Bildirim tur="hata">
          Bu maddenin {fikra}. fıkrası yok. Atıf hatalı olabilir.
        </Bildirim>
      )}

      <KanunMetni madde={madde} seciliFikra={fikra} />

      <div className="yazdirma-gizle flex flex-wrap items-start gap-2">
        <KopyalaDugmesi metin={duzMetin(madde)} />
        {SABITLENEBILENLER.includes(kaynak) && <Sabitle key={`${kaynak}-${no}`} madde={madde} />}
      </div>

      {madde.usul && (
        <section className="border-t border-cizgi pt-3">
          <h3 className="mb-2 font-semibold">Usul özeti</h3>
          <UsulOzeti usul={madde.usul} />
        </section>
      )}

      <div className="border-b border-cizgi">
        <UzunMetin baslik="Madde gerekçesi" metin={madde.gerekce} />
        <UzunMetin baslik="Doktrin ve içtihat notları" metin={madde.doktrin} />
      </div>
      {kaynakBilgisi?.resmi_adres && <ResmiMetin adres={kaynakBilgisi.resmi_adres} />}
    </article>
  )
}

function ResmiMetin({ adres }) {
  return (
    <a
      href={adres}
      target="_blank"
      rel="noreferrer"
      className="yazdirma-gizle inline-flex items-center gap-1.5 text-[0.9375rem] text-yesil underline underline-offset-[3px]"
    >
      <ExternalLink size={16} aria-hidden="true" />
      Güncel metni mevzuat.gov.tr’de aç
    </a>
  )
}
