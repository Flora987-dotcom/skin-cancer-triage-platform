from fastapi import APIRouter, HTTPException

from app.schemas.auth import LoginRequest, RegisterRequest, TokenResponse
from app.services.auth_service import login_user, register_user


router = APIRouter()


@router.post("/register")
def register(payload: RegisterRequest):
    user = register_user(payload.name, payload.email, payload.password, payload.role)
    return {"message": "User registered", "user": user}


@router.post("/login", response_model=TokenResponse)
def login(payload: LoginRequest):
    token = login_user(payload.email, payload.password)
    if not token:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return token


@router.get("/me")
def me():
    return {"id": 1, "name": "Demo User", "email": "demo@example.com", "role": "patient"}
