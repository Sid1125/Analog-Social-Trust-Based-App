from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import or_, select
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models.meetup import MeetupConfirmation, MeetupRequest
from app.models.trust import TrustStats
from app.models.user import User
from app.schemas.common import MessageResponse
from app.schemas.meetups import MeetupCreateRequest, MeetupResponse

router = APIRouter()


def _serialize_meetup(meetup: MeetupRequest) -> MeetupResponse:
    return MeetupResponse(
        meetup_id=meetup.id,
        requester_user_id=meetup.requester_user_id,
        recipient_user_id=meetup.recipient_user_id,
        intent=meetup.intent,
        status=meetup.status,
        message=meetup.message,
        time_preference=meetup.time_preference,
        suggested_place_name=meetup.suggested_place_name,
    )


def _get_accessible_meetup(db: Session, meetup_id: str, user_id: str) -> MeetupRequest:
    meetup = db.get(MeetupRequest, meetup_id)
    if meetup is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Meetup not found.")
    if user_id not in {meetup.requester_user_id, meetup.recipient_user_id}:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not allowed to access this meetup.")
    return meetup


@router.get("", response_model=list[MeetupResponse])
def list_meetups(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> list[MeetupResponse]:
    meetups = db.scalars(
        select(MeetupRequest).where(
            or_(
                MeetupRequest.requester_user_id == current_user.id,
                MeetupRequest.recipient_user_id == current_user.id,
            )
        )
    ).all()
    return [_serialize_meetup(meetup) for meetup in meetups]


@router.post("", response_model=MeetupResponse, status_code=status.HTTP_201_CREATED)
def create_meetup(
    payload: MeetupCreateRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> MeetupResponse:
    if payload.recipient_user_id == current_user.id:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Cannot create a meetup with yourself.")

    recipient = db.get(User, payload.recipient_user_id)
    if recipient is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Recipient not found.")

    meetup = MeetupRequest(
        requester_user_id=current_user.id,
        recipient_user_id=payload.recipient_user_id,
        intent=payload.intent,
        message=payload.message,
        time_preference=payload.time_preference,
        suggested_place_name=payload.suggested_place_name,
        status="pending",
    )
    db.add(meetup)
    db.commit()
    db.refresh(meetup)
    return _serialize_meetup(meetup)


@router.get("/{meetup_id}", response_model=MeetupResponse)
def get_meetup(
    meetup_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> MeetupResponse:
    meetup = _get_accessible_meetup(db, meetup_id, current_user.id)
    return _serialize_meetup(meetup)


@router.post("/{meetup_id}/accept", response_model=MessageResponse)
def accept_meetup(
    meetup_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> MessageResponse:
    meetup = _get_accessible_meetup(db, meetup_id, current_user.id)
    if meetup.recipient_user_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Only the recipient can accept this meetup.")

    meetup.status = "accepted"
    db.commit()
    return MessageResponse(message=f"Meetup {meetup_id} accepted.")


@router.post("/{meetup_id}/decline", response_model=MessageResponse)
def decline_meetup(
    meetup_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> MessageResponse:
    meetup = _get_accessible_meetup(db, meetup_id, current_user.id)
    if meetup.recipient_user_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Only the recipient can decline this meetup.")

    meetup.status = "declined"
    db.commit()
    return MessageResponse(message=f"Meetup {meetup_id} declined.")


@router.post("/{meetup_id}/cancel", response_model=MessageResponse)
def cancel_meetup(
    meetup_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> MessageResponse:
    meetup = _get_accessible_meetup(db, meetup_id, current_user.id)
    meetup.status = "cancelled"
    db.commit()
    return MessageResponse(message=f"Meetup {meetup_id} cancelled.")


@router.post("/{meetup_id}/confirm-completed", response_model=MessageResponse)
def confirm_meetup_completed(
    meetup_id: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> MessageResponse:
    meetup = _get_accessible_meetup(db, meetup_id, current_user.id)
    if meetup.status not in {"accepted", "completed"}:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Meetup must be accepted before completion.")

    already_completed = meetup.status == "completed"
    confirmation = db.scalar(
        select(MeetupConfirmation).where(
            MeetupConfirmation.meetup_request_id == meetup_id,
            MeetupConfirmation.user_id == current_user.id,
        )
    )
    if confirmation is None:
        confirmation = MeetupConfirmation(
            meetup_request_id=meetup_id,
            user_id=current_user.id,
            confirmed_completed=True,
        )
        db.add(confirmation)
    else:
        confirmation.confirmed_completed = True

    db.flush()
    confirmations = db.scalars(
        select(MeetupConfirmation).where(MeetupConfirmation.meetup_request_id == meetup_id)
    ).all()

    if not already_completed and len(confirmations) == 2 and all(item.confirmed_completed for item in confirmations):
        meetup.status = "completed"
        for user_id in {meetup.requester_user_id, meetup.recipient_user_id}:
            trust_stats = db.get(TrustStats, user_id)
            if trust_stats is None:
                trust_stats = TrustStats(user_id=user_id)
                db.add(trust_stats)
            trust_stats.completed_meetup_count += 1
            if meetup.intent == "skill_swap":
                trust_stats.completed_skill_swap_count += 1

    db.commit()
    return MessageResponse(message=f"Completion recorded for {meetup_id}.")
