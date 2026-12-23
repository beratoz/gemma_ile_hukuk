import { Link } from 'react-router'
import AnalizListesi from '../components/AnalizListesi'
import DosyaListesi from '../components/DosyaListesi'
import OlayFormu from '../components/OlayFormu'
import SureListesi from '../components/SureListesi'
import { Bolum, VeriHatasi } from '../components/arayuz'
import { useSayfaBasligi } from '../durum/baglamlar'
import { useVeri } from '../lib/useVeri'

function BolumBaglantisi({ yol, children }) {
  return (
    <Link to={yol} className="text-[0.9375rem] text-yesil underline underline-offset-[3px]">
      {children}
    </Link>
  )
}

export default function AnaSayfa() {
  useSayfaBasligi('')
  const { veri: ozet, hata, yenile } = useVeri('/ozet')

  return (
    <div className="space-y-12">
      <section className="max-w-[52rem]">
        <h1 className="text-[2rem] font-semibold leading-tight">Olayı yazın, maddelere dayanarak inceleyelim</h1>
        <p className="mb-5 mt-2 max-w-[68ch] text-soluk">
          Ceza aralığı, şikâyet ve uzlaştırma bilgisi kanun metninden çıkarılır. Mütalaayı bilgisayarınızdaki model
          yazar, atıfları ayrıca denetlenir.
        </p>
        <OlayFormu ornekGoster />
      </section>

      {hata && <VeriHatasi mesaj={hata} yenile={yenile} />}

      {ozet && (
        <div className="grid grid-cols-1 gap-10 lg:grid-cols-2">
          <Bolum
            baslik="Yaklaşan süreler"
            eylem={
              <BolumBaglantisi yol="/sureler">
                {ozet.acik_sure_sayisi ? `Tümü (${ozet.acik_sure_sayisi})` : 'Süre hesapla'}
              </BolumBaglantisi>
            }
          >
            {ozet.sureler.length ? (
              <SureListesi sureler={ozet.sureler} degisti={yenile} silinebilir={false} />
            ) : (
              <p className="py-3 text-soluk">
                Takip edilen süre yok. Tebliğ tarihinden son günü hesaplayıp buraya ekleyebilirsiniz.
              </p>
            )}
          </Bolum>

          <Bolum
            baslik="Açık dosyalar"
            eylem={
              <BolumBaglantisi yol="/dosyalar">
                {ozet.acik_dosya_sayisi ? `Tümü (${ozet.acik_dosya_sayisi})` : 'Dosya aç'}
              </BolumBaglantisi>
            }
          >
            {ozet.dosyalar.length ? (
              <DosyaListesi dosyalar={ozet.dosyalar} />
            ) : (
              <p className="py-3 text-soluk">
                Açık dosya yok. Dosya açarsanız analizler, süreler ve notlar bir arada durur.
              </p>
            )}
          </Bolum>

          {ozet.analizler.length > 0 && (
            <Bolum
              className="lg:col-span-2"
              baslik="Son analizler"
              eylem={<BolumBaglantisi yol="/analizler">Tümü</BolumBaglantisi>}
            >
              <AnalizListesi analizler={ozet.analizler} />
            </Bolum>
          )}
        </div>
      )}
    </div>
  )
}
