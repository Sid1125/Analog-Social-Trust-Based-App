from datetime import UTC, datetime, timedelta

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models.presence import ActivePresence
from app.models.user import User
from app.schemas.common import MessageResponse
from app.schemas.presence import PresenceResponse, PresenceUpsertRequest

router = APIRouter()


@router.get("/me", response_model=PresenceResponse)
def get_my_presence(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> PresenceResponse:
    presence = db.query(ActivePresence).filter(ActivePresence.user_id == current_user.id).first()
    if presence is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Presence not found.")

    remaining_minutes = max(int((presence.visible_until - datetime.now(UTC)).total_seconds() // 60), 0)
    return PresenceResponse(
        user_id=current_user.id,
        is_active=presence.is_active,
        intent=presence.intent,
        latitude=presence.latitude,
        longitude=presence.longitude,
        visible_minutes=remaining_minutes,
    )


@router.put("/me", response_model=PresenceResponse)
def upsert_my_presence(
    payload: PresenceUpsertRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> PresenceResponse:
    presence = db.query(ActivePresence).filter(ActivePresence.user_id == current_user.id).first()
    if presence is None:
        presence = ActivePresence(user_id=current_user.id)
        db.add(presence)

    presence.is_active = payload.is_active
    presence.intent = payload.intent
    presence.latitude = payload.latitude
    presence.longitude = payload.longitude
    presence.visible_until = datetime.now(UTC) + timedelta(minutes=payload.visible_minutes)

    db.commit()

    return PresenceResponse(user_id=current_user.id, **payload.model_dump())


@router.post("/me/pause", response_model=MessageResponse)
def pause_my_presence(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> MessageResponse:
    presence = db.query(ActivePresence).filter(ActivePresence.user_id == current_user.id).first()
    if presence is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Presence not found.")

    presence.is_active = False
    db.commit()
    return MessageResponse(message="Presence paused.")
