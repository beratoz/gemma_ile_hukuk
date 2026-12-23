import { useId, useState } from 'react'
import { Link, useNavigate } from 'react-router'
import { useAnaliz } from '../durum/baglamlar'
import { Dugme } from './arayuz'
import DosyaSecici from './DosyaSecici'

const EN_AZ = 3
const EN_COK = 2000
const SAYAC_ESIGI = 1700

const ORNEKLER = [
  {
    ad: 'Kavga ve hakaret',
    metin: 'Trafikte tartıştığım kişi bana küfretti, ardından yüzüme tokat attı. Doktor raporunda basit tıbbi müdahaleyle giderilir yazıyor.',
  },
  {
    ad: 'Gece eve girme',
    metin: 'Eski eşim gece saat 02.00’de kapıyı kırarak evime girdi ve “Seni yaşatmam” dedi. Evden bir şey almadı.',
  },
  {
    ad: 'Tek madde sorusu',
    metin: 'TCK 116 neyi düzenler?',
  },
]

// Olay yazma alani. Ana sayfada, dosya sayfasinda ve "yeniden analiz"de kullanilir.
export default function OlayFormu({ ilkSoru = '', ilkDosyaId = null, dosyaSabit = false, ornekGoster = false, gonderildi }) {
  const [soru, setSoru] = useState(ilkSoru)
  const [dosyaId, setDosyaId] = useState(ilkDosyaId)
  const { baslat, calisiyor } = useAnaliz()
  const git = useNavigate()
  const olayId = useId()
  const dosyaAlanId = useId()

  const metin = soru.trim()
  const gonderilebilir = metin.length >= EN_AZ && !calisiyor

  function gonder(olay) {
    olay.preventDefault()
    if (!gonderilebilir) {
      return
    }
    baslat({ soru: metin, dosyaId })
    gonderildi?.()
    git('/analiz')
  }

  function tusaBasildi(olay) {
    if (olay.key === 'Enter' && (olay.ctrlKey || olay.metaKey)) {
      gonder(olay)
    }
  }

  return (
    <form onSubmit={gonder}>
      <label htmlFor={olayId} className="mb-1.5 block font-medium">
        Olay veya soru
      </label>
      <textarea
        id={olayId}
        value={soru}
        onChange={(olay) => setSoru(olay.target.value)}
        onKeyDown={tusaBasildi}
        rows={7}
        maxLength={EN_COK}
        placeholder="Kim, ne zaman, nerede, ne yaptı? Rapor, tanık, şikâyet gibi bilinenleri de yazın."
        className="girdi min-h-44 resize-y !px-4 !py-3 text-[1.0625rem] leading-relaxed"
      />
      {soru.length > SAYAC_ESIGI && (
        <p className="mt-1 text-right text-sm tabular-nums text-soluk">
          {soru.length} / {EN_COK} karakter
        </p>
      )}

      {ornekGoster && !soru && (
        <div className="mt-2 flex flex-wrap items-center gap-x-4 gap-y-1 text-[0.9375rem]">
          <span className="text-soluk">Örnekle deneyin:</span>
          {ORNEKLER.map((ornek) => (
            <button
              key={ornek.ad}
              type="button"
              onClick={() => setSoru(ornek.metin)}
              className="py-1 text-yesil underline underline-offset-[3px]"
            >
              {ornek.ad}
            </button>
          ))}
        </div>
      )}

      <div className="mt-3 flex flex-wrap items-end justify-between gap-3">
        {dosyaSabit ? (
          <span />
        ) : (
          <div className="w-full sm:w-72">
            <label htmlFor={dosyaAlanId} className="mb-1 block text-[0.9375rem] text-soluk">
              Kaydedileceği dosya (isteğe bağlı)
            </label>
            <DosyaSecici id={dosyaAlanId} deger={dosyaId} degistir={setDosyaId} />
          </div>
        )}
        <Dugme type="submit" tur="birincil" disabled={!gonderilebilir} title="Ctrl + Enter" className="min-h-11 px-6">
          Analiz et
        </Dugme>
      </div>
      {calisiyor && (
        <p className="mt-2 text-[0.9375rem] text-soluk">
          Bir analiz sürüyor; bitince yenisini başlatabilirsiniz.{' '}
          <Link to="/analiz" className="text-yesil underline underline-offset-[3px]">
            Süren analize git
          </Link>
        </p>
      )}
    </form>
  )
}
