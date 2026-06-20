import { AlertTriangle, CheckCircle } from 'lucide-react'
import { useLanguage } from './LanguageContext'

export default function DiseaseCard({ disease }) {
  const { language, t } = useLanguage()

  if (!disease) return null

  const isHealthy = disease.disease_name?.toLowerCase().includes('healthy')
  const confidence = Math.round((disease.confidence_score || 0) * 100)


  const cropVal = disease[`crop_name_${language}`] || disease.crop_name
  const diseaseNameVal = disease[`disease_name_${language}`] || disease.disease_name
  const symptomsVal = disease[`symptoms_${language}`] || disease.symptoms
  const treatmentVal = disease[`treatment_${language}`] || disease.treatment
  const dosageVal = disease[`dosage_${language}`] || disease.dosage
  const preventionVal = disease[`prevention_${language}`] || disease.prevention
  const costVal = disease[`estimated_cost_${language}`] || disease.estimated_cost

  const rows = [
    { label: t('cropLabel'),      value: cropVal },
    { label: t('symptomsLabel'),    value: symptomsVal },
    { label: t('treatmentLabel'),    value: treatmentVal },
    { label: t('dosageLabel'),    value: dosageVal },
    { label: t('preventionLabel'),    value: preventionVal },
    { label: t('costLabel'), value: costVal },
  ]

  return (
    <div className="card">
      
      <div className="flex items-start justify-between mb-4">
        <div className="flex items-center gap-3">
          {isHealthy
            ? <CheckCircle className="w-8 h-8 text-primary-500" />
            : <AlertTriangle className="w-8 h-8 text-red-500" />
          }
          <div>
            <h3 className="font-bold text-lg text-gray-800">{diseaseNameVal}</h3>
            <p className="text-sm text-gray-500">{t('identifiedDisease')}</p>
          </div>
        </div>
        <div className={`badge ${isHealthy ? 'bg-primary-100 text-primary-700' : 'bg-red-100 text-red-700'}`}>
          {confidence}% {t('accuracy')}
        </div>
      </div>

      
      <div className="mb-5">
        <div className="w-full bg-gray-100 rounded-full h-2">
          <div
            className={`h-2 rounded-full transition-all duration-700 ${isHealthy ? 'bg-primary-500' : 'bg-red-500'}`}
            style={{ width: `${confidence}%` }}
          />
        </div>
      </div>

      
      <div className="space-y-3">
        {rows.map(({ label, value }) => value && (
          <div key={label} className="flex flex-col sm:flex-row sm:items-start gap-1 sm:gap-3">
            <span className="text-sm font-medium text-gray-500 sm:w-36 shrink-0">{label}</span>
            <span className="text-sm text-gray-800 bg-gray-50 rounded-lg px-3 py-2 flex-1">{value}</span>
          </div>
        ))}
      </div>
    </div>
  )
}
