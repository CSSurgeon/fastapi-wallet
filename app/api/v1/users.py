from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.service.models import User
from app.schemas import UserRequest, UserResponse
from app.service.dependency import get_db, get_current_user
from app.service import users as users_service

router = APIRouter()

@router.post("/user", response_model= UserResponse)
def create_user(payload: UserRequest, db: Session = Depends(get_db)):
    return users_service.create_user(db, payload.login)

@router.get("/user/me", response_model=UserResponse)
def get_me(current_user: User = Depends(get_current_user)):
    return UserResponse.model_validate(current_user)
