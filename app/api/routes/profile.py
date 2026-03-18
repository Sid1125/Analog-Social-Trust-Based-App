from fastapi import APIRouter

from app.schemas.profile import ProfileResponse, ProfileUpsertRequest

router = APIRouter()


@router.get("/me", response_model=ProfileResponse)
def get_my_profile() -> ProfileResponse:
    return ProfileResponse(
        user_id="demo-user",
        first_name="Aman",
        age_range="22-25",
        bio="Looking for coffee chats and study sessions nearby.",
        profile_photo_url=None,
        interests=["coffee", "python", "startups"],
        skills_offered=["python"],
        skills_wanted=["guitar"],
    )


@router.put("/me", response_model=ProfileResponse)
def upsert_my_profile(payload: ProfileUpsertRequest) -> ProfileResponse:
    return ProfileResponse(user_id="demo-user", **payload.model_dump())
