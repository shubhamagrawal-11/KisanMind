from groq import Groq
from app.core.config import get_settings

settings = get_settings()
client = Groq(api_key=settings.groq_api_key)


async def generate_hindi_recommendation_groq(context: dict) -> str:
    """Backup: Generate Hindi recommendation using Groq when Gemini is unavailable."""
    try:
        prompt = f"""
        You are an expert agricultural advisor. Based on the following data,
        write a helpful farming advice in simple Hindi (Devanagari script).

        Crop Disease: {context.get('disease_name', 'Unknown')}
        Symptoms: {context.get('symptoms', 'N/A')}
        Treatment: {context.get('treatment', 'N/A')}
        Dosage: {context.get('dosage', 'N/A')}
        Prevention: {context.get('prevention', 'N/A')}
        Village: {context.get('village', 'N/A')}, District: {context.get('district', 'N/A')}
        Weather: Temperature {context.get('temperature', 'N/A')}°C,
                 Humidity {context.get('humidity', 'N/A')}%
        Market Price: {context.get('market_price', 'N/A')}

        Write a complete advice covering disease treatment, weather advice,
        market price, and precautions in simple Hindi for a village farmer.
        """

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=1024
        )
        return response.choices[0].message.content

    except Exception as e:
        raise RuntimeError(f"Groq generation failed: {str(e)}")


async def generate_english_recommendation_groq(context: dict) -> str:
    """Backup: Generate English recommendation using Groq when Gemini is unavailable."""
    try:
        prompt = f"""
        You are an expert agricultural advisor. Based on the following data,
        write a helpful farming advice in simple English.

        Crop Disease: {context.get('disease_name', 'Unknown')}
        Symptoms: {context.get('symptoms', 'N/A')}
        Treatment: {context.get('treatment', 'N/A')}
        Dosage: {context.get('dosage', 'N/A')}
        Prevention: {context.get('prevention', 'N/A')}
        Village: {context.get('village', 'N/A')}, District: {context.get('district', 'N/A')}
        Weather: Temperature {context.get('temperature', 'N/A')}°C,
                 Humidity {context.get('humidity', 'N/A')}%
        Market Price: {context.get('market_price', 'N/A')}

        Write a complete advice covering disease treatment, weather advice,
        market price, and precautions in simple English for a farmer.
        """

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=1024
        )
        return response.choices[0].message.content

    except Exception as e:
        raise RuntimeError(f"Groq English generation failed: {str(e)}")


async def detect_disease_groq(image_description: str) -> dict:
    """Backup disease analysis using text description via Groq."""
    try:
        prompt = f"""
        Based on this crop image description: "{image_description}"
        Provide disease analysis as JSON:
        {{
            "crop_name": "crop name in English",
            "crop_name_en": "crop name in English",
            "crop_name_hi": "crop name in Hindi (Devanagari)",
            "disease_name": "disease name or Healthy in English",
            "disease_name_en": "disease name or Healthy in English",
            "disease_name_hi": "disease name or Healthy in Hindi (Devanagari)",
            "confidence_score": 0.80,
            "symptoms": "symptoms in English",
            "symptoms_en": "symptoms in English",
            "symptoms_hi": "symptoms in Hindi (Devanagari)",
            "treatment": "treatment in English",
            "treatment_en": "treatment in English",
            "treatment_hi": "treatment in Hindi (Devanagari)",
            "dosage": "dosage in English",
            "dosage_en": "dosage in English",
            "dosage_hi": "dosage in Hindi (Devanagari)",
            "prevention": "prevention in English",
            "prevention_en": "prevention in English",
            "prevention_hi": "prevention in Hindi (Devanagari)",
            "estimated_cost": "cost in INR in English",
            "estimated_cost_en": "cost in INR in English",
            "estimated_cost_hi": "cost in INR in Hindi (Devanagari)"
        }}
        Return ONLY the JSON.
        """

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=512
        )
        import json
        return json.loads(response.choices[0].message.content)

    except Exception as e:
        raise RuntimeError(f"Groq disease detection failed: {str(e)}")
