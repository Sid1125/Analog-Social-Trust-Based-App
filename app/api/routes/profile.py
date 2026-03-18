from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import delete, select
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models.user import User, UserInterest, UserProfile, UserSkill
from app.schemas.profile import ProfileResponse, ProfileUpsertRequest

router = APIRouter()


@router.get("/me", response_model=ProfileResponse)
def get_my_profile(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> ProfileResponse:
    profile = db.get(UserProfile, current_user.id)
    if profile is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Profile not found.")

    interests = db.scalars(select(UserInterest).where(UserInterest.user_id == current_user.id)).all()
    skills = db.scalars(select(UserSkill).where(UserSkill.user_id == current_user.id)).all()

    return ProfileResponse(
        user_id=current_user.id,
        first_name=profile.first_name,
        age_range=profile.age_range,
        bio=profile.bio,
        profile_photo_url=profile.profile_photo_url,
        interests=[item.interest_name for item in interests],
        skills_offered=[item.skill_name for item in skills if item.skill_type == "offered"],
        skills_wanted=[item.skill_name for item in skills if item.skill_type == "wanted"],
    )


@router.put("/me", response_model=ProfileResponse)
def upsert_my_profile(
    payload: ProfileUpsertRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> ProfileResponse:
    profile = db.get(UserProfile, current_user.id)
    if profile is None:
        profile = UserProfile(user_id=current_user.id)
        db.add(profile)

    profile.first_name = payload.first_name
    profile.age_range = payload.age_range
    profile.bio = payload.bio
    profile.profile_photo_url = payload.profile_photo_url
    profile.account_visibility = "visible"

    db.execute(delete(UserInterest).where(UserInterest.user_id == current_user.id))
    db.execute(delete(UserSkill).where(UserSkill.user_id == current_user.id))

    db.add_all([UserInterest(user_id=current_user.id, interest_name=name) for name in payload.interests])
    db.add_all([UserSkill(user_id=current_user.id, skill_name=name, skill_type="offered") for name in payload.skills_offered])
    db.add_all([UserSkill(user_id=current_user.id, skill_name=name, skill_type="wanted") for name in payload.skills_wanted])

    db.commit()

    return ProfileResponse(user_id=current_user.id, **payload.model_dump())
