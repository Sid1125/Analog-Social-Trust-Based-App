from uuid import uuid4

from fastapi import APIRouter

from app.schemas.auth import AuthResponse, LoginRequest, RegisterRequest
from app.schemas.common import MessageResponse

router = APIRouter()


@router.post("/register", response_model=AuthResponse)
def register(payload: RegisterRequest) -> AuthResponse:
    return AuthResponse(
        user_id=str(uuid4()),
        email=payload.email,
        access_token=f"dev-token-{uuid4()}",
    )


@router.post("/login", response_model=AuthResponse)
def login(payload: LoginRequest) -> AuthResponse:
    return AuthResponse(
        user_id=str(uuid4()),
        email=payload.email,
        access_token=f"dev-token-{uuid4()}",
    )


@router.post("/logout", response_model=MessageResponse)
def logout() -> MessageResponse:
    return MessageResponse(message="Logged out successfully.")
