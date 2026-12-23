import { useMemo } from 'react'
import { useVeri } from '../lib/useVeri'
import AtifBaglantisi from './AtifBaglantisi'
import { VeriHatasi } from './arayuz'

const tck = (no, fikra = null) => ({ kaynak: 'TCK', no, fikra })

function CezaHucresi({ suc }) {
  const temel = suc.cezalar.filter((ceza) => ceza.kisa)
  const diger = suc.cezalar.filter((ceza) => !ceza.kisa)
  return (
    <>
      <ul className="space-y-1">
        {temel.map((ceza, sira) => (
          <li key={sira} className="flex gap-2">
            {ceza.fikra && (
              <span className="w-10 shrink-0">
                <AtifBaglantisi atif={tck(suc.madde, ceza.fikra)}>
                  {suc.madde}/{ceza.fikra}
                </AtifBaglantisi>
              </span>
            )}
            <span>
              {ceza.kisa}
              {ceza.zamanasimi && (
                <span className="text-soluk"> · zamanaşımı {ceza.zamanasimi.yil} yıl</span>
              )}
            </span>
          </li>
        ))}
      </ul>
      {diger.length > 0 && (
        <details className="mt-1.5">
          <summary className="cursor-pointer text-yesil">Artırım, indirim ve diğer hükümler ({diger.length})</summary>
          <ul className="mt-1 space-y-1.5">
            {diger.map((ceza, sira) => (
              <li key={sira} className="text-soluk">
                {ceza.fikra && `${suc.madde}/${ceza.fikra}: `}
                {ceza.metin}
              </li>
            ))}
          </ul>
        </details>
      )}
    </>
  )
}

function SikayetHucresi({ sikayet }) {
  if (!sikayet.bagli) {
    return <span>Aranmaz</span>
  }
  return (
    <>
      <span>Şikâyete bağlı hâli var</span>
      <ul className="mt-1 space-y-1 text-soluk">
        {sikayet.dayanaklar.map((dayanak, sira) => (
          <li key={sira}>
            <AtifBaglantisi atif={tck(dayanak.madde, dayanak.fikra)} />
          </li>
        ))}
      </ul>
      {sikayet.istisna && <p className="mt-1 text-soluk">{sikayet.istisna}</p>}
    </>
  )
}

function UzlastirmaHucresi({ uzlastirma }) {
  return (
    <>
      <span>{uzlastirma.kapsamda ? 'Kapsamda' : 'Kapsam dışı'}</span>
      <p className="text-soluk">
        {uzlastirma.metin} ({uzlastirma.dayanak})
      </p>
    </>
  )
}

function OnodemeHucresi({ onodeme }) {
  if (!onodeme) {
    return <span className="text-soluk">Listede yok</span>
  }
  return (
    <>
      <span>Listede</span>
      <p className="text-soluk">
        {onodeme.kapsam && `${onodeme.kapsam} `}({onodeme.dayanak})
      </p>
    </>
  )
}

function SucTablosu({ suclar }) {
  return (
    <div className="usul-kapsayici">
      <table className="usul-tablosu w-full border-collapse text-[0.9375rem]">
        <thead>
          <tr className="border-b border-cizgi text-left text-soluk">
            <th className="w-[19%] py-2 pr-4 font-medium">Suç</th>
            <th className="w-[36%] py-2 pr-4 font-medium">Ceza</th>
            <th className="w-[15%] py-2 pr-4 font-medium">Şikâyet</th>
            <th className="w-[18%] py-2 pr-4 font-medium">Uzlaştırma</th>
            <th className="py-2 font-medium">Önödeme</th>
          </tr>
        </thead>
        <tbody>
          {suclar.map((suc) => (
            <tr key={suc.madde} className="border-b border-cizgi align-top">
              <th scope="row" className="py-3 pr-4 text-left font-medium">
                <AtifBaglantisi atif={tck(suc.madde)} />
                <span className="block">{suc.baslik}</span>
                {suc.guncellik.length > 0 && (
                  <span className="mt-1 block text-sm font-normal text-uyari">Veri setinden sonra değişti</span>
                )}
              </th>
              <td data-etiket="Ceza" className="py-3 pr-4">
                <CezaHucresi suc={suc} />
              </td>
              <td data-etiket="Şikâyet" className="py-3 pr-4">
                <SikayetHucresi sikayet={suc.sikayet} />
              </td>
              <td data-etiket="Uzlaştırma" className="py-3 pr-4">
                <UzlastirmaHucresi uzlastirma={suc.uzlastirma} />
              </td>
              <td data-etiket="Önödeme" className="py-3">
                <OnodemeHucresi onodeme={suc.onodeme} />
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}

// Kanun metninden kurallarla cikarilan usul tablosu (LLM kullanilmaz).
// oncelikli: mutalaada gecen maddeler; diger: yalnizca aramada bulunanlar.
export default function UsulTablosu({ oncelikli, diger = [] }) {
  const yol = useMemo(() => {
    const maddeler = [...new Set([...oncelikli, ...diger])]
    if (!maddeler.length) {
      return null
    }
    return `/usul?${maddeler.map((madde) => `madde=${madde}`).join('&')}`
  }, [oncelikli, diger])
  const { veri, hata, yenile } = useVeri(yol)

  if (hata) {
    return <VeriHatasi mesaj={hata} yenile={yenile} />
  }
  if (!veri?.maddeler.length) {
    return null
  }

  const oncelikliSuclar = veri.maddeler.filter((suc) => oncelikli.includes(suc.madde))
  const digerSuclar = veri.maddeler.filter((suc) => !oncelikli.includes(suc.madde))

  return (
    <section aria-labelledby="usul-tablosu">
      <h2 id="usul-tablosu" className="text-xl font-semibold">
        Ceza ve usul
      </h2>
      <p className="mt-1 max-w-[68ch] text-[0.9375rem] text-soluk">
        Bu tabloyu dil modeli yazmaz; veri setindeki kanun metninden kurallarla çıkarılır.
      </p>
      {oncelikliSuclar.length > 0 && (
        <div className="mt-2">
          <SucTablosu suclar={oncelikliSuclar} />
        </div>
      )}
      {digerSuclar.length > 0 && (
        <details className="mt-3" open={oncelikliSuclar.length === 0}>
          <summary className="cursor-pointer font-medium text-yesil">
            Aramada bulunan {oncelikliSuclar.length > 0 && 'diğer '}suçlar ({digerSuclar.length})
          </summary>
          <SucTablosu suclar={digerSuclar} />
        </details>
      )}
      <p className="mt-3 max-w-[68ch] text-[0.9375rem] text-soluk">
        Hükmün açıklanmasının geri bırakılması (<AtifBaglantisi atif={{ kaynak: 'CMK', no: 231, fikra: 5 }} />) ve
        tutuklama yasağı (<AtifBaglantisi atif={{ kaynak: 'CMK', no: 100, fikra: 4 }} />) somut cezaya ve olaya bağlıdır;
        tabloda yer almaz.
      </p>
    </section>
  )
}
