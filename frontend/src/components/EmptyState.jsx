const ORNEK_SORULAR = [
  'Hırsızlık yapan birinin cezası nedir?',
  'Kasten yaralama suçları nelerdir?',
  'Meşru savunma sınırları nelerdir?',
]

export default function EmptyState() {
  return (
    <div className="text-center mt-12 px-4">
      <div className="w-16 h-16 mx-auto mb-4 rounded-full bg-blue-100 flex items-center justify-center text-3xl">
        ⚖️
      </div>
      <h2 className="text-xl font-semibold text-gray-800 mb-2">Merhaba!</h2>
      <p className="text-sm text-gray-600 mb-6">
        Hukuki bir soru sor — ilgili TCK maddelerine dayanarak mütalaa hazırlayayım.
      </p>
      <div className="space-y-2 max-w-md mx-auto">
        <p className="text-xs text-gray-400 mb-2">Örnek sorular:</p>
        {ORNEK_SORULAR.map((soru) => (
          <div key={soru} className="text-sm text-gray-600 bg-white border border-gray-200 rounded-lg px-3 py-2">
            {soru}
          </div>
        ))}
      </div>
    </div>
  )
}
