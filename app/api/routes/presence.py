from fastapi import APIRouter

from app.schemas.common import MessageResponse
from app.schemas.presence import PresenceResponse, PresenceUpsertRequest

router = APIRouter()


@router.get("/me", response_model=PresenceResponse)
def get_my_presence() -> PresenceResponse:
    return PresenceResponse(
        user_id="demo-user",
        is_active=True,
        intent="coffee_chat",
        latitude=12.9716,
        longitude=77.5946,
        visible_minutes=60,
    )


@router.put("/me", response_model=PresenceResponse)
def upsert_my_presence(payload: PresenceUpsertRequest) -> PresenceResponse:
    return PresenceResponse(user_id="demo-user", **payload.model_dump())


@router.post("/me/pause", response_model=MessageResponse)
def pause_my_presence() -> MessageResponse:
    return MessageResponse(message="Presence paused.")
