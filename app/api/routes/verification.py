from datetime import UTC, datetime

from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models.user import User, VerificationRecord
from app.schemas.verification import VerificationStartResponse, VerificationStatusResponse

router = APIRouter()


@router.post("/start", response_model=VerificationStartResponse)
def start_verification(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> VerificationStartResponse:
    record = db.scalar(
        select(VerificationRecord).where(VerificationRecord.user_id == current_user.id)
    )
    if record is None:
        record = VerificationRecord(
            user_id=current_user.id,
            verification_status="verified",
            verified_at=datetime.now(UTC),
        )
        db.add(record)
        db.commit()
        db.refresh(record)

    return VerificationStartResponse(
        verification_id=record.id,
        status=record.verification_status,
    )


@router.get("/me", response_model=VerificationStatusResponse)
def get_my_verification(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> VerificationStatusResponse:
    record = db.scalar(
        select(VerificationRecord).where(VerificationRecord.user_id == current_user.id)
    )
    return VerificationStatusResponse(
        user_id=current_user.id,
        status=record.verification_status if record else "pending",
    )
