from typing import Optional


def calculate_bmi(weight_kg: float, height_cm: float) -> dict:
    height_m = height_cm / 100
    bmi = weight_kg / (height_m ** 2)
    bmi = round(bmi, 1)

    if bmi < 18.5:
        category = "Underweight"
    elif bmi < 25:
        category = "Normal weight"
    elif bmi < 30:
        category = "Overweight"
    elif bmi < 35:
        category = "Obese (Class I)"
    elif bmi < 40:
        category = "Obese (Class II)"
    else:
        category = "Obese (Class III)"

    return {"bmi": bmi, "category": category}


def get_health_risks(bmi_data: dict, blood_sugar: Optional[float],
                     bp_systolic: Optional[int], bp_diastolic: Optional[int],
                     genotype: Optional[str], age: int, gender: str) -> list:
    risks = []
    bmi = bmi_data["bmi"]
    category = bmi_data["category"]

    if bmi < 18.5:
        risks.append({
            "risk": "Nutritional deficiency",
            "severity": "moderate",
            "detail": "Being underweight increases risk of weakened immunity, osteoporosis, and fatigue."
        })
    elif bmi >= 25 and bmi < 30:
        risks.append({
            "risk": "Cardiovascular strain",
            "severity": "moderate",
            "detail": "Overweight increases risk of hypertension, type 2 diabetes, and joint problems."
        })
    elif bmi >= 30:
        risks.append({
            "risk": "Obesity-related complications",
            "severity": "high",
            "detail": "Obesity significantly raises risk of heart disease, stroke, type 2 diabetes, and certain cancers."
        })

    if blood_sugar is not None:
        if blood_sugar < 70:
            risks.append({
                "risk": "Hypoglycemia",
                "severity": "moderate",
                "detail": f"Fasting blood sugar of {blood_sugar} mg/dL is below normal. Risk of dizziness, confusion, and fainting."
            })
        elif blood_sugar >= 100 and blood_sugar < 126:
            risks.append({
                "risk": "Pre-diabetes",
                "severity": "moderate",
                "detail": f"Fasting blood sugar of {blood_sugar} mg/dL indicates pre-diabetes. Lifestyle changes can prevent progression."
            })
        elif blood_sugar >= 126:
            risks.append({
                "risk": "Diabetes indicator",
                "severity": "high",
                "detail": f"Fasting blood sugar of {blood_sugar} mg/dL suggests diabetes. Medical consultation strongly recommended."
            })

    if bp_systolic is not None and bp_diastolic is not None:
        if bp_systolic >= 180 or bp_diastolic >= 120:
            risks.append({
                "risk": "Hypertensive crisis",
                "severity": "critical",
                "detail": f"BP {bp_systolic}/{bp_diastolic} mmHg is dangerously high. Seek immediate medical attention."
            })
        elif bp_systolic >= 140 or bp_diastolic >= 90:
            risks.append({
                "risk": "Hypertension (Stage 2)",
                "severity": "high",
                "detail": f"BP {bp_systolic}/{bp_diastolic} mmHg. High risk of heart attack, stroke, and kidney damage."
            })
        elif bp_systolic >= 130 or bp_diastolic >= 80:
            risks.append({
                "risk": "Hypertension (Stage 1)",
                "severity": "moderate",
                "detail": f"BP {bp_systolic}/{bp_diastolic} mmHg. Monitor closely and consider lifestyle changes."
            })
        elif bp_systolic < 90 or bp_diastolic < 60:
            risks.append({
                "risk": "Low blood pressure",
                "severity": "moderate",
                "detail": f"BP {bp_systolic}/{bp_diastolic} mmHg. May cause dizziness and fainting. Ensure adequate hydration."
            })

    if genotype:
        genotype_upper = genotype.upper()
        if genotype_upper == "SS":
            risks.append({
                "risk": "Sickle Cell Disease",
                "severity": "high",
                "detail": "SS genotype means sickle cell disease. Requires ongoing medical management, pain crisis prevention, and adequate hydration."
            })
        elif genotype_upper == "AS":
            risks.append({
                "risk": "Sickle Cell Trait",
                "severity": "low",
                "detail": "AS genotype (carrier). Generally healthy but important for family planning. Avoid extreme dehydration and high altitudes."
            })
        elif genotype_upper == "SC":
            risks.append({
                "risk": "Hemoglobin SC Disease",
                "severity": "moderate",
                "detail": "SC genotype can cause mild to moderate sickle cell symptoms. Regular checkups recommended."
            })

    if age >= 45 and gender.lower() == "male":
        risks.append({
            "risk": "Age-related cardiovascular risk",
            "severity": "moderate",
            "detail": "Men over 45 have elevated risk of heart disease. Regular screening recommended."
        })
    elif age >= 55 and gender.lower() == "female":
        risks.append({
            "risk": "Post-menopausal health risks",
            "severity": "moderate",
            "detail": "Women over 55 face increased risk of osteoporosis and cardiovascular disease."
        })

    if not risks:
        risks.append({
            "risk": "No significant risks detected",
            "severity": "low",
            "detail": "Your indicators look healthy. Continue maintaining a balanced lifestyle."
        })

    return risks
