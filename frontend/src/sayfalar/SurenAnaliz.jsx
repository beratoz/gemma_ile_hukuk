import { useId, useState } from 'react'
import { Navigate } from 'react-router'
import { Square } from 'lucide-react'
import AnalizBelgesi from '../components/AnalizBelgesi'
import AsamaCizelgesi from '../components/AsamaCizelgesi'
import OlayFormu from '../components/OlayFormu'
import { Bildirim, Dugme, SayfaBasligi } from '../components/arayuz'
import { kayitGovdesi } from '../durum/analizDurumu'
import { useAnaliz, useSayfaBasligi } from '../durum/baglamlar'
import { bugunMetni } from '../lib/tarih'

const BASLIKLAR = {
  calisiyor: 'Analiz sürüyor',
  ek_soru: 'Bir bilgi daha gerekiyor',
  tamam: 'Analiz hazır',
  yetersiz: 'Bu bilgiyle analiz yapılamadı',
  hata: 'Analiz tamamlanamadı',
  durduruldu: 'Analiz durduruldu',
}

function EkSoruFormu({ analiz, baslat }) {
  const [yanit, setYanit] = useState('')
  const id = useId()

  function gonder(ekBilgi) {
    baslat({ soru: analiz.soru, dosyaId: analiz.dosyaId, ekSoru: analiz.sorulan, ekBilgi })
  }

  return (
    <form
      onSubmit={(olay) => {
        olay.preventDefault()
        gonder(yanit.trim())
      }}
      className="mb-9 max-w-[44rem] rounded-lg bg-yesil-acik p-5"
    >
      <label htmlFor={id} className="text-lg font-semibold">
        {analiz.sorulan}
      </label>
      <textarea
        id={id}
        value={yanit}
        onChange={(olay) => setYanit(olay.target.value)}
        rows={3}
        maxLength={1200}
        autoFocus
        className="girdi mt-3"
      />
      <div className="mt-3 flex flex-wrap gap-2">
        <Dugme type="submit" tur="birincil" disabled={!yanit.trim()}>
          Yanıtla ve analiz et
        </Dugme>
        <Dugme tur="sade" className="!whitespace-normal" onClick={() => gonder('')}>
          Bilmiyorum, eldeki bilgiyle analiz et
        </Dugme>
      </div>
    </form>
  )
}

function YenidenDeneme({ analiz, baslat }) {
  const [duzenleniyor, setDuzenleniyor] = useState(false)
  if (duzenleniyor) {
    return (
      <OlayFormu
        ilkSoru={analiz.soru}
        ilkDosyaId={analiz.dosyaId}
        gonderildi={() => setDuzenleniyor(false)}
      />
    )
  }

  const { soru, dosyaId, ekSoru, ekBilgi } = analiz
  return (
    <div className="flex flex-wrap gap-2">
      {analiz.durum !== 'yetersiz' && (
        <Dugme tur="birincil" onClick={() => baslat({ soru, dosyaId, ekSoru, ekBilgi })}>
          Yeniden dene
        </Dugme>
      )}
      <Dugme onClick={() => setDuzenleniyor(true)}>Olayı düzenle</Dugme>
    </div>
  )
}

export default function SurenAnaliz() {
  const { analiz, baslat, durdur, kaydet } = useAnaliz()
  useSayfaBasligi(analiz ? BASLIKLAR[analiz.durum] : '')

  if (!analiz) {
    return <Navigate to="/" replace />
  }
  if (analiz.kayit) {
    return <Navigate to={`/analizler/${analiz.kayit.id}`} replace />
  }

  const { durum } = analiz
  const kaydedilebilir = ['tamam', 'hata', 'durduruldu'].includes(durum) && analiz.mutalaa
  const yenidenDenenebilir = ['yetersiz', 'hata', 'durduruldu'].includes(durum)

  return (
    <>
      <SayfaBasligi baslik={BASLIKLAR[durum]}>
        {durum === 'calisiyor' && (
          <Dugme ikon={Square} onClick={durdur}>
            Durdur
          </Dugme>
        )}
        {kaydedilebilir && (
          <Dugme onClick={() => kaydet(kayitGovdesi(analiz))}>
            {durum === 'tamam' ? 'Analizi kaydet' : 'Yarım metni kaydet'}
          </Dugme>
        )}
      </SayfaBasligi>

      {[analiz.hata, analiz.kayitHatasi].filter(Boolean).map((mesaj) => (
        <Bildirim key={mesaj} tur="hata" className="mb-6">
          {mesaj}
        </Bildirim>
      ))}
      {durum === 'ek_soru' && <EkSoruFormu key={analiz.baslangic} analiz={analiz} baslat={baslat} />}
      {durum === 'yetersiz' && <p className="mb-6 max-w-[68ch]">{analiz.mutalaa}</p>}
      {yenidenDenenebilir && (
        <div className="mb-9 max-w-[52rem]">
          <YenidenDeneme analiz={analiz} baslat={baslat} />
        </div>
      )}

      <AnalizBelgesi
        analiz={durum === 'yetersiz' ? { ...analiz, mutalaa: '' } : analiz}
        baslik="Analiz"
        tarih={bugunMetni()}
        yanUst={durum !== 'yetersiz' && durum !== 'ek_soru' && <AsamaCizelgesi analiz={analiz} />}
      />
    </>
  )
}
