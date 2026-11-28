const NOKTA_GECIKMELERI = ['0ms', '150ms', '300ms']

export default function TypingIndicator({ asama, gecenSure }) {
  const dakika = Math.floor(gecenSure / 60)
  const saniye = gecenSure % 60

  return (
    <div className="flex justify-start">
      <div className="bg-white border border-gray-200 rounded-2xl px-4 py-3 shadow-sm flex items-center gap-3">
        <div role="status" aria-live="polite">
          <span className="text-sm text-gray-600">{asama || 'Analiz sürüyor…'}</span>
          <span aria-hidden="true" className="block text-xs text-gray-400 mt-1">
            Geçen süre: {dakika} dk {saniye} sn
          </span>
        </div>
        <div className="flex gap-1">
          {NOKTA_GECIKMELERI.map((gecikme) => (
            <span
              key={gecikme}
              className="w-2 h-2 bg-gray-400 rounded-full animate-bounce"
              style={{ animationDelay: gecikme }}
            />
          ))}
        </div>
      </div>
    </div>
  )
}
