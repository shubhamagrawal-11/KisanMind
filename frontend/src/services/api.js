import axios from 'axios'

const api = axios.create({
  baseURL: '/api',
  timeout: 60000,
})

export const analyzeImage = async (formData) => {
  const response = await api.post('/analysis/analyze', formData, {
    headers: { 'Content-Type': 'multipart/form-data' }
  })
  return response.data
}

export const getAnalysisDetail = async (id) => {
  const response = await api.get(`/farmer/analysis/${id}`)
  return response.data
}

export const getFarmerHistory = async (phone) => {
  const response = await api.get(`/farmer/history/${phone}`)
  return response.data
}

export const getAllAnalyses = async (skip = 0, limit = 20) => {
  const response = await api.get(`/farmer/all-analyses?skip=${skip}&limit=${limit}`)
  return response.data
}

export const transcribeVoice = async (audioBlob) => {
  const formData = new FormData()
  formData.append('audio', audioBlob, 'voice.webm')
  const response = await api.post('/voice/transcribe', formData, {
    headers: { 'Content-Type': 'multipart/form-data' }
  })
  return response.data
}

export default api
