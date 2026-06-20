import { useEffect, useState } from 'react'
import { useParams, Link } from 'react-router-dom'
import { getFarmerHistory } from '../services/api'
import { AlertTriangle, CheckCircle, Calendar } from 'lucide-react'
import { useLanguage } from '../components/LanguageContext'

export default function History() {
  const { phone } = useParams()
  const [data, setData] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')
  const { language, t } = useLanguage()

  useEffect(() => {
    getFarmerHistory(phone)
      .then(setData)
      .catch(() => setError(t('recordNotFound')))
      .finally(() => setLoading(false))
  }, [phone])

  if (loading) return (
    <div className="flex justify-center py-20">
      <div className="animate-spin w-10 h-10 border-4 border-primary-500 border-t-transparent rounded-full" />
    </div>
  )

  if (error) return (
    <div className="card text-center py-12">
      <p className="text-gray-500">{error}</p>
    </div>
  )

  return (
    <div className="space-y-5 max-w-2xl mx-auto">
      <div className="card bg-primary-50 border-primary-100">
        <h1 className="text-xl font-bold text-gray-800">👤 {data.farmer.name}</h1>
        <p className="text-sm text-gray-600 mt-1">
          📍 {data.farmer.village} • 📱 {data.farmer.phone}
        </p>
      </div>

      <h2 className="font-semibold text-gray-700">
        {t('previousAnalysesCount')} ({data.analyses.length})
      </h2>

      {data.analyses.length === 0 ? (
        <div className="card text-center py-8">
          <p className="text-gray-500">{t('noPreviousAnalyses')}</p>
        </div>
      ) : (
        <div className="space-y-3">
          {data.analyses.map((a) => {
            const isHealthy = a.disease_name?.toLowerCase().includes('healthy')

            const cropName = language === 'hi'
              ? (a.crop_name_hi || a.crop_name || t('unknownCrop'))
              : (a.crop_name_en || a.crop_name || t('unknownCrop'))

            const diseaseName = language === 'hi'
              ? (a.disease_name_hi || a.disease_name || 'N/A')
              : (a.disease_name_en || a.disease_name || 'N/A')

            const treatmentText = language === 'hi'
              ? (a.treatment_hi || a.treatment || '')
              : (a.treatment_en || a.treatment || '')

            const dateLocale = language === 'hi' ? 'hi-IN' : 'en-IN'

            return (
              <Link key={a.id} to={`/result/${a.id}`} className="card hover:shadow-md transition-all block">
                <div className="flex items-start gap-3">
                  {isHealthy
                    ? <CheckCircle className="w-5 h-5 text-primary-500 mt-0.5 shrink-0" />
                    : <AlertTriangle className="w-5 h-5 text-red-500 mt-0.5 shrink-0" />
                  }
                  <div className="flex-1">
                    <p className="font-semibold text-gray-800">
                      {cropName} — {diseaseName}
                    </p>
                    <p className="text-xs text-gray-500 mt-1 flex items-center gap-1">
                      <Calendar className="w-3 h-3" />
                      {a.created_at ? new Date(a.created_at).toLocaleDateString(dateLocale) : 'N/A'}
                    </p>
                    {treatmentText && (
                      <p className="text-sm text-gray-600 mt-2 line-clamp-2">
                        {treatmentText}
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
