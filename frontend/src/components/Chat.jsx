import { useState, useRef, useEffect } from 'react'
import EmptyState from './EmptyState'
import MessageBubble from './MessageBubble'
import TypingIndicator from './TypingIndicator'
import { GECMIS_ANAHTARI, KAYIT_ANAHTARI, MAKS_MESAJ, mesajlariYukle, kayitTercihiniYukle } from '../lib/history'
import { analizIstegiGonder } from '../lib/sse'

const API_ADRESI = import.meta.env.VITE_API_URL || 'http://localhost:8000/api/v1/analyze'
const ZAMAN_ASIMI_MS = 660_000
const KAYDETME_GECIKMESI_MS = 400

export default function Chat() {
  const [mesajlar, setMesajlar] = useState(mesajlariYukle)
  const [kayitAcik, setKayitAcik] = useState(kayitTercihiniYukle)
  const [depolamaUyarisi, setDepolamaUyarisi] = useState('')
  const [girdi, setGirdi] = useState('')
  const [yukleniyor, setYukleniyor] = useState(false)
  const [asama, setAsama] = useState('')
  const [gecenSure, setGecenSure] = useState(0)

  const kaydirmaNoktasi = useRef(null)
  const girdiAlani = useRef(null)
  const aktifIstek = useRef(null)

  const sonMesaj = mesajlar.at(-1)
  const bekleyenEkSoru = sonMesaj?.clarification || null
  const enAzKarakter = bekleyenEkSoru ? 1 : 3

  useEffect(() => {
    const zamanlayici = setTimeout(() => {
      try {
        if (kayitAcik && mesajlar.length) {
          localStorage.setItem(GECMIS_ANAHTARI, JSON.stringify(mesajlar.slice(-MAKS_MESAJ)))
        } else {
          localStorage.removeItem(GECMIS_ANAHTARI)
        }
      } catch {
        setDepolamaUyarisi('Sohbet kaydedilemedi. Tarayıcı depolama iznini veya boş alanını kontrol edin.')
      }
    }, KAYDETME_GECIKMESI_MS)
    return () => clearTimeout(zamanlayici)
  }, [mesajlar, kayitAcik])

  useEffect(() => {
    function baskaSekmedeDegisti(olay) {
      const sohbetSilindi = (olay.key === GECMIS_ANAHTARI || olay.key === null) && olay.newValue === null
      if (sohbetSilindi) {
        aktifIstek.current?.controller.abort()
        aktifIstek.current = null
        setMesajlar([])
        setYukleniyor(false)
        setGirdi('')
      }
      if (olay.key === KAYIT_ANAHTARI) {
        setKayitAcik(olay.newValue !== 'off')
      }
    }

    window.addEventListener('storage', baskaSekmedeDegisti)
    return () => {
      window.removeEventListener('storage', baskaSekmedeDegisti)
      aktifIstek.current?.controller.abort()
    }
  }, [])

  useEffect(() => {
    kaydirmaNoktasi.current?.scrollIntoView({ behavior: yukleniyor ? 'instant' : 'smooth', block: 'end' })
  }, [mesajlar, yukleniyor])

  useEffect(() => {
    if (!yukleniyor) {
      girdiAlani.current?.focus()
    }
  }, [yukleniyor])

  useEffect(() => {
    if (!yukleniyor) {
      return
    }
    const sayac = setInterval(() => setGecenSure((saniye) => saniye + 1), 1000)
    return () => clearInterval(sayac)
  }, [yukleniyor])

  function kaydetmeyiDegistir() {
    const yeniDurum = !kayitAcik
    try {
      localStorage.setItem(KAYIT_ANAHTARI, yeniDurum ? 'on' : 'off')
      if (!yeniDurum) {
        localStorage.removeItem(GECMIS_ANAHTARI)
      }
      setKayitAcik(yeniDurum)
      setDepolamaUyarisi('')
    } catch {
      setDepolamaUyarisi('Tarayıcı depolamasına erişilemiyor.')
    }
  }

  function sohbetiSil() {
    aktifIstek.current?.controller.abort()
    aktifIstek.current = null
    setMesajlar([])
    setGirdi('')
    setYukleniyor(false)
    setAsama('')
    try {
      localStorage.removeItem(GECMIS_ANAHTARI)
      setDepolamaUyarisi('')
    } catch {
      setDepolamaUyarisi('Kayıt silinemedi. Tarayıcının site verilerini temizleyin.')
    }
  }

  function mesajEkle(...yeniMesajlar) {
    setMesajlar((onceki) => [...onceki, ...yeniMesajlar].slice(-MAKS_MESAJ))
  }

  function istekOlustur(metin, ekSoruyuAtla) {
    if (!bekleyenEkSoru) {
      return { soru: metin }
    }
    return {
      soru: bekleyenEkSoru.originalQuestion,
      ek_soru: bekleyenEkSoru.question,
      ek_bilgi: ekSoruyuAtla ? '' : metin,
      ek_soru_yanitlandi: true,
    }
  }

  async function soruGonder(metin, ekSoruyuAtla = false) {
    if (aktifIstek.current) {
      return
    }
    if (!metin && !ekSoruyuAtla) {
      return
    }

    const istek = istekOlustur(metin, ekSoruyuAtla)
    const yanitId = crypto.randomUUID()
    const iptalKontrolu = new AbortController()
    const buIstek = { controller: iptalKontrolu, zamanAsimi: false }
    aktifIstek.current = buIstek

    mesajEkle({
      id: crypto.randomUUID(),
      role: 'user',
      content: ekSoruyuAtla ? 'Mevcut bilgilerle yanıtla.' : metin,
    })
    setGirdi('')
    setYukleniyor(true)
    setAsama('Bağlantı kuruluyor…')
    setGecenSure(0)

    const zamanlayici = setTimeout(() => {
      buIstek.zamanAsimi = true
      iptalKontrolu.abort()
    }, ZAMAN_ASIMI_MS)

    const halaAktif = () => aktifIstek.current === buIstek

    function yanitiGuncelle(degistir) {
      if (!halaAktif()) {
        return
      }
      setMesajlar((onceki) => {
        const mevcutYanit = onceki.find((mesaj) => mesaj.id === yanitId)
        const yanit = mevcutYanit || { id: yanitId, role: 'assistant', content: '', status: 'streaming' }
        const yeniYanit = degistir(yanit)

        const yeniListe = mevcutYanit
          ? onceki.map((mesaj) => (mesaj.id === yanitId ? yeniYanit : mesaj))
          : [...onceki, yeniYanit]
        return yeniListe.slice(-MAKS_MESAJ)
      })
    }

    let tamamlandi = false
    let kaynaklar = {}

    function olayiIsle(olay) {
      if (!halaAktif()) {
        return
      }

      if (olay.type === 'progress') {
        setAsama(olay.message)
      }

      if (olay.type === 'sources') {
        kaynaklar = olay
      }

      if (olay.type === 'token') {
        yanitiGuncelle((yanit) => ({ ...yanit, content: yanit.content + olay.content, meta: kaynaklar }))
      }

      if (olay.type === 'result') {
        tamamlandi = true
        const ekSoru = olay.ek_soru ? { originalQuestion: istek.soru, question: olay.ek_soru } : null
        yanitiGuncelle((yanit) => ({
          ...yanit,
          content: olay.mutalaa,
          meta: olay,
          status: 'complete',
          clarification: ekSoru,
        }))
      }

      if (olay.type === 'error') {
        throw new Error(olay.message)
      }
    }

    try {
      await analizIstegiGonder(API_ADRESI, istek, iptalKontrolu.signal, olayiIsle)
      if (!tamamlandi) {
        throw new Error('Bağlantı yanıt tamamlanmadan kesildi.')
      }
    } catch (hata) {
      if (!halaAktif()) {
        return
      }

      let hataMesaji = hata.message
      if (iptalKontrolu.signal.aborted) {
        hataMesaji = buIstek.zamanAsimi ? 'Analiz zaman sınırına ulaştı.' : 'Analiz durduruldu.'
      }

      setMesajlar((onceki) => {
        const isaretli = onceki.map((mesaj) =>
          mesaj.id === yanitId ? { ...mesaj, status: 'incomplete' } : mesaj,
        )
        const hataMesajiOgesi = { id: crypto.randomUUID(), role: 'error', content: hataMesaji }
        return [...isaretli, hataMesajiOgesi].slice(-MAKS_MESAJ)
      })
    } finally {
      clearTimeout(zamanlayici)
      if (halaAktif()) {
        aktifIstek.current = null
        setYukleniyor(false)
        setAsama('')
      }
    }
  }

  function formuGonder(olay) {
    olay.preventDefault()
    const metin = girdi.trim()
    if (metin.length >= enAzKarakter) {
      soruGonder(metin)
    }
  }

  function tusaBasildi(olay) {
    const enterIleGonder = olay.key === 'Enter' && !olay.shiftKey && !olay.nativeEvent.isComposing
    if (enterIleGonder) {
      olay.preventDefault()
      formuGonder(olay)
    }
  }

  return (
    <div className="flex flex-col h-screen bg-gray-50">
      <header className="border-b border-gray-200 bg-white shadow-sm shrink-0">
        <div className="max-w-3xl mx-auto px-4 py-3 flex flex-wrap items-center justify-between gap-3">
          <div>
            <h1 className="text-base font-semibold text-gray-900">TCK Hukuk Asistanı</h1>
            <p className="text-xs text-gray-500">Yerel kaynaklarla ceza hukuku analizi</p>
          </div>
          <button
            type="button"
            onClick={sohbetiSil}
            disabled={!mesajlar.length && !yukleniyor}
            className="text-sm text-red-700 border border-red-200 rounded-lg px-3 py-2 hover:bg-red-50 disabled:opacity-40"
          >
            Sohbeti sil
          </button>
          <div className="w-full text-xs text-gray-500 flex flex-wrap items-center gap-x-4 gap-y-1">
            <label className="flex items-center gap-2 cursor-pointer">
              <input type="checkbox" checked={kayitAcik} onChange={kaydetmeyiDegistir} />
              Sohbeti bu tarayıcıda kaydet
            </label>
            <span>{kayitAcik ? 'Son 100 mesaj bu cihazda saklanır.' : 'Kalıcı sohbet kaydı kapalı.'}</span>
          </div>
          {depolamaUyarisi && (
            <p role="alert" className="text-xs text-red-700">
              {depolamaUyarisi}
            </p>
          )}
        </div>
      </header>

      <main className="flex-1 overflow-y-auto">
        <div className="max-w-3xl mx-auto px-4 py-6 space-y-4">
          {mesajlar.length === 0 && !yukleniyor && <EmptyState />}
          {mesajlar.map((mesaj) => (
            <MessageBubble key={mesaj.id} mesaj={mesaj} />
          ))}
          {yukleniyor && <TypingIndicator asama={asama} gecenSure={gecenSure} />}
          <div ref={kaydirmaNoktasi} />
        </div>
      </main>

      <footer className="border-t border-gray-200 bg-white shrink-0">
        {bekleyenEkSoru && !yukleniyor && (
          <div className="max-w-3xl mx-auto px-4 pt-3 flex flex-wrap gap-2 items-center text-xs text-gray-600">
            <span>Bir kısa ek bilgi yeterli. İsterseniz bu soruyu atlayabilirsiniz.</span>
            <button
              type="button"
              onClick={() => soruGonder('', true)}
              className="text-blue-700 underline underline-offset-2"
            >
              Mevcut bilgilerle yanıtla
            </button>
          </div>
        )}
        <form onSubmit={formuGonder} className="max-w-3xl mx-auto px-4 py-4 flex gap-2 items-end">
          <textarea
            ref={girdiAlani}
            value={girdi}
            onChange={(olay) => setGirdi(olay.target.value)}
            onKeyDown={tusaBasildi}
            aria-label={bekleyenEkSoru ? 'Ek bilgi' : 'Hukuki soru'}
            placeholder={
              bekleyenEkSoru
                ? 'Kısa ek bilgiyi yazın…'
                : 'Hukuki sorunu yazın… (Enter: gönder, Shift+Enter: yeni satır)'
            }
            maxLength={bekleyenEkSoru ? 1200 : 2000}
            rows={2}
            disabled={yukleniyor}
            className="flex-1 resize-none px-4 py-3 border border-gray-300 rounded-2xl focus:outline-none focus:ring-2 focus:ring-blue-500 disabled:bg-gray-100 text-sm"
          />
          {yukleniyor ? (
            <button
              type="button"
              onClick={() => aktifIstek.current?.controller.abort()}
              className="px-4 py-3 border border-red-200 text-red-700 rounded-2xl hover:bg-red-50 text-sm"
            >
              Durdur
            </button>
          ) : (
            <button
              type="submit"
              disabled={girdi.trim().length < enAzKarakter}
              className="px-5 py-3 bg-blue-600 text-white rounded-2xl hover:bg-blue-700 disabled:bg-gray-300 text-sm"
            >
              Gönder
            </button>
          )}
        </form>
        <p className="text-center text-xs text-gray-400 pb-2 px-4">
          Eğitim amaçlıdır. Hukuki danışmanlık yerine geçmez. Sohbet kaydı modele geçmiş konuşmaları hatırlatmaz.
        </p>
      </footer>
    </div>
  )
}
