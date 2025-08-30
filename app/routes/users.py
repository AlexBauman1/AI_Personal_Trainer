from fastapi import APIRouter

router = APIRouter()

users_db = []

@router.post("/")
def create_user(user: dict):
    user["id"] = len(users_db) + 1
    users_db.append(user)
    return user

@router.get("/")
def list_users():
    return users_db
