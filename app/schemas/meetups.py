from typing import Literal

from pydantic import BaseModel, Field

from app.schemas.presence import Intent


MeetupStatus = Literal["pending", "accepted", "declined", "expired", "completed", "cancelled"]


class MeetupCreateRequest(BaseModel):
    recipient_user_id: str
    intent: Intent
    message: str | None = Field(default=None, max_length=280)
    time_preference: str | None = Field(default=None, max_length=120)
    suggested_place_name: str | None = Field(default=None, max_length=120)


class MeetupResponse(BaseModel):
    meetup_id: str
    requester_user_id: str
    recipient_user_id: str
    intent: Intent
    status: MeetupStatus
    message: str | None = None
    time_preference: str | None = None
    suggested_place_name: str | None = None
