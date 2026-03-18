from datetime import UTC, datetime

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models.trust import TrustStats
from app.models.user import User, VerificationRecord
from app.schemas.trust import TrustResponse

router = APIRouter()


def _build_trust_response(user: User, stats: TrustStats | None, verified: bool) -> TrustResponse:
    created_at = user.created_at
    if created_at.tzinfo is None:
        created_at = created_at.replace(tzinfo=UTC)

    return TrustResponse(
        user_id=user.id,
        completed_meetup_count=stats.completed_meetup_count if stats else 0,
        completed_skill_swap_count=stats.completed_skill_swap_count if stats else 0,
        account_age_days=max((datetime.now(UTC) - created_at).days, 0),
        verified=verified,
    )


@router.get("/me", response_model=TrustResponse)
def get_my_trust(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> TrustResponse:
    stats = db.get(TrustStats, current_user.id)
    verified = db.query(VerificationRecord).filter(
        VerificationRecord.user_id == current_user.id,
        VerificationRecord.verification_status == "verified",
    ).first() is not None
    return _build_trust_response(current_user, stats, verified)


@router.get("/{user_id}", response_model=TrustResponse)
def get_user_trust(user_id: str, db: Session = Depends(get_db)) -> TrustResponse:
    user = db.get(User, user_id)
    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found.")

    stats = db.get(TrustStats, user_id)
    verified = db.query(VerificationRecord).filter(
        VerificationRecord.user_id == user_id,
        VerificationRecord.verification_status == "verified",
    ).first() is not None
    return _build_trust_response(user, stats, verified)
