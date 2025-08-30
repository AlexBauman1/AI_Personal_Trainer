from fastapi import APIRouter
import random

router = APIRouter()

workouts_db = []

workout_plans = [
    {"name": "Full Body", "exercises": ["Push-ups", "Squats", "Plank"]},
    {"name": "Cardio", "exercises": ["Running", "Jump Rope", "Burpees"]},
    {"name": "Strength", "exercises": ["Deadlift", "Bench Press", "Pull-ups"]}
]

@router.post("/generate")
def generate_workout(user_id: int):
    plan = random.choice(workout_plans)
    workout = {"user_id": user_id, "plan": plan}
    workouts_db.append(workout)
    return workout

@router.get("/")
def list_workouts():
    return workouts_db
