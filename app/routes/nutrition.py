from fastapi import APIRouter
import random

router = APIRouter()

nutrition_db = []

meal_plans = [
    {"name": "High Protein", "meals": ["Chicken Breast", "Eggs", "Greek Yogurt"]},
    {"name": "Low Carb", "meals": ["Salmon", "Avocado", "Spinach"]},
    {"name": "Balanced", "meals": ["Rice", "Chicken", "Broccoli"]}
]

@router.post("/generate")
def generate_meal(user_id: int):
    plan = random.choice(meal_plans)
    meal = {"user_id": user_id, "plan": plan}
    nutrition_db.append(meal)
    return meal

@router.get("/")
def list_meals():
    return nutrition_db
