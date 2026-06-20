import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { MapPin, User, Phone } from 'lucide-react'
import ImageUpload from '../components/ImageUpload'
import VoiceInput from '../components/VoiceInput'
import LoadingSpinner from '../components/LoadingSpinner'
import { analyzeImage } from '../services/api'
import toast from 'react-hot-toast'
import { useLanguage } from '../components/LanguageContext'

export default function Analyze() {
  const navigate = useNavigate()
  const { t } = useLanguage()
  const [image, setImage]       = useState(null)
  const [village, setVillage]   = useState('')
  const [name, setName]         = useState('')
  const [phone, setPhone]       = useState('')
  const [loading, setLoading]   = useState(false)

  const handleSubmit = async (e) => {
    e.preventDefault()
    if (!image)   return toast.error(t('selectImageError'))
    if (!village) return toast.error(t('enterVillageError'))

    setLoading(true)
    try {
      const formData = new FormData()
      formData.append('image', image)
      formData.append('village', village)
      formData.append('farmer_name', name || t('placeholderFarmer'))
      formData.append('phone', phone)

      const result = await analyzeImage(formData)
      toast.success(t('analysisSuccess'))
      navigate(`/result/${result.analysis_id}`, { state: result })
    } catch (err) {
      const msg = err.response?.data?.detail || t('analysisError')
      toast.error(msg)
    } finally {
      setLoading(false)
    }
  }

  if (loading) return <LoadingSpinner />

  return (
    <div className="max-w-xl mx-auto space-y-6">
      <div className="text-center">
        <h1 className="text-2xl font-bold text-gray-800">{t('analyzeTitle')}</h1>
        <p className="text-gray-500 text-sm mt-1">{t('voiceDesc')}</p>
      </div>

      <form onSubmit={handleSubmit} className="space-y-5">
        
        <div className="card">
          <label className="block text-sm font-semibold text-gray-700 mb-3">
            {t('uploadImage')} *
          </label>
          <ImageUpload onImageSelect={setImage} />
        </div>

        
        <div className="card space-y-4">
          <label className="block text-sm font-semibold text-gray-700">
            {t('farmerInfoSection')}
          </label>

          
          <div>
            <label className="text-xs text-gray-500 mb-1 block">{t('villageLabel')}</label>
            <div className="flex gap-2">
              <div className="relative flex-1">
                <MapPin className="absolute left-3 top-3.5 w-4 h-4 text-gray-400" />
                <input
                  type="text"
                  value={village}
                  onChange={(e) => setVillage(e.target.value)}
                  placeholder={t('placeholderVillage')}
                  className="input-field pl-9"
                  required
                />
              </div>
              <VoiceInput onTranscript={(text) => setVillage(text)} />
            </div>
          </div>

          
          <div>
            <label className="text-xs text-gray-500 mb-1 block">{t('farmerNameLabel')}</label>
            <div className="relative">
              <User className="absolute left-3 top-3.5 w-4 h-4 text-gray-400" />
              <input
                type="text"
                value={name}
                onChange={(e) => setName(e.target.value)}
                placeholder={t('placeholderFarmer')}
                className="input-field pl-9"
              />
            </div>
          </div>

          
          <div>
            <label className="text-xs text-gray-500 mb-1 block">{t('phoneLabel')}</label>
            <div className="relative">
              <Phone className="absolute left-3 top-3.5 w-4 h-4 text-gray-400" />
              <input
                type="tel"
                value={phone}
                onChange={(e) => setPhone(e.target.value)}
                placeholder={t('placeholderPhone')}
                className="input-field pl-9"
                maxLength={10}
              />
            </div>
          </div>
        </div>

        <button type="submit" className="btn-primary w-full text-base py-4">
          {t('startAnalysisBtn')}
        </button>
      </form>
    </div>
  )
}
