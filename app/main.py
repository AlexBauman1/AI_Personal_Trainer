from fastapi import FastAPI
from app.routes import users, workouts, nutrition

app = FastAPI(title="AI Personal Trainer")

app.include_router(users.router, prefix="/users", tags=["Users"])
app.include_router(workouts.router, prefix="/workouts", tags=["Workouts"])
app.include_router(nutrition.router, prefix="/nutrition", tags=["Nutrition"])

@app.get("/")
def root():
    return {"message": "Welcome to AI Personal Trainer API"}
