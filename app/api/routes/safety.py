from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models.block import Block
from app.models.report import Report, SosEvent
from app.models.user import User
from app.schemas.common import MessageResponse
from app.schemas.safety import BlockRequest, ReportRequest, SosRequest

router = APIRouter()


@router.post("/block", response_model=MessageResponse)
def block_user(
    payload: BlockRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> MessageResponse:
    db.add(Block(blocker_user_id=current_user.id, blocked_user_id=payload.blocked_user_id))
    db.commit()
    return MessageResponse(message=f"User {payload.blocked_user_id} blocked.")


@router.post("/report", response_model=MessageResponse)
def report_user(
    payload: ReportRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> MessageResponse:
    db.add(
        Report(
            reporter_user_id=current_user.id,
            reported_user_id=payload.reported_user_id,
            meetup_request_id=payload.meetup_id,
            reason_code=payload.reason_code,
            notes=payload.notes,
        )
    )
    db.commit()
    return MessageResponse(message=f"Report submitted for {payload.reported_user_id}.")


@router.post("/sos", response_model=MessageResponse)
def trigger_sos(
    payload: SosRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> MessageResponse:
    db.add(
        SosEvent(
            user_id=current_user.id,
            meetup_request_id=payload.meetup_id,
            event_type=payload.event_type,
            notes=payload.notes,
        )
    )
    db.commit()
    return MessageResponse(message=f"Emergency event '{payload.event_type}' recorded.")


@router.post("/emergency-dial", response_model=MessageResponse)
def start_emergency_dial(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> MessageResponse:
    db.add(
        SosEvent(
            user_id=current_user.id,
            meetup_request_id=None,
            event_type="emergency_dial_started",
            notes="Quick dial initiated for 112.",
        )
    )
    db.commit()
    return MessageResponse(message="Emergency quick-dial event recorded for 112.")
