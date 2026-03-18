from fastapi import APIRouter

from app.schemas.common import MessageResponse
from app.schemas.safety import BlockRequest, ReportRequest, SosRequest

router = APIRouter()


@router.post("/block", response_model=MessageResponse)
def block_user(payload: BlockRequest) -> MessageResponse:
    return MessageResponse(message=f"User {payload.blocked_user_id} blocked.")


@router.post("/report", response_model=MessageResponse)
def report_user(payload: ReportRequest) -> MessageResponse:
    return MessageResponse(
        message=f"Report submitted for {payload.reported_user_id}."
    )


@router.post("/sos", response_model=MessageResponse)
def trigger_sos(payload: SosRequest) -> MessageResponse:
    return MessageResponse(
        message=f"Emergency event '{payload.event_type}' recorded."
    )


@router.post("/emergency-dial", response_model=MessageResponse)
def start_emergency_dial() -> MessageResponse:
    return MessageResponse(message="Emergency quick-dial event recorded for 112.")
