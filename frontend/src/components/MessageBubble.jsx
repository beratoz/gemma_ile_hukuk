import MessageContent from './MessageContent'
import { kullanilanMaddeleriBul } from '../lib/legalRefs'

function KaynakListesi({ mutalaa, bulunanMaddeler }) {
  const kullanilanlar = kullanilanMaddeleriBul(mutalaa)
  const kullanilanKumesi = new Set(kullanilanlar.map((madde) => madde.toUpperCase()))
  const digerAdaylar = bulunanMaddeler.filter((madde) => !kullanilanKumesi.has(madde.toUpperCase()))

  return (
    <>
      {kullanilanlar.length > 0 && (
        <div className="mt-3 pt-3 border-t border-gray-200 flex flex-wrap items-center gap-1.5">
          <span className="text-xs text-gray-500 mr-1">Kullanılan kaynaklar:</span>
          {kullanilanlar.map((madde) => (
            <span key={madde} className="text-xs bg-blue-50 text-blue-700 px-2 py-0.5 rounded font-medium">
              {madde}
            </span>
          ))}
        </div>
      )}
      {digerAdaylar.length > 0 && (
        <details className="mt-2 text-xs text-gray-400">
          <summary className="cursor-pointer hover:text-gray-600 select-none">
            Diğer aday kaynaklar ({digerAdaylar.length})
          </summary>
          <div className="mt-1.5 flex flex-wrap gap-1">
            {digerAdaylar.map((madde) => (
              <span key={madde} className="bg-gray-50 text-gray-500 px-1.5 py-0.5 rounded">
                {madde}
              </span>
            ))}
          </div>
        </details>
      )}
    </>
  )
}

export default function MessageBubble({ mesaj }) {
  const kullaniciMi = mesaj.role === 'user'

  if (mesaj.role === 'error') {
    return (
      <div className="flex justify-center">
        <div className="bg-red-50 border border-red-200 text-red-700 px-4 py-2 rounded-lg text-sm max-w-xl text-center">
          ⚠️ {mesaj.content}
        </div>
      </div>
    )
  }

  const hizalama = kullaniciMi ? 'justify-end' : 'justify-start'
  const renk = kullaniciMi ? 'bg-blue-600 text-white' : 'bg-white border border-gray-200 text-gray-800 shadow-sm'
  const bulunanMaddeler = (mesaj.meta?.bulunan_madde_numaralari || []).map(String)

  return (
    <div className={`flex ${hizalama}`}>
      <div className={`max-w-2xl rounded-2xl px-4 py-3 text-sm ${renk}`}>
        {mesaj.status === 'incomplete' && (
          <p className="mb-2 text-xs text-amber-700">Kısmi yanıt — analiz tamamlanmadı.</p>
        )}
        {mesaj.clarification && <p className="mb-2 text-xs font-medium text-blue-700">Kısa bir netleştirme</p>}
        <MessageContent metin={mesaj.content} kullaniciMi={kullaniciMi} />
        {!kullaniciMi && <KaynakListesi mutalaa={mesaj.content} bulunanMaddeler={bulunanMaddeler} />}
      </div>
    </div>
  )
}
