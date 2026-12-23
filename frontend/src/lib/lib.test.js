// Calistirma: npm test (Node'un kendi test araci; ek paket gerekmez)
import assert from 'node:assert/strict'
import test from 'node:test'
import { atifAdresiniOku, atifAnahtari, metniBol, remarkAtif } from './atif.js'
import { mesajlariAnalizeCevir } from './eskiSohbet.js'
import { bentlereBol } from './kanunMetni.js'
import { olaylariOku } from './sse.js'
import { bugunMetni, gecenSure, kalanGun, kalanGunMetni } from './tarih.js'

const atiflar = (metin) => metniBol(metin).filter((parca) => parca.atif).map((parca) => atifAnahtari(parca.atif))

function akisYaniti(...paketler) {
  const kodlayici = new TextEncoder()
  return new Response(
    new ReadableStream({
      start(denetleyici) {
        paketler.forEach((paket) => denetleyici.enqueue(typeof paket === 'string' ? kodlayici.encode(paket) : paket))
        denetleyici.close()
      },
    }),
  )
}

test('atif bicimleri taninir', () => {
  assert.deepEqual(
    atiflar('TCK Madde 125/1, TCK m. 86, TCK’nın 129. maddesi ve CMK 231/5 uygulanır; TCK 1250 atıf değildir.'),
    ['TCK/125/1', 'TCK/86', 'TCK/129', 'CMK/231/5'],
  )
})

test('metin atiflara bolununce degismez', () => {
  const metin = 'Olayda TCK 86/2 ve CMK 253 birlikte değerlendirilir.'
  assert.equal(metniBol(metin).map((parca) => parca.metin).join(''), metin)
})

test('atif baglantisi koda ve mevcut baglantiya dokunmaz', () => {
  const agac = {
    type: 'root',
    children: [
      { type: 'text', value: 'TCK 86/2 uygulanır' },
      { type: 'inlineCode', value: 'TCK 86' },
      { type: 'link', url: 'x', children: [{ type: 'text', value: 'TCK 125' }] },
    ],
  }
  remarkAtif()(agac)
  assert.deepEqual(agac.children.map((dugum) => dugum.type), ['link', 'text', 'inlineCode', 'link'])
  assert.deepEqual(atifAdresiniOku(agac.children[0].url), { kaynak: 'TCK', no: 86, fikra: 2 })
  assert.equal(atifAdresiniOku('https://ornek.test'), null)
})

test('bentler ayri satira alinir, metin korunur', () => {
  const metin = 'Suçun; a) Silahla, b) Birden fazla kişiyle, işlenmesi hâlinde ceza artırılır.'
  const satirlar = bentlereBol(metin)
  assert.deepEqual(satirlar.map((satir) => satir.duzey), [0, 1, 1])
  assert.equal(satirlar.map((satir) => satir.metin).join(' '), metin)
})

test('kalan gun yerel takvime gore hesaplanir', () => {
  const geceYarisindanOnce = new Date(2026, 11, 23, 23, 59)
  assert.equal(bugunMetni(geceYarisindanOnce), '2026-12-23')
  assert.equal(kalanGun('2026-12-24', geceYarisindanOnce), 1)
  assert.equal(kalanGunMetni(1), 'Yarın son gün')
  assert.equal(kalanGunMetni(-3), '3 gün geçti')
  assert.equal(gecenSure(95), '1 dk 35 sn')
})

test('SSE olaylari paket sinirinda bolunse de okunur', async () => {
  const ham = new TextEncoder().encode('data: {"type":"token","text":"şikâyet"}\n\ndata: {"type":"result"}\n\n')
  const bolme = 35 // "ş" harfinin iki baytinin arasi
  const olaylar = []
  await olaylariOku(akisYaniti(ham.slice(0, bolme), ham.slice(bolme)), (olay) => olaylar.push(olay))
  assert.deepEqual(olaylar, [{ type: 'token', text: 'şikâyet' }, { type: 'result' }])
})

test('yarida kesilen SSE akisi hata verir', async () => {
  await assert.rejects(olaylariOku(akisYaniti('data: {"type":"tok'), () => {}), /bağlantı kesildi/)
})

test('eski sohbet analiz kaydina cevrilir', () => {
  const meta = { cikarilan_kavramlar: ['hakaret'], bulunan_madde_numaralari: ['TCK 125'] }
  const analizler = mesajlariAnalizeCevir([
    { role: 'user', content: 'Biri bana kötü davrandı' },
    { role: 'assistant', content: 'Ne yaptı?', clarification: { originalQuestion: 'Biri bana kötü davrandı', question: 'Ne yaptı?' } },
    { role: 'user', content: 'Küfretti' },
    { role: 'assistant', content: 'Mütalaa', status: 'complete', meta },
    { role: 'user', content: 'Yarım kalan' },
    { role: 'assistant', content: 'Yar', status: 'stopped', meta },
  ])
  assert.deepEqual(analizler, [
    {
      soru: 'Biri bana kötü davrandı',
      ek_soru: 'Ne yaptı?',
      ek_bilgi: 'Küfretti',
      mutalaa: 'Mütalaa',
      kavramlar: ['hakaret'],
      referanslar: ['TCK 125'],
    },
  ])
})
