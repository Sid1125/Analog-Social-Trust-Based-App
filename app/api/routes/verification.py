from fastapi import APIRouter

from app.schemas.verification import VerificationStartResponse, VerificationStatusResponse

router = APIRouter()


@router.post("/start", response_model=VerificationStartResponse)
def start_verification() -> VerificationStartResponse:
    return VerificationStartResponse(
        verification_id="verification-demo",
        status="pending",
    )


@router.get("/me", response_model=VerificationStatusResponse)
def get_my_verification() -> VerificationStatusResponse:
    return VerificationStatusResponse(
        user_id="demo-user",
        status="verified",
    )
