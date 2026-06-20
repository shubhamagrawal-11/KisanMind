import { Thermometer, Droplets, Wind, CloudRain } from 'lucide-react'
import { useLanguage } from './LanguageContext'

export default function WeatherCard({ weather }) {
  const { language, t } = useLanguage()

  if (!weather) return null

  const items = [
    { icon: Thermometer, label: t('tempLabel'), value: `${weather.temperature}°C`, color: 'text-orange-500' },
    { icon: Droplets,    label: t('humidityLabel'),    value: `${weather.humidity}%`,      color: 'text-blue-500' },
    { icon: CloudRain,   label: t('rainLabel'),  value: `${weather.rainfall} mm`,   color: 'text-cyan-500' },
    { icon: Wind,        label: t('windLabel'),    value: `${weather.wind_speed ?? 'N/A'} km/h`, color: 'text-gray-500' },
  ]

  const translateAdvice = (adviceStr) => {
    if (!adviceStr) return ''
    if (language === 'hi') return adviceStr

    const mapping = [
      { hi: "बारिश हो रही है - खेत में जलभराव से बचें और स्प्रे न करें।", enKey: "weatherAdviceHeavyRain" },
      { hi: "हल्की बारिश की संभावना - आज छिड़काव टालें।", enKey: "weatherAdviceLightRain" },
      { hi: "मौसम साफ है - छिड़काव के लिए उचित समय है।", enKey: "weatherAdviceClear" },
      { hi: "तापमान बहुत अधिक है - सुबह या शाम को छिड़काव करें।", enKey: "weatherAdviceHot" },
      { hi: "तापमान कम है - फसल को ठंड से बचाएं।", enKey: "weatherAdviceCold" },
      { hi: "नमी अधिक है - फंगल रोग का खतरा बढ़ सकता है।", enKey: "weatherAdviceHumid" },
      { hi: "मौसम सामान्य है।", enKey: "weatherAdviceDefault" },
      { hi: "मौसम शुष्क रहने की संभावना है। सुबह या शाम के समय कवकनाशी का छिड़काव करें। तेज हवा में छिड़काव न करें।", enKey: "weatherAdviceClear" },
      { hi: "हल्की बारिश की संभावना है। वर्षा रुकने के तुरंत बाद कवकनाशी का छिड़काव करें ताकि बीमारी आगे न फैले।", enKey: "weatherAdviceLightRain" },
      { hi: "मौसम ठंडा और अनुकूल है। नमी बनाए रखने के लिए आवश्यकतानुसार हल्की सिंचाई करें।", enKey: "weatherAdviceDefault" },
      { hi: "मौसम सरसों की फसल के लिए बिलकुल अनुकूल है। किसी विशेष छिड़काव की जरूरत नहीं है।", enKey: "weatherAdviceDefault" }
    ]

    let translated = adviceStr
    mapping.forEach(({ hi, enKey }) => {
      translated = translated.replace(hi, t(enKey))
    })
    return translated
  }

  return (
    <div className="card">
      <h3 className="font-bold text-gray-800 mb-4 flex items-center gap-2">
        {t('weatherHeader')}
      </h3>
      <div className="grid grid-cols-2 sm:grid-cols-4 gap-3 mb-4">
        {items.map(({ icon: Icon, label, value, color }) => (
          <div key={label} className="bg-gray-50 rounded-xl p-3 text-center">
            <Icon className={`w-5 h-5 ${color} mx-auto mb-1`} />
            <p className="text-xs text-gray-500">{label}</p>
            <p className="font-semibold text-gray-800 text-sm">{value ?? 'N/A'}</p>
          </div>
        ))}
      </div>
      {weather.advice && (
        <div className="bg-blue-50 border border-blue-100 rounded-xl p-3">
          <p className="text-sm text-blue-800">💡 {translateAdvice(weather.advice)}</p>
        </div>
      )}
    </div>
  )
}
