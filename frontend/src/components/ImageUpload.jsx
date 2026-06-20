import { useState, useRef } from 'react'
import { Upload, Image, X } from 'lucide-react'
import { useLanguage } from './LanguageContext'

export default function ImageUpload({ onImageSelect }) {
  const [preview, setPreview] = useState(null)
  const [dragging, setDragging] = useState(false)
  const { t } = useLanguage()
  const inputRef = useRef()

  const handleFile = (file) => {
    if (!file) return
    if (!file.type.startsWith('image/')) return

    const reader = new FileReader()
    reader.onload = (e) => setPreview(e.target.result)
    reader.readAsDataURL(file)
    onImageSelect(file)
  }

  const handleDrop = (e) => {
    e.preventDefault()
    setDragging(false)
    const file = e.dataTransfer.files[0]
    handleFile(file)
  }

  const handleChange = (e) => handleFile(e.target.files[0])

  const clear = () => {
    setPreview(null)
    onImageSelect(null)
    inputRef.current.value = ''
  }

  return (
    <div className="w-full">
      {!preview ? (
        <div
          onClick={() => inputRef.current.click()}
          onDrop={handleDrop}
          onDragOver={(e) => { e.preventDefault(); setDragging(true) }}
          onDragLeave={() => setDragging(false)}
          className={`border-2 border-dashed rounded-2xl p-8 text-center cursor-pointer transition-all
            ${dragging
              ? 'border-primary-500 bg-primary-50 scale-[1.02]'
              : 'border-gray-300 hover:border-primary-400 hover:bg-primary-50'
            }`}
        >
          <div className="flex flex-col items-center gap-3">
            <div className="w-16 h-16 bg-primary-100 rounded-full flex items-center justify-center">
              <Upload className="w-8 h-8 text-primary-600" />
            </div>
            <div>
              <p className="font-semibold text-gray-700">{t('uploadPrompt')}</p>
              <p className="text-sm text-gray-500 mt-1">
                {t('imageSelectInstructions')}
              </p>
            </div>
            <div className="flex items-center gap-2 text-xs text-primary-600 bg-primary-50 px-3 py-1.5 rounded-full">
              <Image className="w-3.5 h-3.5" />
              <span>{t('diseaseClearPrompt')}</span>
            </div>
          </div>
          <input
            ref={inputRef}
            type="file"
            accept="image/jpeg,image/png,image/webp"
            onChange={handleChange}
            className="hidden"
          />
        </div>
      ) : (
        <div className="relative rounded-2xl overflow-hidden border-2 border-primary-300 shadow-md">
          <img src={preview} alt="Preview" className="w-full h-64 object-cover" />
          <button
            onClick={clear}
            className="absolute top-3 right-3 bg-white/90 hover:bg-white rounded-full p-1.5
                       shadow-md transition-all hover:scale-110"
          >
            <X className="w-4 h-4 text-gray-700" />
          </button>
          <div className="absolute bottom-0 left-0 right-0 bg-gradient-to-t from-black/50 to-transparent p-3">
            <p className="text-white text-sm font-medium">{t('photoReady')}</p>
          </div>
        </div>
      )}
    </div>
  )
}
