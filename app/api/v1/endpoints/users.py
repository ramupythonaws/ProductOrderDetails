# User endpoints

# app/api/v1/endpoints/users.py

from fastapi import APIRouter, Depends
from app.auth.auth_handler import get_current_user
from app.schemas.user import UserRead
from app.db.models import Users

router = APIRouter(prefix="/users", tags=["Users"])


@router.get("/me", response_model=UserRead)
def get_my_profile(current_user: Users = Depends(get_current_user)):
    return current_user
