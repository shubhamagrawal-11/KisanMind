import httpx
import base64
from app.core.config import get_settings

settings = get_settings()


DISEASE_INFO = {
    "healthy": {
        "disease_name": "Healthy / स्वस्थ फसल",
        "disease_name_en": "Healthy",
        "disease_name_hi": "स्वस्थ फसल",
        "symptoms": "No disease symptoms detected. Crop looks healthy.",
        "symptoms_en": "No disease symptoms detected. Crop looks healthy.",
        "symptoms_hi": "कोई रोग लक्षण नहीं पाए गए। फसल स्वस्थ दिख रही है।",
        "treatment": "No treatment needed",
        "treatment_en": "No treatment needed",
        "treatment_hi": "किसी उपचार की आवश्यकता नहीं है।",
        "dosage": "N/A",
        "dosage_en": "N/A",
        "dosage_hi": "N/A",
        "prevention": "Continue regular monitoring and balanced fertilization",
        "prevention_en": "Continue regular monitoring and balanced fertilization",
        "prevention_hi": "नियमित निगरानी और संतुलित उर्वरक प्रयोग जारी रखें।",
        "estimated_cost": "N/A",
        "estimated_cost_en": "N/A",
        "estimated_cost_hi": "N/A"
    },
    "bacterial_spot": {
        "disease_name": "Bacterial Spot / जीवाणु धब्बा",
        "disease_name_en": "Bacterial Spot",
        "disease_name_hi": "जीवाणु धब्बा",
        "symptoms": "Small water-soaked spots on leaves turning brown with yellow halo",
        "symptoms_en": "Small water-soaked spots on leaves turning brown with yellow halo",
        "symptoms_hi": "पत्तियों पर छोटे पानी से भीगे धब्बे जो पीले प्रभामंडल के साथ भूरे रंग के हो जाते हैं।",
        "treatment": "Copper-based bactericide spray",
        "treatment_en": "Copper-based bactericide spray",
        "treatment_hi": "तांबा-आधारित जीवाणुनाशक का छिड़काव करें।",
        "dosage": "Copper oxychloride 3g/liter water, spray every 7 days",
        "dosage_en": "Copper oxychloride 3g/liter water, spray every 7 days",
        "dosage_hi": "कॉपर ऑक्सीक्लोराइड @ 3 ग्राम प्रति लीटर पानी में मिलाकर हर 7 दिन में छिड़काव करें।",
        "prevention": "Use disease-free seeds, avoid overhead irrigation",
        "prevention_en": "Use disease-free seeds, avoid overhead irrigation",
        "prevention_hi": "रोगमुक्त बीजों का उपयोग करें, ऊपर से सिंचाई करने से बचें।",
        "estimated_cost": "Rs. 300-500 per acre",
        "estimated_cost_en": "Rs. 300-500 per acre",
        "estimated_cost_hi": "₹300 - ₹500 प्रति एकड़"
    },
    "early_blight": {
        "disease_name": "Early Blight / अगेती झुलसा",
        "disease_name_en": "Early Blight",
        "disease_name_hi": "अगेती झुलसा",
        "symptoms": "Dark brown circular spots with concentric rings on older leaves",
        "symptoms_en": "Dark brown circular spots with concentric rings on older leaves",
        "symptoms_hi": "पुरानी पत्तियों पर संकेंद्रीय छल्लों के साथ गहरे भूरे रंग के गोल धब्बे।",
        "treatment": "Mancozeb or Chlorothalonil fungicide",
        "treatment_en": "Mancozeb or Chlorothalonil fungicide",
        "treatment_hi": "मैनकोज़ेब या क्लोरोथालोनिल कवकनाशी का छिड़काव करें।",
        "dosage": "Mancozeb 2.5g/liter water, spray every 10 days",
        "dosage_en": "Mancozeb 2.5g/liter water, spray every 10 days",
        "dosage_hi": "मैनकोज़ेब @ 2.5 ग्राम प्रति लीटर पानी में मिलाकर हर 10 दिन में छिड़काव करें।",
        "prevention": "Crop rotation, remove infected leaves, avoid wet conditions",
        "prevention_en": "Crop rotation, remove infected leaves, avoid wet conditions",
        "prevention_hi": "फसल चक्र अपनाएं, संक्रमित पत्तियां हटाएं, गीली स्थितियों से बचें।",
        "estimated_cost": "Rs. 400-600 per acre",
        "estimated_cost_en": "Rs. 400-600 per acre",
        "estimated_cost_hi": "₹400 - ₹600 प्रति एकड़"
    },
    "late_blight": {
        "disease_name": "Late Blight / पछेती झुलसा",
        "disease_name_en": "Late Blight",
        "disease_name_hi": "पछेती झुलसा",
        "symptoms": "Water-soaked pale green lesions turning brown-black on leaves and stems",
        "symptoms_en": "Water-soaked pale green lesions turning brown-black on leaves and stems",
        "symptoms_hi": "पत्तियों और तनों पर पानी से भीगे हल्के हरे रंग के धब्बे जो भूरे-काले हो जाते हैं।",
        "treatment": "Metalaxyl + Mancozeb fungicide spray",
        "treatment_en": "Metalaxyl + Mancozeb fungicide spray",
        "treatment_hi": "मेटालैक्सिल + मैनकोज़ेब कवकनाशी का छिड़काव।",
        "dosage": "Ridomil Gold 2.5g/liter, spray every 7 days",
        "dosage_en": "Ridomil Gold 2.5g/liter, spray every 7 days",
        "dosage_hi": "रिडोमिल गोल्ड @ 2.5 ग्राम प्रति लीटर पानी में मिलाकर हर 7 दिन में छिड़काव करें।",
        "prevention": "Plant resistant varieties, avoid excess moisture",
        "prevention_en": "Plant resistant varieties, avoid excess moisture",
        "prevention_hi": "प्रतिरोधी किस्में लगाएं, अत्यधिक नमी से बचें।",
        "estimated_cost": "Rs. 600-900 per acre",
        "estimated_cost_en": "Rs. 600-900 per acre",
        "estimated_cost_hi": "₹600 - ₹900 प्रति एकड़"
    },
    "powdery_mildew": {
        "disease_name": "Powdery Mildew / भभूतिया रोग",
        "disease_name_en": "Powdery Mildew",
        "disease_name_hi": "भभूतिया रोग",
        "symptoms": "White powdery coating on leaves and stems",
        "symptoms_en": "White powdery coating on leaves and stems",
        "symptoms_hi": "पत्तियों और तनों पर सफेद पाउडर जैसी परत।",
        "treatment": "Sulfur-based fungicide or Hexaconazole spray",
        "treatment_en": "Sulfur-based fungicide or Hexaconazole spray",
        "treatment_hi": "सल्फर आधारित कवकनाशी या हेक्साकोनाज़ोल का छिड़काव।",
        "dosage": "Hexaconazole 1ml/liter water, spray every 10 days",
        "dosage_en": "Hexaconazole 1ml/liter water, spray every 10 days",
        "dosage_hi": "हेक्साकोनाज़ोल @ 1 मिली प्रति लीटर पानी में मिलाकर हर 10 दिन में छिड़काव करें।",
        "prevention": "Avoid dense planting, use resistant varieties",
        "prevention_en": "Avoid dense planting, use resistant varieties",
        "prevention_hi": "सघन रोपण से बचें, प्रतिरोधी किस्मों का उपयोग करें।",
        "estimated_cost": "Rs. 250-450 per acre",
        "estimated_cost_en": "Rs. 250-450 per acre",
        "estimated_cost_hi": "₹250 - ₹450 प्रति एकड़"
    },
    "rust": {
        "disease_name": "Rust / रतुआ रोग",
        "disease_name_en": "Rust",
        "disease_name_hi": "रतुआ रोग",
        "symptoms": "Orange-brown pustules on leaves and stems",
        "symptoms_en": "Orange-brown pustules on leaves and stems",
        "symptoms_hi": "पत्तियों और तनों पर नारंगी-भूरे रंग के दाने (पस्ट्यूल)।",
        "treatment": "Propiconazole or Tebuconazole fungicide",
        "treatment_en": "Propiconazole or Tebuconazole fungicide",
        "treatment_hi": "प्रोपिकोनाज़ोल या टेबुकोनाज़ोल कवकनाशी।",
        "dosage": "Propiconazole 1ml/liter water, 2-3 sprays at 15 day intervals",
        "dosage_en": "Propiconazole 1ml/liter water, 2-3 sprays at 15 day intervals",
        "dosage_hi": "प्रोपिकोनाज़ोल @ 1 मिली प्रति लीटर पानी में, 15 दिन के अंतराल पर 2-3 छिड़काव।",
        "prevention": "Use rust-resistant varieties, early sowing",
        "prevention_en": "Use rust-resistant varieties, early sowing",
        "prevention_hi": "रतुआ-प्रतिरोधी किस्मों का उपयोग करें, जल्दी बुवाई करें।",
        "estimated_cost": "Rs. 500-800 per acre",
        "estimated_cost_en": "Rs. 500-800 per acre",
        "estimated_cost_hi": "₹500 - ₹800 प्रति एकड़"
    },
    "leaf_scorch": {
        "disease_name": "Leaf Scorch / पत्ती झुलसन",
        "disease_name_en": "Leaf Scorch",
        "disease_name_hi": "पत्ती झुलसन",
        "symptoms": "Brown edges and tips on leaves, yellowing",
        "symptoms_en": "Brown edges and tips on leaves, yellowing",
        "symptoms_hi": "पत्तियों के भूरे किनारे और सिरे, पीला पड़ना।",
        "treatment": "Potassium fertilizer, adequate irrigation",
        "treatment_en": "Potassium fertilizer, adequate irrigation",
        "treatment_hi": "पोटेशियम उर्वरक, पर्याप्त सिंचाई।",
        "dosage": "MOP 20kg/acre, foliar spray 1% KCl",
        "dosage_en": "MOP 20kg/acre, foliar spray 1% KCl",
        "dosage_hi": "एमओपी @ 20 किलोग्राम प्रति एकड़, 1% केसीएल का पर्णीय छिड़काव।",
        "prevention": "Proper irrigation management, balanced nutrition",
        "prevention_en": "Proper irrigation management, balanced nutrition",
        "prevention_hi": "उचित सिंचाई प्रबंधन, संतुलित पोषण।",
        "estimated_cost": "Rs. 200-400 per acre",
        "estimated_cost_en": "Rs. 200-400 per acre",
        "estimated_cost_hi": "₹200 - ₹400 प्रति एकड़"
    },
    "mosaic_virus": {
        "disease_name": "Mosaic Virus / मोजेक वायरस",
        "disease_name_en": "Mosaic Virus",
        "disease_name_hi": "मोजेक वायरस",
        "symptoms": "Yellow-green mosaic pattern on leaves, stunted growth",
        "symptoms_en": "Yellow-green mosaic pattern on leaves, stunted growth",
        "symptoms_hi": "पत्तियों पर पीला-हरा मोज़ेक पैटर्न, रुका हुआ विकास।",
        "treatment": "No direct cure, control aphid vectors with insecticide",
        "treatment_en": "No direct cure, control aphid vectors with insecticide",
        "treatment_hi": "कोई सीधा इलाज नहीं, कीटनाशक से एफिड वाहकों को नियंत्रित करें।",
        "dosage": "Imidacloprid 0.5ml/liter to control aphids",
        "dosage_en": "Imidacloprid 0.5ml/liter to control aphids",
        "dosage_hi": "एफिड्स नियंत्रण के लिए इमिडाक्लोप्रिड @ 0.5 मिली प्रति लीटर पानी।",
        "prevention": "Remove infected plants, control insect vectors",
        "prevention_en": "Remove infected plants, control insect vectors",
        "prevention_hi": "संक्रमित पौधे निकालें, कीट वाहकों को नियंत्रित करें।",
        "estimated_cost": "Rs. 300-600 per acre",
        "estimated_cost_en": "Rs. 300-600 per acre",
        "estimated_cost_hi": "₹300 - ₹600 प्रति एकड़"
    },
    "leaf_curl": {
        "disease_name": "Leaf Curl / पत्ती मरोड़",
        "disease_name_en": "Leaf Curl",
        "disease_name_hi": "पत्ती मरोड़",
        "symptoms": "Leaves curl upward or downward, yellowing at edges",
        "symptoms_en": "Leaves curl upward or downward, yellowing at edges",
        "symptoms_hi": "पत्तियां ऊपर या नीचे की ओर मुड़ जाती हैं, किनारों पर पीलापन।",
        "treatment": "Imidacloprid or Thiamethoxam insecticide for whitefly control",
        "treatment_en": "Imidacloprid or Thiamethoxam insecticide for whitefly control",
        "treatment_hi": "सफेद मक्खी नियंत्रण के लिए इमिडाक्लोप्रिड या थायामेथोक्सम कीटनाशक।",
        "dosage": "Imidacloprid 0.3ml/liter, spray 2-3 times at 10 day intervals",
        "dosage_en": "Imidacloprid 0.3ml/liter, spray 2-3 times at 10 day intervals",
        "dosage_hi": "इमिडाक्लोप्रिड @ 0.3 मिली प्रति लीटर, 10 दिन के अंतराल पर 2-3 बार छिड़काव करें।",
        "prevention": "Use virus-resistant varieties, remove infected plants",
        "prevention_en": "Use virus-resistant varieties, remove infected plants",
        "prevention_hi": "वायरस-प्रतिरोधी किस्मों का उपयोग करें, संक्रमित पौधे हटा दें।",
        "estimated_cost": "Rs. 400-700 per acre",
        "estimated_cost_en": "Rs. 400-700 per acre",
        "estimated_cost_hi": "₹400 - ₹700 प्रति एकड़"
    },
    "default": {
        "disease_name": "Unknown Disease / अज्ञात रोग",
        "disease_name_en": "Unknown Disease",
        "disease_name_hi": "अज्ञात रोग",
        "symptoms": "Abnormal symptoms detected on crop",
        "symptoms_en": "Abnormal symptoms detected on crop",
        "symptoms_hi": "फसल पर असामान्य लक्षण पाए गए हैं।",
        "treatment": "Consult local KVK agronomist for specific treatment",
        "treatment_en": "Consult local KVK agronomist for specific treatment",
        "treatment_hi": "विशिष्ट उपचार के लिए स्थानीय केवीके (KVK) कृषि वैज्ञानिक से सलाह लें।",
        "dosage": "Contact your district agriculture office",
        "dosage_en": "Contact your district agriculture office",
        "dosage_hi": "अपने जिला कृषि कार्यालय से संपर्क करें।",
        "prevention": "Regular monitoring, balanced fertilization, proper irrigation",
        "prevention_en": "Regular monitoring, balanced fertilization, proper irrigation",
        "prevention_hi": "नियमित निगरानी, संतुलित खाद, उचित सिंचाई।",
        "estimated_cost": "Rs. 300-700 per acre",
        "estimated_cost_en": "Rs. 300-700 per acre",
        "estimated_cost_hi": "₹300 - ₹700 प्रति एकड़"
    }
}

CROP_KEYWORDS = {
    "wheat": "Wheat / गेहूं",
    "rice": "Rice / धान",
    "maize": "Maize / मक्का",
    "corn": "Maize / मक्का",
    "tomato": "Tomato / टमाटर",
    "potato": "Potato / आलू",
    "cotton": "Cotton / कपास",
    "mustard": "Mustard / सरसों",
    "soybean": "Soybean / सोयाबीन",
    "gram": "Gram / चना",
    "apple": "Apple / सेब",
    "cherry": "Cherry / चेरी",
    "grape": "Grape / अंगूर",
    "squash": "Squash / कद्दू",
    "strawberry": "Strawberry / स्ट्रॉबेरी",
    "blueberry": "Blueberry / ब्लूबेरी",
    "raspberry": "Raspberry / रास्पबेरी",
    "peach": "Peach / आडू",
    "pepper": "Bell Pepper / शिमला मिर्च",
    "bajra": "Pearl Millet / बाजरा",
    "millet": "Pearl Millet / बाजरा",
    "jowar": "Sorghum / ज्वार",
    "sorghum": "Sorghum / ज्वार",
    "chickpea": "Gram / चना",
    "plant": "Crop / फसल",
}


def get_disease_info(label: str) -> dict:
    label_lower = label.lower().replace(" ", "_").replace("-", "_")
    

    disease_keywords = ["blight", "spot", "mildev", "mildew", "rust", "scorch", "virus", "rot", "mold", "mite"]
    is_healthy = "healthy" in label_lower or ("leaf" in label_lower and not any(k in label_lower for k in disease_keywords))
    
    if is_healthy:
        return DISEASE_INFO["healthy"]
        
    for key in DISEASE_INFO:
        if key in label_lower or label_lower in key:
            return DISEASE_INFO[key]
            

    if "rot" in label_lower:
        return {
            "disease_name": "Black Rot / काला सड़न रोग",
            "disease_name_en": "Black Rot",
            "disease_name_hi": "काला सड़न रोग",
            "symptoms": "Dark decaying spots on leaves and fruit.",
            "symptoms_en": "Dark decaying spots on leaves and fruit.",
            "symptoms_hi": "पत्तियों या फलों पर गहरे भूरे/काले धब्बे और सड़न पैदा होना।",
            "treatment": "Apply copper fungicides or mancozeb.",
            "treatment_en": "Apply copper fungicides or mancozeb.",
            "treatment_hi": "कॉपर कवकनाशी या मैंकोजेब का छिड़काव करें।",
            "dosage": "Mancozeb 2.5g/liter water.",
            "dosage_en": "Mancozeb 2.5g/liter water.",
            "dosage_hi": "मैंकोजेब @ 2.5 ग्राम प्रति लीटर पानी का छिड़काव करें।",
            "prevention": "Remove infected debris.",
            "prevention_en": "Remove infected debris.",
            "prevention_hi": "संक्रमित पत्तियों और मलबे को नष्ट करें, पौधों के बीच वायु प्रवाह बनाए रखें।",
            "estimated_cost": "Rs. 300-500 per acre",
            "estimated_cost_en": "Rs. 300-500 per acre",
            "estimated_cost_hi": "₹300 - ₹500 प्रति एकड़"
        }
    if "mold" in label_lower:
        return {
            "disease_name": "Leaf Mold / पत्ती का मोल्ड",
            "disease_name_en": "Leaf Mold",
            "disease_name_hi": "पत्ती का मोल्ड",
            "symptoms": "Olive-green mold on leaf undersides, yellow spots above.",
            "symptoms_en": "Olive-green mold on leaf undersides, yellow spots above.",
            "symptoms_hi": "पत्ती की ऊपरी सतह पर पीले धब्बे और निचली सतह पर हल्के जैतूनी-हरे रंग के फफूंद धब्बे।",
            "treatment": "Spray chlorothalonil or copper fungicides.",
            "treatment_en": "Spray chlorothalonil or copper fungicides.",
            "treatment_hi": "क्लोरोथालोनिल या कॉपर कवकनाशी का छिड़काव करें।",
            "dosage": "Copper oxychloride 3g/liter water.",
            "dosage_en": "Copper oxychloride 3g/liter water.",
            "dosage_hi": "कॉपर ऑक्सीक्लोराइड @ 3 ग्राम प्रति लीटर पानी का उपयोग करें।",
            "prevention": "Reduce humidity, spacing plants.",
            "prevention_en": "Reduce humidity, spacing plants.",
            "prevention_hi": "खेत में नमी कम करें, पौधों के बीच पर्याप्त दूरी रखें।",
            "estimated_cost": "Rs. 400-600 per acre",
            "estimated_cost_en": "Rs. 400-600 per acre",
            "estimated_cost_hi": "₹400 - ₹600 प्रति एकड़"
        }
    if "mite" in label_lower:
        return {
            "disease_name": "Spider Mites / मकड़ी के कण",
            "disease_name_en": "Spider Mites",
            "disease_name_hi": "मकड़ी के कण",
            "symptoms": "Tiny white speckles and fine webbing on leaves.",
            "symptoms_en": "Tiny white speckles and fine webbing on leaves.",
            "symptoms_hi": "पत्तियों पर छोटे सफेद या पीले धब्बे (Speckles) और पत्तियों के नीचे बारीक जाला।",
            "treatment": "Spray miticide or neem oil.",
            "treatment_en": "Spray miticide or neem oil.",
            "treatment_hi": "माइटिसाइड (जैसे एबामेक्टिन) या नीम के तेल का छिड़काव करें।",
            "dosage": "Neem oil 5ml/liter water.",
            "dosage_en": "Neem oil 5ml/liter water.",
            "dosage_hi": "नीम का तेल @ 5 मिलीलीटर प्रति लीटर पानी का छिड़काव करें।",
            "prevention": "Maintain leaf humidity and irrigate.",
            "prevention_en": "Maintain leaf humidity and irrigate.",
            "prevention_hi": "फसल में नमी बनाए रखें, आवश्यकतानुसार सिंचाई करें।",
            "estimated_cost": "Rs. 300-500 per acre",
            "estimated_cost_en": "Rs. 300-500 per acre",
            "estimated_cost_hi": "₹300 - ₹500 प्रति एकड़"
        }
        
    return DISEASE_INFO["default"]


def get_crop_name(project_slug: str, label: str = "") -> str:

    label_lower = label.lower()
    for key, name in CROP_KEYWORDS.items():
        if key in label_lower:
            return name
            

    for key, name in CROP_KEYWORDS.items():
        if key in project_slug.lower():
            return name
    return "Crop / फसल"


async def detect_disease_roboflow(image_path: str, workspace: str = None, project: str = None, version: int = 1) -> dict:
    """
    Detect crop disease using Roboflow hosted inference.
    Uses your workspace model if provided, else falls back to Gemini/Groq.
    """
    api_key = settings.roboflow_api_key


    ws = workspace or getattr(settings, 'roboflow_workspace', '')
    proj = project or getattr(settings, 'roboflow_project', '')
    ver = version or getattr(settings, 'roboflow_version', 1)

    if not ws or not proj:
        raise RuntimeError("No Roboflow model configured. Set ROBOFLOW_WORKSPACE and ROBOFLOW_PROJECT in .env")

    with open(image_path, "rb") as f:
        image_bytes = f.read()


    for endpoint in ["classify", "detect"]:
        try:
            url = f"https://{endpoint}.roboflow.com/{ws}/{proj}/{ver}"
            async with httpx.AsyncClient(timeout=30) as client:
                response = await client.post(
                    url,
                    params={"api_key": api_key},
                    files={"file": ("image.jpg", image_bytes, "image/jpeg")}
                )
                if response.status_code == 200:
                    return _parse_response(response.json(), proj)
        except Exception:
            continue

    raise RuntimeError("Roboflow inference failed — no model available")


def _format_bilingual_response(disease_info: dict, crop_name: str) -> dict:
    crop_parts = crop_name.split(" / ")
    crop_name_en = crop_parts[0]
    crop_name_hi = crop_parts[1] if len(crop_parts) > 1 else crop_parts[0]
    
    disease_name = disease_info.get("disease_name", "Unknown")
    disease_parts = disease_name.split(" / ")
    disease_name_en = disease_parts[0]
    disease_name_hi = disease_parts[1] if len(disease_parts) > 1 else disease_parts[0]
    
    res = {
        "crop_name": crop_name,
        "crop_name_en": crop_name_en,
        "crop_name_hi": crop_name_hi,
        "disease_name": disease_name,
        "disease_name_en": disease_name_en,
        "disease_name_hi": disease_name_hi,
    }
    
    for k, v in disease_info.items():
        if k not in ["crop_name", "disease_name"]:
            res[k] = v
            
    return res


def _parse_response(data: dict, project_slug: str) -> dict:
    """Parse Roboflow response into disease info."""
    crop_name = get_crop_name(project_slug)


    if "predictions" in data and isinstance(data["predictions"], list):
        predictions = data["predictions"]
        if not predictions:
            res = _format_bilingual_response(DISEASE_INFO["healthy"], crop_name)
            res["confidence_score"] = 0.95
            return res

        if "class" in predictions[0]:
            best = max(predictions, key=lambda x: x.get("confidence", 0))
        else:
            best = predictions[0]

        label = best.get("class", "unknown")
        confidence = round(best.get("confidence", 0.8), 2)
        disease_info = get_disease_info(label)
        crop_name = get_crop_name(project_slug, label)

        res = _format_bilingual_response(disease_info, crop_name)
        res["confidence_score"] = confidence
        res["raw_label"] = label
        return res


    if "top" in data:
        label = data.get("top", "unknown")
        confidence = round(data.get("confidence", 0.8), 2)
        disease_info = get_disease_info(label)
        crop_name = get_crop_name(project_slug, label)
        
        res = _format_bilingual_response(disease_info, crop_name)
        res["confidence_score"] = confidence
        res["raw_label"] = label
        return res

    res = _format_bilingual_response(DISEASE_INFO["default"], crop_name)
    res["confidence_score"] = 0.0
    return res
