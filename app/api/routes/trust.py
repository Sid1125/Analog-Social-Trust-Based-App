from fastapi import APIRouter

from app.schemas.trust import TrustResponse

router = APIRouter()


@router.get("/me", response_model=TrustResponse)
def get_my_trust() -> TrustResponse:
    return TrustResponse(
        user_id="demo-user",
        completed_meetup_count=5,
        completed_skill_swap_count=1,
        account_age_days=21,
        verified=True,
    )


@router.get("/{user_id}", response_model=TrustResponse)
def get_user_trust(user_id: str) -> TrustResponse:
    return TrustResponse(
        user_id=user_id,
        completed_meetup_count=9,
        completed_skill_swap_count=3,
        account_age_days=54,
        verified=True,
    )
