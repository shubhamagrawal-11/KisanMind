from sqlalchemy import Column, Integer, String, Float, DateTime, Text, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from app.core.database import Base


class Analysis(Base):
    __tablename__ = "analyses"

    id = Column(Integer, primary_key=True, index=True)
    farmer_id = Column(Integer, ForeignKey("farmers.id"), nullable=True)


    image_path = Column(String, nullable=False)
    crop_name = Column(String, nullable=True)
    crop_name_en = Column(String, nullable=True)
    crop_name_hi = Column(String, nullable=True)


    disease_name = Column(String, nullable=True)
    disease_name_en = Column(String, nullable=True)
    disease_name_hi = Column(String, nullable=True)
    confidence_score = Column(Float, nullable=True)
    symptoms = Column(Text, nullable=True)
    symptoms_en = Column(Text, nullable=True)
    symptoms_hi = Column(Text, nullable=True)
    treatment = Column(Text, nullable=True)
    treatment_en = Column(Text, nullable=True)
    treatment_hi = Column(Text, nullable=True)
    dosage = Column(Text, nullable=True)
    dosage_en = Column(Text, nullable=True)
    dosage_hi = Column(Text, nullable=True)
    prevention = Column(Text, nullable=True)
    prevention_en = Column(Text, nullable=True)
    prevention_hi = Column(Text, nullable=True)
    estimated_cost = Column(String, nullable=True)
    estimated_cost_en = Column(String, nullable=True)
    estimated_cost_hi = Column(String, nullable=True)


    village = Column(String, nullable=True)
    district = Column(String, nullable=True)
    latitude = Column(Float, nullable=True)
    longitude = Column(Float, nullable=True)


    temperature = Column(Float, nullable=True)
    humidity = Column(Float, nullable=True)
    rainfall = Column(Float, nullable=True)
    weather_advice = Column(Text, nullable=True)


    market_price = Column(String, nullable=True)
    mandi_name = Column(String, nullable=True)


    hindi_recommendation = Column(Text, nullable=True)
    english_recommendation = Column(Text, nullable=True)

    created_at = Column(DateTime, default=datetime.utcnow)

    farmer = relationship("Farmer", back_populates="analyses")
