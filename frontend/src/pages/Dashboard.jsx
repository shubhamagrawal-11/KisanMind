import { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import { AlertTriangle, CheckCircle, MapPin, Calendar } from 'lucide-react'
import { getAllAnalyses } from '../services/api'
import { useLanguage } from '../components/LanguageContext'

export default function Dashboard() {
  const [analyses, setAnalyses] = useState([])
  const [loading, setLoading] = useState(true)
  const { language, t } = useLanguage()

  useEffect(() => {
    getAllAnalyses().then(data => {
      setAnalyses(data)
      setLoading(false)
    })
  }, [])

  if (loading) return (
    <div className="flex justify-center py-20">
      <div className="animate-spin w-10 h-10 border-4 border-primary-500 border-t-transparent rounded-full" />
    </div>
  )

  const stats = [
    { label: t('statTotal'), value: analyses.length, emoji: '🔬' },
    { label: t('statDiseases'), value: analyses.filter(a => a.disease_name && !a.disease_name.toLowerCase().includes('healthy')).length, emoji: '⚕️' },
    { label: t('statHealthy'), value: analyses.filter(a => a.disease_name?.toLowerCase().includes('healthy')).length, emoji: '✅' },
  ]

  return (
    <div className="space-y-5">
      <div className="flex items-center justify-between">
        <h1 className="text-2xl font-bold text-gray-800">{t('dashboardTitle')}</h1>
        <Link to="/analyze" className="btn-primary py-2 px-4 text-sm">
          {t('newAnalysisDashboard')}
        </Link>
      </div>

      
      <div className="grid grid-cols-3 gap-3">
        {stats.map(({ label, value, emoji }) => (
          <div key={label} className="card text-center">
            <div className="text-2xl mb-1">{emoji}</div>
            <div className="text-2xl font-bold text-gray-800">{value}</div>
            <div className="text-xs text-gray-500">{label}</div>
          </div>
        ))}
      </div>

      
      {analyses.length === 0 ? (
        <div className="card text-center py-12">
          <div className="text-5xl mb-4">🌱</div>
          <p className="text-gray-500">{t('noAnalysis')}</p>
          <Link to="/analyze" className="btn-primary mt-4 inline-flex w-auto">
            {t('firstAnalysisBtn')}
          </Link>
        </div>
      ) : (
        <div className="space-y-3">
          {analyses.map((a) => {
            const isHealthy = a.disease_name?.toLowerCase().includes('healthy')
            

            const cropName = language === 'hi'
              ? (a.crop_name_hi || a.crop_name || t('unknownCrop'))
              : (a.crop_name_en || a.crop_name || t('unknownCrop'))
              
            const diseaseName = language === 'hi'
              ? (a.disease_name_hi || a.disease_name || 'N/A')
              : (a.disease_name_en || a.disease_name || 'N/A')

            const dateLocale = language === 'hi' ? 'hi-IN' : 'en-IN'

            return (
              <Link key={a.id} to={`/result/${a.id}`} className="card hover:shadow-md transition-all block">
                <div className="flex items-start gap-3">
                  {isHealthy
                    ? <CheckCircle className="w-5 h-5 text-primary-500 mt-0.5 shrink-0" />
                    : <AlertTriangle className="w-5 h-5 text-red-500 mt-0.5 shrink-0" />
                  }
                  <div className="flex-1 min-w-0">
                    <div className="flex items-center justify-between gap-2">
                      <p className="font-semibold text-gray-800 truncate">
                        {cropName} — {diseaseName}
                      </p>
                      <span className={`badge shrink-0 ${isHealthy ? 'bg-primary-100 text-primary-700' : 'bg-red-100 text-red-700'}`}>
                        {Math.round((a.confidence_score || 0) * 100)}%
                      </span>
                    </div>
                    <div className="flex items-center gap-3 mt-1 text-xs text-gray-500">
                      <span className="flex items-center gap-1">
                        <MapPin className="w-3 h-3" />{a.village}, {a.district}
                      </span>
                      <span className="flex items-center gap-1">
                        <Calendar className="w-3 h-3" />
                        {a.created_at ? new Date(a.created_at).toLocaleDateString(dateLocale) : 'N/A'}
                      </span>
                    </div>
                    {a.market_price && (
                      <p className="text-xs text-earth-600 mt-1">
                        💰 {a.mandi_name}: ₹{a.market_price} / {language === 'hi' ? 'क्विंटल' : 'quintal'}
                      </p>
                    )}
                  </div>
                </div>
              </Link>
            )
          })}
        </div>
      )}
    </div>
  )
}
