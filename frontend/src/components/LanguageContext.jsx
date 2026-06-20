import { createContext, useContext, useState, useEffect } from 'react'

const translations = {
  hi: {

    home: 'होम',
    analyze: 'विश्लेषण',
    dashboard: 'डैशबोर्ड',
    advisor: 'AI कृषि सलाहकार',
    

    heroTitle: 'किसानमाइंड',
    heroSubtitle: 'राजस्थान के किसानों का AI कृषि सलाहकार',
    heroDesc: 'फसल की फोटो अपलोड करें और पाएं — रोग पहचान, मौसम सलाह, मंडी भाव, सब हिंदी में',
    heroBtn: 'अभी शुरू करें',
    whatYouGet: 'क्या-क्या मिलेगा?',
    howItWorks: 'कैसे काम करता है?',
    uploadPhoto: 'फोटो अपलोड करें',
    provideVillage: 'गाँव का नाम दें',
    aiAnalysis: 'AI विश्लेषण करे',
    hindiAdvice: 'हिंदी सलाह पाएं',
    

    feat1Title: 'रोग पहचान',
    feat1Desc: 'AI से फसल रोग की सटीक पहचान',
    feat2Title: 'स्थान बुद्धिमत्ता',
    feat2Desc: 'गाँव से जिले और निर्देशांक',
    feat3Title: 'मौसम जानकारी',
    feat3Desc: 'वर्षा, तापमान, नमी का पूर्वानुमान',
    feat4Title: 'मंडी भाव',
    feat4Desc: 'राजस्थान मंडी के ताज़े भाव',
    feat5Title: 'हिंदी सलाह',
    feat5Desc: 'सरल हिंदी में खेती की सलाह',
    feat6Title: 'इतिहास',
    feat6Desc: 'पुरानी जाँचों का रिकॉर्ड',
    

    analyzeTitle: '📸 फसल का विश्लेषण करें',
    farmerName: 'किसान का नाम',
    villageName: 'गाँव का नाम',
    phone: 'मोबाइल नंबर',
    uploadImage: 'फसल की फोटो अपलोड करें',
    voiceDesc: 'आप अपनी आवाज़ में गाँव का नाम बोल सकते हैं',
    startAnalysisBtn: '🔍 विश्लेषण शुरू करें',
    analyzingText: 'विश्लेषण किया जा रहा है, कृपया प्रतीक्षा करें...',
    uploadPrompt: 'कोई फोटो चुनें या खींचें',
    voiceListening: 'सुन रहा हूँ...',
    voiceClick: 'आवाज दर्ज करने के लिए दबाएं',
    placeholderFarmer: 'किसान',
    placeholderVillage: 'जैसे: सीकर, नागौर, बाड़मेर',
    placeholderPhone: 'उदाहरण: 9876543210',
    selectImageError: 'फसल की फोटो चुनें',
    enterVillageError: 'गाँव का नाम दर्ज करें',
    analysisSuccess: 'विश्लेषण सफल!',
    analysisError: 'कुछ गलत हुआ, फिर से कोशिश करें',
    farmerInfoSection: '📋 किसान की जानकारी',
    villageLabel: 'गाँव का नाम *',
    farmerNameLabel: 'आपका नाम (वैकल्पिक)',
    phoneLabel: 'मोबाइल नंबर (इतिहास के लिए)',
    successVoice: 'आवाज़ समझ ली गई!',
    errorVoice: 'आवाज़ नहीं समझ पाए, फिर से बोलें',
    micPermissionError: 'माइक्रोफोन की अनुमति दें',
    imageSelectInstructions: 'यहाँ खींचें या क्लिक करें • JPG, PNG, WebP • 10MB तक',
    photoReady: '✅ फोटो तैयार है',
    diseaseClearPrompt: 'रोग की स्पष्ट फोटो लें',
    

    resultTitle: 'विश्लेषण परिणाम',
    identifiedDisease: 'AI द्वारा पहचाना गया रोग',
    accuracy: 'सटीकता',
    newAnalysisBtn: '📸 नई फोटो विश्लेषण करें',
    viewDashboardBtn: '📊 डैशबोर्ड देखें',
    aiHindiAdviceHeader: '🤖 AI सलाहकार की रिपोर्ट',
    copySuccess: 'कॉपी हो गया!',
    aiRecommendationHeader: '🤖 AI की सलाह',
    

    cropLabel: '🌱 फसल',
    symptomsLabel: '⚕️ लक्षण',
    treatmentLabel: '💊 उपचार',
    dosageLabel: '🧪 मात्रा',
    preventionLabel: '🛡️ बचाव',
    costLabel: '💰 अनुमानित खर्च',
    
    weatherHeader: '🌤️ मौसम की जानकारी',
    tempLabel: 'तापमान',
    humidityLabel: 'नमी',
    rainLabel: 'बारिश',
    windLabel: 'हवा',
    weatherAdviceLabel: 'कृषि मौसम सलाह',
    forecastLabel: '3-दिन का पूर्वानुमान',
    
    marketHeader: '💰 मंडी भाव',
    mandiLabel: 'मंडी',
    priceLabel: 'भाव',
    unitLabel: 'क्विंटल',
    cropFieldLabel: 'फसल',
    priceFieldLabel: 'भाव',
    dateFieldLabel: 'दिनांक',
    

    dashboardTitle: '📊 डैशबोर्ड',
    newAnalysisDashboard: '+ नया विश्लेषण',
    statTotal: 'कुल जाँच',
    statDiseases: 'रोग मिले',
    statHealthy: 'स्वस्थ फसल',
    noAnalysis: 'अभी तक कोई विश्लेषण नहीं हुआ',
    firstAnalysisBtn: 'पहला विश्लेषण करें',
    unknownCrop: 'अज्ञात फसल',
    

    historyTitle: '🌾 किसान इतिहास',
    historySubtitle: 'पूर्व विश्लेषण और रिपोर्ट',
    recordNotFound: 'किसान का रिकॉर्ड नहीं मिला',
    previousAnalysesCount: 'पिछले विश्लेषण',
    noPreviousAnalyses: 'अभी तक कोई विश्लेषण नहीं',
    

    weatherAdviceDefault: 'मौसम सामान्य है।',
    weatherAdviceClear: 'मौसम साफ है - छिड़काव के लिए उचित समय है।',
    weatherAdviceLightRain: 'हल्की बारिश की संभावना - आज छिड़काव टालें।',
    weatherAdviceHeavyRain: 'बारिश हो रही है - खेत में जलभराव से बचें और स्प्रे न करें।',
    weatherAdviceHot: 'तापमान बहुत अधिक है - सुबह या शाम को छिड़काव करें।',
    weatherAdviceCold: 'तापमान कम है - फसल को ठंड से बचाएं।',
    weatherAdviceHumid: 'नमी अधिक है - फंगल रोग का खतरा बढ़ सकता है।'
  },
  en: {

    home: 'Home',
    analyze: 'Analyze',
    dashboard: 'Dashboard',
    advisor: 'AI Agronomist',
    

    heroTitle: 'KisanMind',
    heroSubtitle: 'AI Agronomist for Rajasthan Farmers',
    heroDesc: 'Upload a crop photo and get instant disease diagnostics, weather advice, and market prices',
    heroBtn: 'Start Now',
    whatYouGet: 'What you will get?',
    howItWorks: 'How it works?',
    uploadPhoto: 'Upload Photo',
    provideVillage: 'Give Village Name',
    aiAnalysis: 'AI Analysis',
    hindiAdvice: 'Get AI Advice',
    

    feat1Title: 'Disease Detection',
    feat1Desc: 'Accurate AI crop disease identification',
    feat2Title: 'Location Intelligence',
    feat2Desc: 'Village to district and geocoordinates',
    feat3Title: 'Weather Info',
    feat3Desc: 'Rain, temperature, and humidity forecasts',
    feat4Title: 'Mandi Prices',
    feat4Desc: 'Latest crop rates in Rajasthan mandis',
    feat5Title: 'Bilingual Advice',
    feat5Desc: 'Agricultural advice in simple Hindi & English',
    feat6Title: 'History Record',
    feat6Desc: 'Track history of previous inspections',
    

    analyzeTitle: '📸 Analyze Crop Health',
    farmerName: 'Farmer Name',
    villageName: 'Village Name',
    phone: 'Mobile Number',
    uploadImage: 'Upload Crop Photo',
    voiceDesc: 'You can say your village name in your voice',
    startAnalysisBtn: '🔍 Start Analysis',
    analyzingText: 'Analyzing crop health, please wait...',
    uploadPrompt: 'Select or take a photo',
    voiceListening: 'Listening...',
    voiceClick: 'Press to speak',
    placeholderFarmer: 'Farmer',
    placeholderVillage: 'e.g. Laxmangarh',
    placeholderPhone: 'e.g. 9876543210',
    selectImageError: 'Please select a crop photo',
    enterVillageError: 'Please enter your village name',
    analysisSuccess: 'Analysis successful!',
    analysisError: 'Something went wrong, please try again',
    farmerInfoSection: '📋 Farmer Information',
    villageLabel: 'Village Name *',
    farmerNameLabel: 'Your Name (Optional)',
    phoneLabel: 'Mobile Number (for History)',
    successVoice: 'Voice recognized!',
    errorVoice: 'Could not understand voice, please speak again',
    micPermissionError: 'Please grant microphone permission',
    imageSelectInstructions: 'Drag & drop here or click • JPG, PNG, WebP • Up to 10MB',
    photoReady: '✅ Photo is ready',
    diseaseClearPrompt: 'Take a clear photo of the disease',
    

    resultTitle: 'Analysis Results',
    identifiedDisease: 'AI Identified Disease',
    accuracy: 'Confidence',
    newAnalysisBtn: '📸 New Photo Analysis',
    viewDashboardBtn: '📊 View Dashboard',
    aiHindiAdviceHeader: '🤖 AI Advisor Report',
    copySuccess: 'Copied!',
    aiRecommendationHeader: '🤖 AI Advice',
    

    cropLabel: '🌱 Crop',
    symptomsLabel: '⚕️ Symptoms',
    treatmentLabel: '💊 Treatment',
    dosageLabel: '🧪 Dosage',
    preventionLabel: '🛡️ Prevention',
    costLabel: '💰 Estimated Cost',
    
    weatherHeader: '🌤️ Weather Information',
    tempLabel: 'Temperature',
    humidityLabel: 'Humidity',
    rainLabel: 'Rainfall',
    windLabel: 'Wind',
    weatherAdviceLabel: 'Agro-Weather Advice',
    forecastLabel: '3-Day Forecast',
    
    marketHeader: '💰 Mandi Prices',
    mandiLabel: 'Mandi',
    priceLabel: 'Price',
    unitLabel: 'quintal',
    cropFieldLabel: 'Crop',
    priceFieldLabel: 'Price',
    dateFieldLabel: 'Date',
    

    dashboardTitle: '📊 Dashboard',
    newAnalysisDashboard: '+ New Analysis',
    statTotal: 'Total Checks',
    statDiseases: 'Diseases Found',
    statHealthy: 'Healthy Crops',
    noAnalysis: 'No analysis recorded yet',
    firstAnalysisBtn: 'Perform First Analysis',
    unknownCrop: 'Unknown Crop',
    

    historyTitle: '🌾 Farmer History',
    historySubtitle: 'Previous Analyses and Reports',
    recordNotFound: 'Farmer record not found',
    previousAnalysesCount: 'Previous Analyses',
    noPreviousAnalyses: 'No analysis history yet',
    

    weatherAdviceDefault: 'Weather is normal.',
    weatherAdviceClear: 'Weather is clear - suitable time for spraying.',
    weatherAdviceLightRain: 'Chance of light rain - delay spraying today.',
    weatherAdviceHeavyRain: 'It is raining - avoid waterlogging and do not spray.',
    weatherAdviceHot: 'Temperature is very high - spray during morning or evening.',
    weatherAdviceCold: 'Temperature is low - protect the crop from cold.',
    weatherAdviceHumid: 'Humidity is high - risk of fungal disease may increase.'
  }
}

const LanguageContext = createContext()

export function LanguageProvider({ children }) {
  const [language, setLanguageState] = useState('hi')

  useEffect(() => {
    const stored = localStorage.getItem('kisanmind_lang')
    if (stored === 'hi' || stored === 'en') {
      setLanguageState(stored)
    }
  }, [])

  const setLanguage = (lang) => {
    if (lang === 'hi' || lang === 'en') {
      setLanguageState(lang)
      localStorage.setItem('kisanmind_lang', lang)
    }
  }

  const t = (key) => {
    return translations[language]?.[key] || key
  }

  return (
    <LanguageContext.Provider value={{ language, setLanguage, t }}>
      {children}
    </LanguageContext.Provider>
  )
}

export function useLanguage() {
  const context = useContext(LanguageContext)
  if (!context) {
    throw new Error('useLanguage must be used within a LanguageProvider')
  }
  return context
}
