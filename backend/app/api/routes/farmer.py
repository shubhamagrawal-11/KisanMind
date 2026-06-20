from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.farmer import Farmer
from app.models.analysis import Analysis

router = APIRouter(prefix="/farmer", tags=["Farmer"])


@router.get("/history/{phone}")
async def get_farmer_history(phone: str, db: Session = Depends(get_db)):
    """Get all analyses for a farmer by phone number."""
    farmer = db.query(Farmer).filter(Farmer.phone == phone).first()
    if not farmer:
        raise HTTPException(status_code=404, detail="Farmer not found")

    analyses = (
        db.query(Analysis)
        .filter(Analysis.farmer_id == farmer.id)
        .order_by(Analysis.created_at.desc())
        .all()
    )

    return {
        "farmer": {
            "id": farmer.id,
            "name": farmer.name,
            "village": farmer.village,
            "phone": farmer.phone,
        },
        "analyses": [
            {
                "id": a.id,
                "crop_name": a.crop_name,
                "crop_name_en": a.crop_name_en,
                "crop_name_hi": a.crop_name_hi,
                "disease_name": a.disease_name,
                "disease_name_en": a.disease_name_en,
                "disease_name_hi": a.disease_name_hi,
                "confidence_score": a.confidence_score,
                "village": a.village,
                "district": a.district,
                "treatment": a.treatment,
                "treatment_en": a.treatment_en,
                "treatment_hi": a.treatment_hi,
                "hindi_recommendation": a.hindi_recommendation,
                "market_price": a.market_price,
                "mandi_name": a.mandi_name,
                "created_at": a.created_at.isoformat() if a.created_at else None
            }
            for a in analyses
        ]
    }


@router.get("/all-analyses")
async def get_all_analyses(skip: int = 0, limit: int = 20, db: Session = Depends(get_db)):
    """Get recent analyses for dashboard overview."""
    analyses = (
        db.query(Analysis)
        .order_by(Analysis.created_at.desc())
        .offset(skip)
        .limit(limit)
        .all()
    )

    return [
        {
            "id": a.id,
            "crop_name": a.crop_name,
            "crop_name_en": a.crop_name_en,
            "crop_name_hi": a.crop_name_hi,
            "disease_name": a.disease_name,
            "disease_name_en": a.disease_name_en,
            "disease_name_hi": a.disease_name_hi,
            "confidence_score": a.confidence_score,
            "village": a.village,
            "district": a.district,
            "market_price": a.market_price,
            "mandi_name": a.mandi_name,
            "created_at": a.created_at.isoformat() if a.created_at else None
        }
        for a in analyses
    ]


@router.get("/analysis/{analysis_id}")
async def get_analysis_detail(analysis_id: int, db: Session = Depends(get_db)):
    """Get full details of a specific analysis."""
    analysis = db.query(Analysis).filter(Analysis.id == analysis_id).first()
    if not analysis:
        raise HTTPException(status_code=404, detail="Analysis not found")

    return {
        "id": analysis.id,
        "crop_name": analysis.crop_name,
        "crop_name_en": analysis.crop_name_en,
        "crop_name_hi": analysis.crop_name_hi,
        "disease_name": analysis.disease_name,
        "disease_name_en": analysis.disease_name_en,
        "disease_name_hi": analysis.disease_name_hi,
        "confidence_score": analysis.confidence_score,
        "symptoms": analysis.symptoms,
        "symptoms_en": analysis.symptoms_en,
        "symptoms_hi": analysis.symptoms_hi,
        "treatment": analysis.treatment,
        "treatment_en": analysis.treatment_en,
        "treatment_hi": analysis.treatment_hi,
        "dosage": analysis.dosage,
        "dosage_en": analysis.dosage_en,
        "dosage_hi": analysis.dosage_hi,
        "prevention": analysis.prevention,
        "prevention_en": analysis.prevention_en,
        "prevention_hi": analysis.prevention_hi,
        "estimated_cost": analysis.estimated_cost,
        "estimated_cost_en": analysis.estimated_cost_en,
        "estimated_cost_hi": analysis.estimated_cost_hi,
        "village": analysis.village,
        "district": analysis.district,
        "temperature": analysis.temperature,
        "humidity": analysis.humidity,
        "rainfall": analysis.rainfall,
        "weather_advice": analysis.weather_advice,
        "market_price": analysis.market_price,
        "mandi_name": analysis.mandi_name,
        "hindi_recommendation": analysis.hindi_recommendation,
        "english_recommendation": analysis.english_recommendation,
        "created_at": analysis.created_at.isoformat() if analysis.created_at else None
    }
