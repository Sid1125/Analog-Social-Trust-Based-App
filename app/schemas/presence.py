from typing import Literal

from pydantic import BaseModel, Field


Intent = Literal["coffee_chat", "study_together", "walk", "skill_swap", "workout"]


class PresenceUpsertRequest(BaseModel):
    is_active: bool
    intent: Intent
    latitude: float = Field(ge=-90, le=90)
    longitude: float = Field(ge=-180, le=180)
    visible_minutes: int = Field(default=60, ge=15, le=240)


class PresenceResponse(PresenceUpsertRequest):
    user_id: str
