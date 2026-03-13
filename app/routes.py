from fastapi import APIRouter
from .schemas import UserCreate
from .ai_generator import generate_plan

router = APIRouter()

@router.post("/generate-plan")

def create_plan(user: UserCreate):

    plan = generate_plan(user)

    return {
        "plan": plan,
        "tip": "Stay hydrated and eat balanced meals."
    }   