import { useState } from 'react'
import { Copy, Check } from 'lucide-react'
import toast from 'react-hot-toast'
import { useLanguage } from './LanguageContext'

export default function HindiRecommendation({ text }) {
  const [copied, setCopied] = useState(false)
  const { t } = useLanguage()

  if (!text) return null

  const handleCopy = () => {
    navigator.clipboard.writeText(text)
    setCopied(true)
    toast.success(t('copySuccess'))
    setTimeout(() => setCopied(false), 2000)
  }

  return (
    <div className="card border-l-4 border-primary-500">
      <div className="flex items-start justify-between mb-4">
        <h3 className="font-bold text-gray-800 flex items-center gap-2">
          {t('aiRecommendationHeader')}
        </h3>
        <button
          onClick={handleCopy}
          className="p-2 rounded-lg bg-gray-100 hover:bg-gray-200 transition-all"
          title="Copy"
        >
          {copied
            ? <Check className="w-4 h-4 text-primary-600" />
            : <Copy className="w-4 h-4 text-gray-500" />
          }
        </button>
      </div>
      <div className="bg-primary-50 rounded-xl p-4">
        <p className="text-gray-800 leading-relaxed whitespace-pre-line text-base font-hindi">
          {text}
        </p>
      </div>
    </div>
  )
}
