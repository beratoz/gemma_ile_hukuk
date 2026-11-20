// Sunucudan gelen SSE akisini okur. Bir olay ag paketleri arasinda bolunebilir,
// bu yuzden metin "tampon"da biriktirilir ve bos satirla biten her blok bir olaydir.
export async function olaylariOku(yanit, olayGeldiginde) {
  const okuyucu = yanit.body.getReader()
  const cozucu = new TextDecoder()
  let tampon = ''

  function tamponuIsle(akisBitti = false) {
    tampon = tampon.replace(/\r\n/g, '\n')

    let blokSonu = tampon.indexOf('\n\n')
    while (blokSonu !== -1) {
      const blok = tampon.slice(0, blokSonu)
      tampon = tampon.slice(blokSonu + 2)

      const veriSatirlari = blok
        .split('\n')
        .filter((satir) => satir.startsWith('data:'))
        .map((satir) => satir.slice(5).trimStart())
      const veri = veriSatirlari.join('\n')
      if (veri) {
        olayGeldiginde(JSON.parse(veri))
      }

      blokSonu = tampon.indexOf('\n\n')
    }

    const kalan = tampon.trim()
    if (akisBitti && kalan && !kalan.startsWith(':')) {
      throw new Error('Yanıt akışı tamamlanmadan bağlantı kesildi.')
    }
  }

  try {
    while (true) {
      const { value, done } = await okuyucu.read()
      if (done) {
        tampon += cozucu.decode()
        tamponuIsle(true)
        break
      }
      tampon += cozucu.decode(value, { stream: true })
      tamponuIsle()
    }
  } finally {
    try {
      await okuyucu.cancel()
    } catch {
      // Baglanti zaten kapanmis olabilir.
    }
    okuyucu.releaseLock()
  }
}

// Analiz istegini gonderir ve gelen her olayi olayGeldiginde fonksiyonuna iletir.
export async function analizIstegiGonder(adres, istek, sinyal, olayGeldiginde) {
  const yanit = await fetch(adres + '/stream', {
    method: 'POST',
    signal: sinyal,
    headers: { 'Content-Type': 'application/json', Accept: 'text/event-stream' },
    body: JSON.stringify(istek),
  })

  if (!yanit.ok) {
    const hata = await yanit.json().catch(() => ({}))
    const detay = typeof hata.detail === 'string' ? hata.detail : ''
    throw new Error(hata.message || detay || `Sunucu hatası: HTTP ${yanit.status}`)
  }

  const akisMi = yanit.headers.get('content-type')?.includes('text/event-stream')
  if (!akisMi || !yanit.body) {
    throw new Error('Sunucudan beklenen yanıt akışı alınamadı.')
  }

  await olaylariOku(yanit, olayGeldiginde)
}
