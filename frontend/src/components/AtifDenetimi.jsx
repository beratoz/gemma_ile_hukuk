import { Bildirim } from './arayuz'
import AtifBaglantisi from './AtifBaglantisi'
import { atifAnahtari } from '../lib/atif'

function sorunlariYaz(atif) {
  const sorunlar = []
  if (atif.durum === 'gecersiz') {
    sorunlar.push({ agir: true, metin: 'Kanunda böyle bir madde veya fıkra yok.' })
  }
  if (atif.ad_uyusmazligi) {
    sorunlar.push({ agir: true, metin: `Mütalaada “${atif.ad_uyusmazligi}” deniyor; maddenin başlığı “${atif.baslik}”.` })
  }
  if (atif.mulga) {
    sorunlar.push({ agir: true, metin: 'Yürürlükten kaldırılmış.' })
  }
  if (atif.durum === 'veride_yok') {
    sorunlar.push({ metin: 'Metni veri setinde yok; resmî metinden bakın.' })
  }
  if (atif.durum === 'kaynak_disi') {
    sorunlar.push({ metin: 'Model bu maddeyi metnini görmeden yazdı.' })
  }
  if (atif.degisti) {
    sorunlar.push({ metin: 'Madde, veri setinden sonra değişti.' })
  }
  return sorunlar
}

// Mutalaadaki atiflarin kanun verisiyle kural tabanli karsilastirmasi.
export default function AtifDenetimi({ atiflar, kaynaksizAraliklar }) {
  const denetlenen = atiflar.map((atif) => ({ atif, sorunlar: sorunlariYaz(atif) }))
  const sorunlu = denetlenen.filter(({ sorunlar }) => sorunlar.length)
  const temiz = denetlenen.filter(({ sorunlar }) => !sorunlar.length)

  return (
    <section aria-labelledby="atif-denetimi">
      <h2 id="atif-denetimi" className="font-semibold">
        Atıf denetimi
      </h2>

      {atiflar.length === 0 && (
        <p className="mt-1 text-[0.9375rem] text-soluk">Mütalaada madde atfı yok; dayanakları kendiniz kontrol edin.</p>
      )}

      {sorunlu.length > 0 && (
        <ul className="mt-2 space-y-2.5">
          {sorunlu.map(({ atif, sorunlar }) => (
            <li key={atifAnahtari(atif)} className="text-[0.9375rem]">
              <AtifBaglantisi atif={atif} durum={atif.durum} />
              {sorunlar.map((sorun) => (
                <p key={sorun.metin} className={sorun.agir ? 'text-hata' : 'text-uyari'}>
                  {sorun.metin}
                </p>
              ))}
            </li>
          ))}
        </ul>
      )}

      {kaynaksizAraliklar.length > 0 && (
        <Bildirim className="mt-3">
          Kaynaklarda bulunmayan ceza aralığı: {kaynaksizAraliklar.join('; ')}.
        </Bildirim>
      )}

      {temiz.length > 0 && (
        <div className="mt-3 text-[0.9375rem]">
          <p className="text-soluk">{sorunlu.length ? 'Sorun bulunmayanlar' : 'Bütün atıflar kaynaklarda bulundu'}</p>
          <ul className="mt-1 space-y-1">
            {temiz.map(({ atif }) => (
              <li key={atifAnahtari(atif)}>
                <AtifBaglantisi atif={atif} /> <span className="text-soluk">{atif.baslik}</span>
              </li>
            ))}
          </ul>
        </div>
      )}
      <p className="mt-3 text-sm text-soluk">
        Denetim, maddenin var olduğunu ve adını karşılaştırır; yorumun doğruluğunu ölçmez.
      </p>
    </section>
  )
}
