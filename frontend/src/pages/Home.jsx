import { Link } from 'react-router-dom'
import { Camera, MapPin, CloudSun, TrendingUp, MessageSquare, History } from 'lucide-react'
import { useLanguage } from '../components/LanguageContext'

const features = [
  { icon: Camera,       titleKey: 'feat1Title', descKey: 'feat1Desc', color: 'bg-red-50 text-red-600' },
  { icon: MapPin,       titleKey: 'feat2Title', descKey: 'feat2Desc', color: 'bg-blue-50 text-blue-600' },
  { icon: CloudSun,     titleKey: 'feat3Title', descKey: 'feat3Desc', color: 'bg-cyan-50 text-cyan-600' },
  { icon: TrendingUp,   titleKey: 'feat4Title', descKey: 'feat4Desc', color: 'bg-yellow-50 text-yellow-600' },
  { icon: MessageSquare,titleKey: 'feat5Title', descKey: 'feat5Desc', color: 'bg-primary-50 text-primary-600' },
  { icon: History,      titleKey: 'feat6Title', descKey: 'feat6Desc', color: 'bg-purple-50 text-purple-600' },
]

export default function Home() {
  const { t } = useLanguage()

  return (
    <div className="space-y-10">
      
      <div className="text-center py-12 bg-gradient-to-br from-primary-600 to-primary-800 rounded-3xl text-white px-6">
        <div className="text-6xl mb-4">🌾</div>
        <h1 className="text-3xl sm:text-4xl font-bold mb-3">{t('heroTitle')}</h1>
        <p className="text-primary-100 text-lg mb-2">{t('heroSubtitle')}</p>
        <p className="text-primary-200 text-sm max-w-md mx-auto mb-8">
          {t('heroDesc')}
        </p>
        <Link to="/analyze" className="inline-flex items-center gap-2 bg-white text-primary-700
          font-bold px-8 py-3 rounded-xl shadow-lg hover:shadow-xl transition-all hover:scale-105">
          <Camera className="w-5 h-5" />
          {t('heroBtn')}
        </Link>
      </div>

      
      <div>
        <h2 className="text-xl font-bold text-gray-800 mb-5 text-center">{t('whatYouGet')}</h2>
        <div className="grid grid-cols-2 sm:grid-cols-3 gap-4">
          {features.map(({ icon: Icon, titleKey, descKey, color }) => (
            <div key={titleKey} className="card hover:shadow-md transition-all group cursor-default">
              <div className={`w-10 h-10 rounded-xl flex items-center justify-center mb-3 ${color}`}>
                <Icon className="w-5 h-5" />
              </div>
              <h3 className="font-semibold text-gray-800 text-sm">{t(titleKey)}</h3>
              <p className="text-xs text-gray-500 mt-1">{t(descKey)}</p>
            </div>
          ))}
        </div>
      </div>

      
      <div className="card">
        <h2 className="text-xl font-bold text-gray-800 mb-6 text-center">{t('howItWorks')}</h2>
        <div className="flex flex-col sm:flex-row items-center justify-center gap-2">
          {[
            ['📸', t('uploadPhoto')],
            ['🗺️', t('provideVillage')],
            ['🤖', t('aiAnalysis')],
            ['📋', t('hindiAdvice')],
          ].map(([emoji, label], i) => (
            <div key={i} className="flex items-center gap-2">
              <div className="flex flex-col items-center gap-1">
                <div className="w-12 h-12 bg-primary-100 rounded-full flex items-center justify-center text-xl">
                  {emoji}
                </div>
                <p className="text-xs text-gray-600 text-center">{label}</p>
              </div>
              {i < 3 && <span className="text-gray-300 text-2xl hidden sm:block">→</span>}
            </div>
          ))}
        </div>
      </div>
    </div>
  )
}
