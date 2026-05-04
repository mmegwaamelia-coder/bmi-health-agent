from typing import Optional


NIGERIAN_MEALS = {
    "yoruba": {
        "breakfast": [
            {"name": "Ogi (pap) with akara", "calories": 350, "notes": "High protein from beans, easily digestible"},
            {"name": "Yam and egg sauce", "calories": 450, "notes": "Good carbs and protein combination"},
            {"name": "Moinmoin with custard", "calories": 380, "notes": "Protein-rich, low fat"},
        ],
        "lunch": [
            {"name": "Amala with ewedu and gbegiri", "calories": 550, "notes": "Rich in fiber, moderate carbs"},
            {"name": "Ofada rice with ayamase sauce", "calories": 600, "notes": "Whole grain rice, protein from assorted meat"},
            {"name": "Iyan (pounded yam) with egusi soup", "calories": 650, "notes": "High energy, rich in healthy fats from melon seeds"},
        ],
        "dinner": [
            {"name": "Eko with vegetable soup", "calories": 400, "notes": "Light, fiber-rich evening meal"},
            {"name": "Bean porridge (ewa riro)", "calories": 420, "notes": "High protein and fiber, keeps you full"},
            {"name": "Plantain with fish stew", "calories": 450, "notes": "Potassium-rich, lean protein"},
        ],
    },
    "igbo": {
        "breakfast": [
            {"name": "Abacha (African salad)", "calories": 380, "notes": "Balanced meal with healthy fats from palm oil"},
            {"name": "Okpa (bambara nut pudding)", "calories": 320, "notes": "High protein, low glycemic index"},
            {"name": "Yam porridge (ji mmiri oku)", "calories": 420, "notes": "Energy-dense, good for active mornings"},
        ],
        "lunch": [
            {"name": "Oha soup with fufu", "calories": 580, "notes": "Rich in vitamins from oha leaves, protein from meat"},
            {"name": "Jollof rice with grilled chicken", "calories": 550, "notes": "Balanced macros, lycopene from tomatoes"},
            {"name": "Bitter leaf soup with garri", "calories": 500, "notes": "Medicinal properties, aids digestion"},
        ],
        "dinner": [
            {"name": "Ukwa (breadfruit porridge)", "calories": 400, "notes": "High fiber, promotes satiety"},
            {"name": "Garden egg sauce with boiled yam", "calories": 380, "notes": "Low calorie, rich in antioxidants"},
            {"name": "Nsala soup (white soup) with wheat fufu", "calories": 450, "notes": "Light soup, easy to digest"},
        ],
    },
    "hausa": {
        "breakfast": [
            {"name": "Kosai (bean cakes) with koko", "calories": 370, "notes": "Protein-rich with warming porridge"},
            {"name": "Masa (rice cakes) with honey", "calories": 340, "notes": "Light and energizing"},
            {"name": "Danwake with pepper sauce", "calories": 400, "notes": "Bean flour dumplings, high protein"},
        ],
        "lunch": [
            {"name": "Tuwo shinkafa with miyan kuka", "calories": 560, "notes": "Baobab leaf soup rich in vitamin C and calcium"},
            {"name": "Tuwo masara with miyan taushe", "calories": 580, "notes": "Pumpkin soup rich in vitamins A and C"},
            {"name": "Dambu nama with jollof rice", "calories": 520, "notes": "Dried shredded meat, high protein"},
        ],
        "dinner": [
            {"name": "Kunu gyada (groundnut drink) with masa", "calories": 380, "notes": "Healthy fats, good evening nutrition"},
            {"name": "Tuwo with miyan yakuwa (sorrel soup)", "calories": 420, "notes": "Iron-rich, aids blood production"},
            {"name": "Suya with vegetable salad", "calories": 400, "notes": "Lean protein with fresh vegetables"},
        ],
    },
    "south_south": {
        "breakfast": [
            {"name": "Native jollof (palm oil rice)", "calories": 450, "notes": "Energy-dense, vitamin E from palm oil"},
            {"name": "Ekpang nkukwo (cocoyam pottage)", "calories": 400, "notes": "Rich in dietary fiber"},
            {"name": "Fried plantain with fresh fish", "calories": 420, "notes": "Potassium and omega-3 fatty acids"},
        ],
        "lunch": [
            {"name": "Afang soup with garri", "calories": 550, "notes": "Highly nutritious, rich in iron and protein"},
            {"name": "Edikaikong with pounded yam", "calories": 600, "notes": "Vegetable-dense, excellent micronutrient profile"},
            {"name": "Fisherman soup with starch", "calories": 520, "notes": "Lean seafood protein, omega-3 rich"},
        ],
        "dinner": [
            {"name": "Pepper soup (goat or fish)", "calories": 350, "notes": "Anti-inflammatory spices, lean protein"},
            {"name": "Unripe plantain porridge", "calories": 380, "notes": "Low glycemic, diabetic-friendly"},
            {"name": "Ikokore (water yam pottage)", "calories": 400, "notes": "Light, easily digestible"},
        ],
    },
}


def get_meal_plan(bmi_category: str, blood_sugar: Optional[float],
                  genotype: Optional[str], activity_level: str,
                  medical_conditions: Optional[str]) -> dict:
    calorie_target = _get_calorie_target(bmi_category, activity_level)
    dietary_notes = _get_dietary_notes(blood_sugar, genotype, medical_conditions)
    restrictions = _get_restrictions(blood_sugar, genotype, medical_conditions)

    meals = _select_meals(calorie_target, restrictions)

    return {
        "daily_calorie_target": calorie_target,
        "dietary_notes": dietary_notes,
        "meals": meals,
    }


def _get_calorie_target(bmi_category: str, activity_level: str) -> str:
    base_ranges = {
        "Underweight": (2200, 2800),
        "Normal weight": (1800, 2400),
        "Overweight": (1500, 2000),
        "Obese (Class I)": (1400, 1800),
        "Obese (Class II)": (1300, 1700),
        "Obese (Class III)": (1200, 1600),
    }

    activity_multipliers = {
        "sedentary": 0.9,
        "lightly_active": 1.0,
        "moderately_active": 1.1,
        "very_active": 1.2,
    }

    base = base_ranges.get(bmi_category, (1800, 2400))
    multiplier = activity_multipliers.get(activity_level, 1.0)

    low = int(base[0] * multiplier)
    high = int(base[1] * multiplier)
    return f"{low}-{high} kcal/day"


def _get_dietary_notes(blood_sugar: Optional[float], genotype: Optional[str],
                       medical_conditions: Optional[str]) -> list:
    notes = []

    if blood_sugar is not None:
        if blood_sugar >= 100:
            notes.append("Limit refined carbohydrates and sugary foods. Favor complex carbs like unripe plantain, beans, and whole grains.")
            notes.append("Space meals evenly throughout the day to maintain stable blood sugar levels.")
        elif blood_sugar < 70:
            notes.append("Eat regular small meals to maintain blood sugar. Include healthy snacks between meals.")

    if genotype:
        gt = genotype.upper()
        if gt in ("SS", "SC"):
            notes.append("Increase fluid intake significantly (3-4 liters daily). Prioritize folate-rich foods like dark leafy vegetables.")
            notes.append("Include iron-rich foods but avoid iron supplements unless prescribed. Zinc-rich foods (beans, nuts) support immunity.")
        elif gt == "AS":
            notes.append("Stay well hydrated. No major dietary restrictions but maintain balanced nutrition.")

    if medical_conditions:
        conditions_lower = medical_conditions.lower()
        if "hypertension" in conditions_lower or "high blood pressure" in conditions_lower:
            notes.append("Reduce salt intake. Avoid processed foods, bouillon cubes, and excessive use of seasoning.")
            notes.append("Increase potassium-rich foods: plantains, beans, sweet potatoes, avocados.")
        if "diabetes" in conditions_lower:
            notes.append("Monitor carbohydrate portions strictly. Choose low-GI Nigerian foods: beans, unripe plantain, garden eggs.")
        if "ulcer" in conditions_lower:
            notes.append("Avoid spicy peppers and acidic foods on an empty stomach. Eat smaller, more frequent meals.")

    if not notes:
        notes.append("No specific dietary restrictions. Maintain a balanced diet with variety across all food groups.")

    return notes


def _get_restrictions(blood_sugar: Optional[float], genotype: Optional[str],
                      medical_conditions: Optional[str]) -> dict:
    restrictions = {"low_sugar": False, "low_salt": False, "high_fluid": False, "high_protein": False}

    if blood_sugar is not None and blood_sugar >= 100:
        restrictions["low_sugar"] = True

    if genotype and genotype.upper() in ("SS", "SC"):
        restrictions["high_fluid"] = True
        restrictions["high_protein"] = True

    if medical_conditions:
        if "hypertension" in medical_conditions.lower():
            restrictions["low_salt"] = True

    return restrictions


def _select_meals(calorie_target: str, restrictions: dict) -> dict:
    import random
    regions = list(NIGERIAN_MEALS.keys())
    selected = {}

    for meal_time in ["breakfast", "lunch", "dinner"]:
        region = random.choice(regions)
        options = NIGERIAN_MEALS[region][meal_time]
        meal = random.choice(options)

        selected[meal_time] = {
            "region": region.replace("_", " ").title(),
            "meal": meal["name"],
            "calories": meal["calories"],
            "notes": meal["notes"],
        }

    if restrictions["low_sugar"]:
        selected["snack"] = {
            "suggestion": "Garden eggs with groundnut, or a handful of tiger nuts",
            "notes": "Low glycemic snacks to stabilize blood sugar between meals"
        }
    elif restrictions["high_protein"]:
        selected["snack"] = {
            "suggestion": "Roasted groundnuts or boiled eggs with fruit",
            "notes": "Protein-rich snacks to support cell repair"
        }
    else:
        selected["snack"] = {
            "suggestion": "Seasonal fruits (pawpaw, watermelon, orange) or roasted corn",
            "notes": "Natural vitamins and fiber"
        }

    return selected
