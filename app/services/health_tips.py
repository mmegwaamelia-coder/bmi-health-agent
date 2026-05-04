from typing import Optional


def get_personalized_tips(bmi_data: dict, age: int, gender: str,
                          activity_level: str, blood_sugar: Optional[float],
                          bp_systolic: Optional[int], bp_diastolic: Optional[int],
                          genotype: Optional[str], medical_conditions: Optional[str],
                          current_medications: Optional[str]) -> list:
    tips = []
    bmi = bmi_data["bmi"]
    category = bmi_data["category"]

    # BMI-based tips
    if bmi < 18.5:
        tips.append({
            "category": "Weight Management",
            "tip": "Gradually increase calorie intake with nutrient-dense foods. Add healthy fats like groundnuts, avocado, and palm oil to meals.",
            "priority": "high"
        })
        tips.append({
            "category": "Strength Building",
            "tip": "Incorporate resistance exercises 3x per week to build lean muscle mass alongside increased nutrition.",
            "priority": "medium"
        })
    elif bmi >= 25 and bmi < 30:
        tips.append({
            "category": "Weight Management",
            "tip": "Reduce portion sizes gradually. Swap garri/eba for lighter alternatives like wheat fufu or oat swallow 2-3 times per week.",
            "priority": "high"
        })
        tips.append({
            "category": "Physical Activity",
            "tip": "Aim for 150 minutes of moderate activity weekly. Morning walks, cycling, or dancing are effective and sustainable.",
            "priority": "high"
        })
    elif bmi >= 30:
        tips.append({
            "category": "Weight Management",
            "tip": "Work with a healthcare provider to set realistic weight loss goals (0.5-1kg per week). Focus on sustainable changes, not crash diets.",
            "priority": "high"
        })
        tips.append({
            "category": "Physical Activity",
            "tip": "Start with low-impact exercises: swimming, brisk walking, or stationary cycling. 30 minutes daily, building up gradually.",
            "priority": "high"
        })

    # Blood sugar tips
    if blood_sugar is not None:
        if blood_sugar >= 126:
            tips.append({
                "category": "Blood Sugar Control",
                "tip": "Monitor blood sugar regularly. Eat at consistent times daily. Choose low-GI foods: beans, lentils, unripe plantain over ripe plantain.",
                "priority": "high"
            })
            tips.append({
                "category": "Blood Sugar Control",
                "tip": "Reduce intake of white rice, white bread, and sugary drinks. Swap soft drinks for zobo (hibiscus) without added sugar.",
                "priority": "high"
            })
        elif blood_sugar >= 100:
            tips.append({
                "category": "Pre-diabetes Prevention",
                "tip": "You can reverse pre-diabetes with lifestyle changes. Prioritize fiber-rich meals and 30 minutes of daily activity.",
                "priority": "high"
            })

    # Blood pressure tips
    if bp_systolic is not None and bp_diastolic is not None:
        if bp_systolic >= 130 or bp_diastolic >= 80:
            tips.append({
                "category": "Blood Pressure",
                "tip": "Reduce salt and seasoning cube usage. Use natural spices (locust beans/dawadawa, ginger, garlic) for flavor instead.",
                "priority": "high"
            })
            tips.append({
                "category": "Blood Pressure",
                "tip": "Eat more potassium-rich foods: plantains, sweet potatoes, beans, and leafy vegetables. Limit alcohol and processed meats.",
                "priority": "medium"
            })
        if bp_systolic < 90 or bp_diastolic < 60:
            tips.append({
                "category": "Blood Pressure",
                "tip": "Increase fluid and salt intake slightly. Eat smaller, more frequent meals. Rise slowly from sitting or lying positions.",
                "priority": "medium"
            })

    # Genotype-specific tips
    if genotype:
        gt = genotype.upper()
        if gt == "SS":
            tips.append({
                "category": "Sickle Cell Management",
                "tip": "Drink at least 3-4 liters of water daily. Avoid extreme cold, extreme heat, and strenuous exercise without proper hydration.",
                "priority": "high"
            })
            tips.append({
                "category": "Sickle Cell Management",
                "tip": "Take folic acid daily (as prescribed). Eat folate-rich foods: dark green vegetables (ugu, spinach, waterleaf), beans, and liver.",
                "priority": "high"
            })
            tips.append({
                "category": "Sickle Cell Management",
                "tip": "Know your crisis triggers. Keep a log of what precedes pain episodes (stress, dehydration, cold) to prevent future ones.",
                "priority": "medium"
            })
        elif gt == "SC":
            tips.append({
                "category": "Hemoglobin SC",
                "tip": "Stay hydrated and avoid high altitudes. Schedule regular eye exams as SC can affect retinal blood vessels.",
                "priority": "medium"
            })
        elif gt == "AS":
            tips.append({
                "category": "Sickle Cell Trait",
                "tip": "Generally no health impact, but stay hydrated during intense exercise. Important to know for family planning purposes.",
                "priority": "low"
            })

    # Activity level tips
    if activity_level == "sedentary":
        tips.append({
            "category": "Physical Activity",
            "tip": "Start moving more — even 10-minute walks after meals improve insulin sensitivity and digestion significantly.",
            "priority": "medium"
        })
    elif activity_level == "very_active":
        tips.append({
            "category": "Recovery",
            "tip": "Ensure adequate protein intake for muscle recovery. Include rest days. Hydrate well before, during, and after exercise.",
            "priority": "medium"
        })

    # Age and gender tips
    if gender.lower() == "female" and age >= 40:
        tips.append({
            "category": "Women's Health",
            "tip": "Prioritize calcium and vitamin D intake for bone health. Include crayfish, sardines (with bones), and sun exposure.",
            "priority": "medium"
        })
    if age >= 50:
        tips.append({
            "category": "Preventive Care",
            "tip": "Schedule annual health screenings: blood pressure, blood sugar, cholesterol, and cancer screenings as appropriate.",
            "priority": "medium"
        })

    # Medication interactions
    if current_medications:
        meds_lower = current_medications.lower()
        if "metformin" in meds_lower:
            tips.append({
                "category": "Medication",
                "tip": "Take metformin with meals to reduce stomach upset. Avoid excessive alcohol. Monitor vitamin B12 levels annually.",
                "priority": "medium"
            })
        if "amlodipine" in meds_lower or "lisinopril" in meds_lower:
            tips.append({
                "category": "Medication",
                "tip": "Take blood pressure medication at the same time daily. Avoid grapefruit. Monitor for dizziness when standing.",
                "priority": "medium"
            })
        if "hydroxyurea" in meds_lower:
            tips.append({
                "category": "Medication",
                "tip": "Stay consistent with hydroxyurea dosing. Get regular blood counts as scheduled. Report any unusual bleeding or bruising.",
                "priority": "high"
            })

    # General wellness
    tips.append({
        "category": "Hydration",
        "tip": "Drink at least 2-3 liters of water daily. In hot weather or during physical activity, increase to 3-4 liters.",
        "priority": "medium"
    })
    tips.append({
        "category": "Sleep",
        "tip": "Aim for 7-8 hours of quality sleep. Maintain a consistent sleep schedule. Avoid heavy meals and screens close to bedtime.",
        "priority": "low"
    })

    return tips
