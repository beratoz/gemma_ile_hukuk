import { useCallback, useEffect, useMemo, useReducer, useRef } from 'react'
import { ANALIZ_ADRESI, api } from '../lib/api'
import { analizIstegiGonder } from '../lib/sse'
import { otomatikKayitAcikMi } from '../lib/tercih'
import { analizIndirgeyici, kayitGovdesi } from './analizDurumu'
import { AnalizBaglami } from './baglamlar'

const ZAMAN_ASIMI_MS = 660_000
// Her token icin ayri cizim yapmak yerine gelen metin kisa araliklarla ekrana yazilir.
const YAZMA_ARALIGI_MS = 80

function istekGovdesi(istek) {
  const govde = { soru: istek.soru }
  if (istek.ekSoru) {
    govde.ek_soru = istek.ekSoru
    govde.ek_bilgi = istek.ekBilgi
    govde.ek_soru_yanitlandi = true
  }
  return govde
}

export default function AnalizSaglayici({ children }) {
  const [analiz, gonder] = useReducer(analizIndirgeyici, null)
  const aktif = useRef(null)

  const kaydet = useCallback(async (govde) => {
    try {
      gonder({ tur: 'kaydedildi', kayit: await api.ekle('/analizler', govde) })
    } catch (hata) {
      gonder({ tur: 'kayit_hatasi', mesaj: `Analiz kaydedilemedi. ${hata.message}` })
    }
  }, [])

  const baslat = useCallback(
    async ({ soru, dosyaId = null, ekSoru = '', ekBilgi = '' }) => {
      if (aktif.current) {
        return
      }
      const istek = { soru, dosyaId, ekSoru, ekBilgi }
      const kontrol = new AbortController()
      const oturum = { kontrol, zamanAsimi: false }
      aktif.current = oturum
      gonder({ tur: 'basla', istek, zaman: Date.now() })

      const zamanSiniri = setTimeout(() => {
        oturum.zamanAsimi = true
        kontrol.abort()
      }, ZAMAN_ASIMI_MS)

      let tampon = ''
      let yazici = null
      function tamponuYaz() {
        clearTimeout(yazici)
        yazici = null
        if (tampon) {
          gonder({ tur: 'parca', metin: tampon })
          tampon = ''
        }
      }

      let sonuc = null

      function olayiIsle(olay) {
        const zaman = Date.now()
        if (olay.type === 'progress') {
          tamponuYaz()
          gonder({ tur: 'ilerleme', adim: olay.adim, zaman })
        }
        if (olay.type === 'sources') {
          gonder({
            tur: 'kaynaklar',
            kavramlar: olay.cikarilan_kavramlar,
            referanslar: olay.bulunan_madde_numaralari,
          })
        }
        if (olay.type === 'token') {
          tampon += olay.content
          yazici ??= setTimeout(tamponuYaz, YAZMA_ARALIGI_MS)
        }
        if (olay.type === 'result') {
          sonuc = olay
          tampon = ''
          tamponuYaz()
          gonder({ tur: 'sonuc', sonuc: olay, zaman })
        }
        if (olay.type === 'error') {
          throw new Error(olay.message)
        }
      }

      try {
        await analizIstegiGonder(ANALIZ_ADRESI, istekGovdesi(istek), kontrol.signal, olayiIsle)
        if (!sonuc) {
          throw new Error('Bağlantı yanıt tamamlanmadan kesildi.')
        }
      } catch (hata) {
        tamponuYaz()
        if (!sonuc) {
          const durduruldu = kontrol.signal.aborted && !oturum.zamanAsimi
          let mesaj = hata.message
          if (oturum.zamanAsimi) {
            mesaj = 'Analiz 11 dakikalık süre sınırına ulaştı.'
          } else if (hata instanceof TypeError) {
            mesaj = 'Sunucuya ulaşılamadı. API’nin çalıştığını kontrol edip yeniden deneyin.'
          }
          gonder({ tur: 'hata', durduruldu, mesaj: durduruldu ? '' : mesaj, zaman: Date.now() })
        }
      } finally {
        clearTimeout(zamanSiniri)
        aktif.current = null
      }

      if (sonuc?.model && otomatikKayitAcikMi()) {
        await kaydet(
          kayitGovdesi({
            ...istek,
            durum: 'tamam',
            kavramlar: sonuc.cikarilan_kavramlar,
            referanslar: sonuc.bulunan_madde_numaralari,
            mutalaa: sonuc.mutalaa,
            kaynaksizAraliklar: sonuc.kaynaksiz_araliklar,
            model: sonuc.model,
          }),
        )
      }
    },
    [kaydet],
  )

  const durdur = useCallback(() => aktif.current?.kontrol.abort(), [])
  const goruldu = useCallback(() => gonder({ tur: 'goruldu' }), [])

  const calisiyor = analiz?.durum === 'calisiyor'
  useEffect(() => {
    if (!calisiyor) {
      return
    }
    const uyar = (olay) => olay.preventDefault()
    window.addEventListener('beforeunload', uyar)
    return () => window.removeEventListener('beforeunload', uyar)
  }, [calisiyor])

  const deger = useMemo(
    () => ({ analiz, calisiyor, baslat, durdur, goruldu, kaydet }),
    [analiz, calisiyor, baslat, durdur, goruldu, kaydet],
  )
  return <AnalizBaglami value={deger}>{children}</AnalizBaglami>
}
