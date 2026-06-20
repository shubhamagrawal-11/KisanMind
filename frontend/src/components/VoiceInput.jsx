import { useState, useRef } from 'react'
import { Mic, MicOff, Loader } from 'lucide-react'
import { transcribeVoice } from '../services/api'
import toast from 'react-hot-toast'
import { useLanguage } from './LanguageContext'

export default function VoiceInput({ onTranscript }) {
  const [recording, setRecording] = useState(false)
  const [loading, setLoading] = useState(false)
  const { t } = useLanguage()
  const mediaRef = useRef(null)
  const chunksRef = useRef([])

  const startRecording = async () => {
    try {
      const stream = await navigator.mediaDevices.getUserMedia({ audio: true })
      chunksRef.current = []
      const recorder = new MediaRecorder(stream)
      mediaRef.current = recorder

      recorder.ondataavailable = (e) => chunksRef.current.push(e.data)
      recorder.onstop = async () => {
        stream.getTracks().forEach(t => t.stop())
        const blob = new Blob(chunksRef.current, { type: 'audio/webm' })
        setLoading(true)
        try {
          const result = await transcribeVoice(blob)
          onTranscript(result.text)
          toast.success(t('successVoice'))
        } catch {
          toast.error(t('errorVoice'))
        } finally {
          setLoading(false)
        }
      }

      recorder.start()
      setRecording(true)
    } catch {
      toast.error(t('micPermissionError'))
    }
  }

  const stopRecording = () => {
    mediaRef.current?.stop()
    setRecording(false)
  }

  return (
    <button
      type="button"
      onClick={recording ? stopRecording : startRecording}
      disabled={loading}
      title={t('voiceClick')}
      className={`p-3 rounded-xl transition-all ${
        recording
          ? 'bg-red-500 hover:bg-red-600 text-white animate-pulse'
          : 'bg-gray-100 hover:bg-gray-200 text-gray-600'
      } disabled:opacity-50`}
    >
      {loading
        ? <Loader className="w-5 h-5 animate-spin" />
        : recording
          ? <MicOff className="w-5 h-5" />
          : <Mic className="w-5 h-5" />
      }
    </button>
  )
}
