const MADDE_REFERANSI = /(?:TCK|CMK|CGTIK|TCK_GEREKCE|TCK_DOKTRIN)\s+Madde\s+\d+(?:\/\d+)?/
const MADDE_REFERANSINDAN_BOL = /((?:TCK|CMK|CGTIK|TCK_GEREKCE|TCK_DOKTRIN)\s+Madde\s+\d+(?:\/\d+)?)/g

// Metindeki "TCK Madde 141" gibi referanslari kalin ve renkli gosterir.
export default function MessageContent({ metin, kullaniciMi }) {
  if (!metin) {
    return null
  }

  const parcalar = metin.split(MADDE_REFERANSINDAN_BOL)
  const vurguStili = kullaniciMi ? 'font-bold underline decoration-2 underline-offset-2' : 'font-bold text-blue-600'

  return (
    <div className="whitespace-pre-wrap leading-relaxed">
      {parcalar.map((parca, sira) =>
        MADDE_REFERANSI.test(parca) ? (
          <strong key={sira} className={vurguStili}>
            {parca}
          </strong>
        ) : (
          <span key={sira}>{parca}</span>
        ),
      )}
    </div>
  )
}
