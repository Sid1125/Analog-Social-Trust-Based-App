from fastapi import APIRouter

from app.schemas.common import MessageResponse
from app.schemas.meetups import MeetupCreateRequest, MeetupResponse

router = APIRouter()


@router.get("", response_model=list[MeetupResponse])
def list_meetups() -> list[MeetupResponse]:
    return [
        MeetupResponse(
            meetup_id="meetup-1",
            requester_user_id="demo-user",
            recipient_user_id="user-1",
            intent="coffee_chat",
            status="pending",
            suggested_place_name="Campus Cafe",
        )
    ]


@router.post("", response_model=MeetupResponse)
def create_meetup(payload: MeetupCreateRequest) -> MeetupResponse:
    return MeetupResponse(
        meetup_id="meetup-new",
        requester_user_id="demo-user",
        recipient_user_id=payload.recipient_user_id,
        intent=payload.intent,
        status="pending",
        message=payload.message,
        time_preference=payload.time_preference,
        suggested_place_name=payload.suggested_place_name,
    )


@router.get("/{meetup_id}", response_model=MeetupResponse)
def get_meetup(meetup_id: str) -> MeetupResponse:
    return MeetupResponse(
        meetup_id=meetup_id,
        requester_user_id="demo-user",
        recipient_user_id="user-1",
        intent="coffee_chat",
        status="accepted",
        suggested_place_name="Public Library",
    )


@router.post("/{meetup_id}/accept", response_model=MessageResponse)
def accept_meetup(meetup_id: str) -> MessageResponse:
    return MessageResponse(message=f"Meetup {meetup_id} accepted.")


@router.post("/{meetup_id}/decline", response_model=MessageResponse)
def decline_meetup(meetup_id: str) -> MessageResponse:
    return MessageResponse(message=f"Meetup {meetup_id} declined.")


@router.post("/{meetup_id}/cancel", response_model=MessageResponse)
def cancel_meetup(meetup_id: str) -> MessageResponse:
    return MessageResponse(message=f"Meetup {meetup_id} cancelled.")


@router.post("/{meetup_id}/confirm-completed", response_model=MessageResponse)
def confirm_meetup_completed(meetup_id: str) -> MessageResponse:
    return MessageResponse(message=f"Completion recorded for {meetup_id}.")
