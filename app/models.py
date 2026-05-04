from sqlalchemy import Column, Integer, Float, String, DateTime
from datetime import datetime, timezone

from app.database import Base


class UserRecord(Base):
    __tablename__ = "user_records"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    age = Column(Integer, nullable=False)
    gender = Column(String, nullable=False)
    weight_kg = Column(Float, nullable=False)
    height_cm = Column(Float, nullable=False)
    activity_level = Column(String, nullable=False)
    blood_sugar = Column(Float, nullable=True)
    blood_group = Column(String, nullable=True)
    blood_pressure_systolic = Column(Integer, nullable=True)
    blood_pressure_diastolic = Column(Integer, nullable=True)
    genotype = Column(String, nullable=True)
    current_medications = Column(String, nullable=True)
    medical_conditions = Column(String, nullable=True)
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc))
    updated_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc))
