import { useParams, useLocation, useNavigate } from 'react-router-dom'
import { useEffect, useState } from 'react'
import { ArrowLeft, MapPin } from 'lucide-react'
import DiseaseCard from '../components/DiseaseCard'
import WeatherCard from '../components/WeatherCard'
import MarketCard from '../components/MarketCard'
import HindiRecommendation from '../components/HindiRecommendation'
import { getAnalysisDetail } from '../services/api'
import { useLanguage } from '../components/LanguageContext'

export default function Result() {
  const { id } = useParams()
  const { state } = useLocation()
  const navigate = useNavigate()
  const [data, setData] = useState(state || null)
  const { language, t } = useLanguage()

  useEffect(() => {
    if (!data) {
      getAnalysisDetail(id).then(result => {
        setData({
          disease: result,
          weather: { ...result, advice: result.weather_advice },
          market: {
            crop: result.crop_name,
            crop_en: result.crop_name_en,
            crop_hi: result.crop_name_hi,
            price: result.market_price,
            mandi_name: result.mandi_name
          },
          location: { village: result.village, district: result.district },
          hindi_recommendation: result.hindi_recommendation,
          english_recommendation: result.english_recommendation
        })
      })
    }
  }, [id])

  if (!data) return (
    <div className="flex justify-center py-20">
      <div className="animate-spin w-10 h-10 border-4 border-primary-500 border-t-transparent rounded-full" />
    </div>
  )


  const marketData = data.market ? {
    ...data.market,
    crop_hi: data.disease?.crop_name_hi || data.market.crop_hi,
    crop_en: data.disease?.crop_name_en || data.market.crop_en,
  } : null

  return (
    <div className="space-y-5 max-w-2xl mx-auto">
      
      <div className="flex items-center gap-4">
        <button onClick={() => navigate('/analyze')} className="p-2 hover:bg-gray-100 rounded-lg transition-all">
          <ArrowLeft className="w-5 h-5 text-gray-600" />
        </button>
        <div>
          <h1 className="text-xl font-bold text-gray-800">{t('resultTitle')}</h1>
          <div className="flex items-center gap-1 text-sm text-gray-500">
            <MapPin className="w-3.5 h-3.5" />
            <span>{data.location?.village}, {data.location?.district}</span>
          </div>
        </div>
      </div>

      
      <DiseaseCard disease={data.disease} />

      
      <WeatherCard weather={data.weather} />

      
      <MarketCard market={marketData} />

      
      <HindiRecommendation text={language === 'hi' ? data.hindi_recommendation : (data.english_recommendation || data.hindi_recommendation)} />

      
      <div className="flex gap-3 pb-6">
        <button onClick={() => navigate('/analyze')} className="btn-primary flex-1">
          {t('newAnalysisBtn')}
        </button>
        <button onClick={() => navigate('/dashboard')} className="flex-1 border border-gray-200 text-gray-700
          font-semibold py-3 px-6 rounded-xl hover:bg-gray-50 transition-all">
          {t('viewDashboardBtn')}
        </button>
      </div>
    </div>
  )
}
