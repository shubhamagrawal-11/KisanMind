import google.generativeai as genai
from PIL import Image
import json
import re
from app.core.config import get_settings

settings = get_settings()
genai.configure(api_key=settings.gemini_api_key)


def _clean_json(text: str) -> str:
    """Strip markdown code fences if present."""
    text = re.sub(r"^```(?:json)?\s*", "", text.strip())
    text = re.sub(r"\s*```$", "", text.strip())
    return text.strip()


async def detect_disease(image_path: str) -> dict:
    """Use Gemini Vision to detect crop disease from image."""
    try:
        model = genai.GenerativeModel("gemini-2.5-flash")
        image = Image.open(image_path)

        prompt = """Analyze this crop image and detect any disease.
        Return a JSON object with these exact keys:
        {
            "crop_name": "name of the crop in English",
            "crop_name_en": "name of the crop in English",
            "crop_name_hi": "name of the crop in Hindi (Devanagari)",
            "disease_name": "name of disease or Healthy if no disease in English",
            "disease_name_en": "name of disease or Healthy if no disease in English",
            "disease_name_hi": "name of disease or Healthy in Hindi (Devanagari)",
            "confidence_score": 0.95,
            "symptoms": "visible symptoms description in English",
            "symptoms_en": "visible symptoms description in English",
            "symptoms_hi": "visible symptoms description in Hindi (Devanagari)",
            "treatment": "recommended treatment in English",
            "treatment_en": "recommended treatment in English",
            "treatment_hi": "recommended treatment in Hindi (Devanagari)",
            "dosage": "pesticide/fungicide dosage in English if applicable",
            "dosage_en": "pesticide/fungicide dosage in English if applicable",
            "dosage_hi": "pesticide/fungicide dosage in Hindi (Devanagari) if applicable",
            "prevention": "prevention measures in English",
            "prevention_en": "prevention measures in English",
            "prevention_hi": "prevention measures in Hindi (Devanagari)",
            "estimated_cost": "estimated treatment cost in INR in English",
            "estimated_cost_en": "estimated treatment cost in INR in English",
            "estimated_cost_hi": "estimated treatment cost in INR in Hindi (Devanagari)"
        }
        Return ONLY the JSON, no extra text."""

        response = model.generate_content([prompt, image])
        cleaned = _clean_json(response.text)
        return json.loads(cleaned)

    except json.JSONDecodeError:
        return _fallback_disease_response()
    except Exception as e:
        raise RuntimeError(f"Gemini disease detection failed: {str(e)}")


async def generate_hindi_recommendation(context: dict) -> str:
    """Generate final Hindi recommendation combining all data."""
    try:
        model = genai.GenerativeModel("gemini-2.5-flash")

        prompt = f"""
        You are an expert agricultural advisor. Based on the following data,
        write a helpful farming advice in simple Hindi (Devanagari script)
        that a village farmer can easily understand.

        Crop Disease: {context.get('disease_name', 'Unknown')}
        Symptoms: {context.get('symptoms', 'N/A')}
        Treatment: {context.get('treatment', 'N/A')}
        Dosage: {context.get('dosage', 'N/A')}
        Prevention: {context.get('prevention', 'N/A')}
        Estimated Cost: {context.get('estimated_cost', 'N/A')}
        Village: {context.get('village', 'N/A')}, District: {context.get('district', 'N/A')}
        Weather: Temperature {context.get('temperature', 'N/A')}°C,
                 Humidity {context.get('humidity', 'N/A')}%,
                 Rainfall {context.get('rainfall', 'N/A')} mm
        Nearest Mandi: {context.get('mandi_name', 'N/A')}
        Market Price: {context.get('market_price', 'N/A')}

        Write advice covering:
        1. रोग की पहचान (Disease identification)
        2. उपचार कैसे करें (How to treat)
        3. मौसम के अनुसार सलाह (Weather-based advice)
        4. बाजार भाव की जानकारी (Market price info)
        5. आगे की सावधानी (Future precautions)

        Keep the language simple, warm, and encouraging for the farmer.
        """

        response = model.generate_content(prompt)
        return response.text

    except Exception as e:
        raise RuntimeError(f"Gemini Hindi generation failed: {str(e)}")


async def generate_english_recommendation(context: dict) -> str:
    """Generate final English recommendation combining all data."""
    try:
        model = genai.GenerativeModel("gemini-2.5-flash")

        prompt = f"""
        You are an expert agricultural advisor. Based on the following data,
        write a helpful farming advice in simple, clear English
        that a farmer can easily understand.

        Crop Disease: {context.get('disease_name', 'Unknown')}
        Symptoms: {context.get('symptoms', 'N/A')}
        Treatment: {context.get('treatment', 'N/A')}
        Dosage: {context.get('dosage', 'N/A')}
        Prevention: {context.get('prevention', 'N/A')}
        Estimated Cost: {context.get('estimated_cost', 'N/A')}
        Village: {context.get('village', 'N/A')}, District: {context.get('district', 'N/A')}
        Weather: Temperature {context.get('temperature', 'N/A')}°C,
                 Humidity {context.get('humidity', 'N/A')}%,
                 Rainfall {context.get('rainfall', 'N/A')} mm
        Nearest Mandi: {context.get('mandi_name', 'N/A')}
        Market Price: {context.get('market_price', 'N/A')}

        Write advice covering:
        1. Disease identification
        2. How to treat
        3. Weather-based advice
        4. Market price info
        5. Future precautions

        Keep the language simple, warm, and encouraging for the farmer.
        """

        response = model.generate_content(prompt)
        return response.text

    except Exception as e:
        raise RuntimeError(f"Gemini English generation failed: {str(e)}")
