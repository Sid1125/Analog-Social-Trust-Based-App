from typing import Literal

from pydantic import BaseModel, Field


ReportReason = Literal["spam", "harassment", "fake_profile", "unsafe_behavior", "other"]
SosEventType = Literal["sos_opened", "emergency_dial_started"]


class BlockRequest(BaseModel):
    blocked_user_id: str


class ReportRequest(BaseModel):
    reported_user_id: str
    meetup_id: str | None = None
    reason_code: ReportReason
    notes: str | None = Field(default=None, max_length=500)


class SosRequest(BaseModel):
    meetup_id: str | None = None
    event_type: SosEventType
    notes: str | None = Field(default=None, max_length=300)
