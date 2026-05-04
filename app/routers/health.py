from typing import Optional

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel

from app.database import get_db
from app.models import UserRecord
from app.services.bmi import calculate_bmi, get_health_risks
from app.services.meals import get_meal_plan
from app.services.health_tips import get_personalized_tips

router = APIRouter(prefix="/api", tags=["health"])


class UserRecordCreate(BaseModel):
    name: str
    age: int
    gender: str
    weight_kg: float
    height_cm: float
    activity_level: str
    blood_sugar: Optional[float] = None
    blood_group: Optional[str] = None
    blood_pressure_systolic: Optional[int] = None
    blood_pressure_diastolic: Optional[int] = None
    genotype: Optional[str] = None
    current_medications: Optional[str] = None
    medical_conditions: Optional[str] = None


class HealthReport(BaseModel):
    user_id: int
    name: str
    bmi: dict
    health_risks: list[dict]
    meal_plan: dict
    health_tips: list[dict]


@router.post("/records", response_model=dict)
def create_record(record: UserRecordCreate, db: Session = Depends(get_db)):
    db_record = UserRecord(**record.model_dump())
    db.add(db_record)
    db.commit()
    db.refresh(db_record)
    return {"id": db_record.id, "message": "Record created successfully"}


@router.get("/records", response_model=list[dict])
def list_records(db: Session = Depends(get_db)):
    records = db.query(UserRecord).order_by(UserRecord.created_at.desc()).all()
    return [{"id": r.id, "name": r.name, "created_at": str(r.created_at)} for r in records]


@router.get("/records/{record_id}")
def get_record(record_id: int, db: Session = Depends(get_db)):
    record = db.query(UserRecord).filter(UserRecord.id == record_id).first()
    if not record:
        raise HTTPException(status_code=404, detail="Record not found")
    return record


@router.get("/report/{record_id}", response_model=HealthReport)
def get_health_report(record_id: int, db: Session = Depends(get_db)):
    record = db.query(UserRecord).filter(UserRecord.id == record_id).first()
    if not record:
        raise HTTPException(status_code=404, detail="Record not found")

    bmi_data = calculate_bmi(record.weight_kg, record.height_cm)

    health_risks = get_health_risks(
        bmi_data, record.blood_sugar,
        record.blood_pressure_systolic, record.blood_pressure_diastolic,
        record.genotype, record.age, record.gender
    )

    meal_plan = get_meal_plan(
        bmi_data["category"], record.blood_sugar,
        record.genotype, record.activity_level,
        record.medical_conditions
    )

    health_tips = get_personalized_tips(
        bmi_data, record.age, record.gender,
        record.activity_level, record.blood_sugar,
        record.blood_pressure_systolic, record.blood_pressure_diastolic,
        record.genotype, record.medical_conditions,
        record.current_medications
    )

    return HealthReport(
        user_id=record.id,
        name=record.name,
        bmi=bmi_data,
        health_risks=health_risks,
        meal_plan=meal_plan,
        health_tips=health_tips,
    )


@router.delete("/records/{record_id}")
def delete_record(record_id: int, db: Session = Depends(get_db)):
    record = db.query(UserRecord).filter(UserRecord.id == record_id).first()
    if not record:
        raise HTTPException(status_code=404, detail="Record not found")
    db.delete(record)
    db.commit()
    return {"message": "Record deleted successfully"}
