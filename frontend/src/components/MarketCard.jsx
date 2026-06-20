import { TrendingUp, MapPin, Calendar } from 'lucide-react'
import { useLanguage } from './LanguageContext'

export default function MarketCard({ market }) {
  const { language, t } = useLanguage()

  if (!market) return null

  const cropName = language === 'hi'
    ? (market.crop_hi || market.crop)
    : (market.crop_en || market.crop)


  const priceUnitLabel = language === 'hi' ? 'क्विंटल' : 'quintal'

  return (
    <div className="card">
      <h3 className="font-bold text-gray-800 mb-4 flex items-center gap-2">
        <TrendingUp className="w-5 h-5 text-earth-500" />
        {t('marketHeader')}
      </h3>
      <div className="bg-earth-100 rounded-xl p-4 space-y-3">
        <div className="flex items-center justify-between">
          <span className="text-gray-600 text-sm">{t('cropFieldLabel')}</span>
          <span className="font-bold text-gray-800 capitalize">{cropName}</span>
        </div>
        <div className="flex items-center justify-between">
          <span className="text-gray-600 text-sm">{t('priceFieldLabel')}</span>
          <span className="font-bold text-earth-700 text-lg">
            ₹{market.price} / {priceUnitLabel}
          </span>
        </div>
        <div className="flex items-center gap-1.5 text-sm text-gray-600">
          <MapPin className="w-4 h-4" />
          <span>{market.mandi_name}</span>
        </div>
        {market.date && (
          <div className="flex items-center gap-1.5 text-sm text-gray-500">
            <Calendar className="w-4 h-4" />
            <span>{market.date}</span>
          </div>
        )}
      </div>
    </div>
  )
}
