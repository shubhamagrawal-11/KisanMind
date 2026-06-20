import { useLanguage } from './LanguageContext'

export default function LoadingSpinner({ steps }) {
  const { language } = useLanguage()

  const defaultSteps = language === 'hi' ? [
    '🔬 रोग की पहचान हो रही है...',
    '📍 आपका स्थान ढूंढा जा रहा है...',
    '🌤️ मौसम की जानकारी ली जा रही है...',
    '📊 मंडी भाव देखे जा रहे हैं...',
    '🤖 AI सलाह तैयार की जा रही है...',
  ] : [
    '🔬 Detecting crop disease...',
    '📍 Fetching your location...',
    '🌤️ Getting weather forecast...',
    '📊 Fetching market rates...',
    '🤖 Generating AI advice...',
  ]

  const title = language === 'hi' ? 'विश्लेषण हो रहा है' : 'Analyzing Crop Health'
  const subtitle = language === 'hi' ? 'कृपया प्रतीक्षा करें...' : 'Please wait...'

  const list = steps || defaultSteps

  return (
    <div className="flex flex-col items-center justify-center py-16 gap-8">
      
      <div className="relative w-20 h-20">
        <div className="absolute inset-0 border-4 border-primary-200 rounded-full" />
        <div className="absolute inset-0 border-4 border-primary-600 border-t-transparent rounded-full animate-spin" />
        <div className="absolute inset-0 flex items-center justify-center text-2xl">🌾</div>
      </div>

      <div className="text-center">
        <p className="text-lg font-semibold text-gray-700 mb-1">{title}</p>
        <p className="text-sm text-gray-500">{subtitle}</p>
      </div>

      
      <div className="space-y-2 w-full max-w-xs">
        {list.map((step, i) => (
          <div key={i} className="flex items-center gap-3 text-sm text-gray-600 bg-white rounded-lg px-4 py-2 shadow-sm">
            <div className="w-1.5 h-1.5 bg-primary-400 rounded-full animate-pulse" style={{ animationDelay: `${i * 0.3}s` }} />
            {step}
          </div>
        ))}
      </div>
    </div>
  )
}
