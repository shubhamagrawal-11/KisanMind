from fastapi import APIRouter, UploadFile, File, Form, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.core.config import get_settings
from app.models.analysis import Analysis
from app.models.farmer import Farmer
from app.services import gemini_service, groq_service
from app.services.weather_service import get_weather, get_weather_advice
from app.services.location_service import get_location
from app.services.market_service import get_market_price
from app.utils.file_handler import save_upload
from typing import Optional

router = APIRouter(prefix="/analysis", tags=["Analysis"])
settings = get_settings()


@router.post("/analyze")
async def analyze_crop(
    image: UploadFile = File(...),
    village: str = Form(...),
    farmer_name: str = Form(default="किसान"),
    phone: str = Form(default=""),
    db: Session = Depends(get_db)
):
    """
    Full pipeline:
    Image → Disease Detection → Location → Weather → Market → Hindi Recommendation
    """
    image_path = None
    try:

        image_path = await save_upload(image)



        roboflow_ready = bool(settings.roboflow_project)
        disease_data = None

        if roboflow_ready:
            try:
                from app.services.roboflow_service import detect_disease_roboflow
                disease_data = await detect_disease_roboflow(image_path)
            except Exception:
                disease_data = None

        if not disease_data:
            try:
                disease_data = await gemini_service.detect_disease(image_path)
            except Exception:
                try:
                    disease_data = await groq_service.detect_disease_groq("crop image uploaded by farmer")
                except Exception:
                    disease_data = {
                        "crop_name": "Unknown",
                        "disease_name": "Detection Failed",
                        "confidence_score": 0.0,
                        "symptoms": "N/A",
                        "treatment": "N/A",
                        "dosage": "N/A",
                        "prevention": "N/A",
                        "estimated_cost": "N/A"
                    }


        location_data = await get_location(village)


        weather_data = await get_weather(
            location_data["latitude"],
            location_data["longitude"]
        )
        weather_advice = get_weather_advice(weather_data)


        market_data = await get_market_price(
            disease_data.get("crop_name", "wheat"),
            location_data.get("district", "Jaipur")
        )


        context = {
            **disease_data,
            "village": village,
            "district": location_data.get("district"),
            "temperature": weather_data.get("temperature"),
            "humidity": weather_data.get("humidity"),
            "rainfall": weather_data.get("rainfall"),
            "weather_advice": weather_advice,
            "mandi_name": market_data.get("mandi_name"),
            "market_price": f"{market_data.get('price')} {market_data.get('unit')}"
        }


        try:
            hindi_rec = await groq_service.generate_hindi_recommendation_groq(context)
        except Exception:
            try:
                hindi_rec = await gemini_service.generate_hindi_recommendation(context)
            except Exception:
                hindi_rec = "AI सलाह उपलब्ध नहीं है। कृपया बाद में पुनः प्रयास करें।"

        try:
            english_rec = await groq_service.generate_english_recommendation_groq(context)
        except Exception:
            try:
                english_rec = await gemini_service.generate_english_recommendation(context)
            except Exception:
                english_rec = "AI advice is not available at the moment. Please try again later."


        farmer = db.query(Farmer).filter(Farmer.phone == phone).first() if phone else None
        if not farmer:
            farmer = Farmer(name=farmer_name, village=village, phone=phone or None)
            db.add(farmer)
            db.flush()

        analysis = Analysis(
            farmer_id=farmer.id,
            image_path=image_path,
            crop_name=disease_data.get("crop_name"),
            crop_name_en=disease_data.get("crop_name_en"),
            crop_name_hi=disease_data.get("crop_name_hi"),
            disease_name=disease_data.get("disease_name"),
            disease_name_en=disease_data.get("disease_name_en"),
            disease_name_hi=disease_data.get("disease_name_hi"),
            confidence_score=disease_data.get("confidence_score"),
            symptoms=disease_data.get("symptoms"),
            symptoms_en=disease_data.get("symptoms_en"),
            symptoms_hi=disease_data.get("symptoms_hi"),
            treatment=disease_data.get("treatment"),
            treatment_en=disease_data.get("treatment_en"),
            treatment_hi=disease_data.get("treatment_hi"),
            dosage=disease_data.get("dosage"),
            dosage_en=disease_data.get("dosage_en"),
            dosage_hi=disease_data.get("dosage_hi"),
            prevention=disease_data.get("prevention"),
            prevention_en=disease_data.get("prevention_en"),
            prevention_hi=disease_data.get("prevention_hi"),
            estimated_cost=disease_data.get("estimated_cost"),
            estimated_cost_en=disease_data.get("estimated_cost_en"),
            estimated_cost_hi=disease_data.get("estimated_cost_hi"),
            village=village,
            district=location_data.get("district"),
            latitude=location_data.get("latitude"),
            longitude=location_data.get("longitude"),
            temperature=weather_data.get("temperature"),
            humidity=weather_data.get("humidity"),
            rainfall=weather_data.get("rainfall"),
            weather_advice=weather_advice,
            market_price=market_data.get("price"),
            mandi_name=market_data.get("mandi_name"),
            hindi_recommendation=hindi_rec,
            english_recommendation=english_rec
        )
        db.add(analysis)
        db.commit()
        db.refresh(analysis)


        return {
            "success": True,
            "analysis_id": analysis.id,
            "disease": {
                "crop_name": disease_data.get("crop_name"),
                "crop_name_en": disease_data.get("crop_name_en"),
                "crop_name_hi": disease_data.get("crop_name_hi"),
                "disease_name": disease_data.get("disease_name"),
                "disease_name_en": disease_data.get("disease_name_en"),
                "disease_name_hi": disease_data.get("disease_name_hi"),
                "confidence_score": disease_data.get("confidence_score"),
                "symptoms": disease_data.get("symptoms"),
                "symptoms_en": disease_data.get("symptoms_en"),
                "symptoms_hi": disease_data.get("symptoms_hi"),
                "treatment": disease_data.get("treatment"),
                "treatment_en": disease_data.get("treatment_en"),
                "treatment_hi": disease_data.get("treatment_hi"),
                "dosage": disease_data.get("dosage"),
                "dosage_en": disease_data.get("dosage_en"),
                "dosage_hi": disease_data.get("dosage_hi"),
                "prevention": disease_data.get("prevention"),
                "prevention_en": disease_data.get("prevention_en"),
                "prevention_hi": disease_data.get("prevention_hi"),
                "estimated_cost": disease_data.get("estimated_cost"),
                "estimated_cost_en": disease_data.get("estimated_cost_en"),
                "estimated_cost_hi": disease_data.get("estimated_cost_hi"),
            },
            "location": {
                "village": village,
                "district": location_data.get("district"),
                "latitude": location_data.get("latitude"),
                "longitude": location_data.get("longitude"),
            },
            "weather": {
                "temperature": weather_data.get("temperature"),
                "humidity": weather_data.get("humidity"),
                "rainfall": weather_data.get("rainfall"),
                "advice": weather_advice,
                "forecast": weather_data.get("forecast_3day")
            },
            "market": {
                "crop": market_data.get("crop"),
                "price": market_data.get("price"),
                "unit": market_data.get("unit"),
                "mandi_name": market_data.get("mandi_name"),
                "date": market_data.get("date")
            },
            "hindi_recommendation": hindi_rec,
            "english_recommendation": english_rec
        }

    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
