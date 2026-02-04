from fastapi import APIRouter
from pydantic import BaseModel
from core_functions.auth_functions import signup_user, login_user
from typing import Optional

router = APIRouter(prefix="/auth", tags=["Auth"])

class RegisterRequest(BaseModel):
    name: str
    email: str
    phone: Optional[str] = None
    password: str

class LoginRequest(BaseModel):
    username_or_email: str
    password: str

@router.post("/signup")
async def signup(data: RegisterRequest):
    return await signup_user(data.name, data.email, data.phone, data.password)

@router.post("/login")
async def login(data: LoginRequest):
    return await login_user(data.username_or_email, data.password)
