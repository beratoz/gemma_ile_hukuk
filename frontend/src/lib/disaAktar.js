// Analizi Word belgesine cevirir. docx kutuphanesi yalnizca indirme aninda yuklenir.
import { atifYazisi } from './atif'
import { uzunTarih } from './tarih'

const YAZI_TIPI = 'Times New Roman'
const PUNTO = 24 // yarim punto: 12 pt
const UYARI =
  'Bu metin yerel bir dil modeliyle hazırlanmış taslaktır. Kullanmadan önce her atfı ve ceza aralığını resmî kaynaktan doğrulayın.'

function parcalariTopla(docx, dugum, bicim = {}) {
  const parcalar = []
  for (const cocuk of dugum.childNodes) {
    if (cocuk.nodeType === Node.TEXT_NODE) {
      const metin = cocuk.textContent.replace(/\s+/g, ' ')
      if (metin) {
        parcalar.push(new docx.TextRun({ text: metin, ...bicim }))
      }
      continue
    }
    if (['UL', 'OL', 'TABLE'].includes(cocuk.nodeName)) {
      continue
    }
    if (cocuk.nodeName === 'BR') {
      parcalar.push(new docx.TextRun({ text: '', break: 1 }))
      continue
    }
    const yeniBicim = { ...bicim }
    if (['STRONG', 'B', 'TH'].includes(cocuk.nodeName)) {
      yeniBicim.bold = true
    }
    if (['EM', 'I'].includes(cocuk.nodeName)) {
      yeniBicim.italics = true
    }
    parcalar.push(...parcalariTopla(docx, cocuk, yeniBicim))
  }
  return parcalar
}

function listeyiCevir(docx, liste, duzey) {
  const sirali = liste.nodeName === 'OL'
  return [...liste.children].flatMap((oge, sira) => {
    const imler = sirali ? [new docx.TextRun(`${(liste.start || 1) + sira}. `)] : []
    const paragraf = new docx.Paragraph({
      children: [...imler, ...parcalariTopla(docx, oge)],
      bullet: sirali ? undefined : { level: duzey },
      indent: sirali ? { left: 360 * (duzey + 1) } : undefined,
      spacing: { after: 80 },
    })
    const altListeler = [...oge.children]
      .filter((cocuk) => ['UL', 'OL'].includes(cocuk.nodeName))
      .flatMap((cocuk) => listeyiCevir(docx, cocuk, duzey + 1))
    return [paragraf, ...altListeler]
  })
}

function tabloyuCevir(docx, tablo) {
  const satirlar = [...tablo.rows].map(
    (satir) =>
      new docx.TableRow({
        children: [...satir.cells].map(
          (hucre) =>
            new docx.TableCell({
              children: [new docx.Paragraph({ children: parcalariTopla(docx, hucre, { bold: hucre.nodeName === 'TH' }) })],
            }),
        ),
      }),
  )
  return new docx.Table({ rows: satirlar, width: { size: 100, type: docx.WidthType.PERCENTAGE } })
}

function ogeleriCevir(docx, kok) {
  return [...kok.children].flatMap((oge) => {
    if (/^H[1-6]$/.test(oge.nodeName)) {
      return [new docx.Paragraph({ text: oge.textContent, heading: docx.HeadingLevel.HEADING_2 })]
    }
    if (['UL', 'OL'].includes(oge.nodeName)) {
      return listeyiCevir(docx, oge, 0)
    }
    if (oge.nodeName === 'TABLE') {
      return [tabloyuCevir(docx, oge)]
    }
    if (['DIV', 'BLOCKQUOTE'].includes(oge.nodeName)) {
      return ogeleriCevir(docx, oge)
    }
    const parcalar = parcalariTopla(docx, oge)
    return parcalar.length ? [new docx.Paragraph({ children: parcalar, spacing: { after: 160 } })] : []
  })
}

const ATIF_DURUM_METINLERI = {
  kaynakli: 'kaynaklarda bulundu',
  kaynak_disi: 'gerçek madde, ancak model metnini görmeden yazdı',
  veride_yok: 'metni veri setinde yok',
  gecersiz: 'KANUNDA BÖYLE BİR MADDE VEYA FIKRA YOK',
}

function atifSatiri(atif) {
  const ekler = [ATIF_DURUM_METINLERI[atif.durum]]
  if (atif.ad_uyusmazligi) {
    ekler.push(`mütalaadaki ad uyuşmuyor: “${atif.ad_uyusmazligi}”`)
  }
  if (atif.degisti) {
    ekler.push('veri setinden sonra değişti')
  }
  return `${atifYazisi(atif)}${atif.baslik ? ` (${atif.baslik})` : ''}: ${ekler.join('; ')}`
}

export async function wordBelgesiOlustur({ baslik, dosyaAdi, tarih, soru, ekSoru, ekBilgi, mutalaaOgesi, atiflar }) {
  const docx = await import('docx')
  const bolumBasligi = (metin) => new docx.Paragraph({ text: metin, heading: docx.HeadingLevel.HEADING_1 })
  const paragraf = (metin) => new docx.Paragraph({ text: metin, spacing: { after: 160 } })

  const olay = soru.split('\n').map(paragraf)
  if (ekSoru) {
    olay.push(paragraf(`Ek soru: ${ekSoru}`), paragraf(`Yanıt: ${ekBilgi || 'Ek bilgi verilmedi.'}`))
  }

  const belge = new docx.Document({
    title: baslik,
    styles: {
      default: {
        document: { run: { font: YAZI_TIPI, size: PUNTO } },
        title: { run: { font: YAZI_TIPI, size: 32, bold: true } },
        heading1: { run: { font: YAZI_TIPI, size: 28, bold: true }, paragraph: { spacing: { before: 320, after: 120 } } },
        heading2: { run: { font: YAZI_TIPI, size: 24, bold: true }, paragraph: { spacing: { before: 240, after: 80 } } },
      },
    },
    sections: [
      {
        children: [
          new docx.Paragraph({ text: baslik, heading: docx.HeadingLevel.TITLE, spacing: { after: 80 } }),
          paragraf([dosyaAdi, uzunTarih(tarih)].filter(Boolean).join(' · ')),
          paragraf(UYARI),
          bolumBasligi('Olay'),
          ...olay,
          bolumBasligi('Mütalaa'),
          ...ogeleriCevir(docx, mutalaaOgesi),
          bolumBasligi('Atıf denetimi'),
          ...(atiflar.length
            ? atiflar.map((atif) => new docx.Paragraph({ text: atifSatiri(atif), bullet: { level: 0 } }))
            : [paragraf('Mütalaada madde atfı yok.')]),
        ],
      },
    ],
  })
  return docx.Packer.toBlob(belge)
}

export function dosyaAdiUret(baslik, tarih) {
  const sade = baslik
    .replace(/[^\p{L}\p{N}\s-]/gu, '')
    .trim()
    .split(/\s+/)
    .slice(0, 6)
    .join(' ')
  return `${tarih.slice(0, 10)} ${sade || 'Analiz'}.docx`
}

export async function wordIndir(bilgiler) {
  const adres = URL.createObjectURL(await wordBelgesiOlustur(bilgiler))
  const baglanti = document.createElement('a')
  baglanti.href = adres
  baglanti.download = dosyaAdiUret(bilgiler.baslik, bilgiler.tarih)
  baglanti.click()
  setTimeout(() => URL.revokeObjectURL(adres), 1000)
}
