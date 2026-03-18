from typing import Literal

from pydantic import BaseModel, Field


AgeRange = Literal["18-21", "22-25", "26-30", "31-40", "40+"]


class ProfileUpsertRequest(BaseModel):
    first_name: str = Field(min_length=1, max_length=50)
    age_range: AgeRange
    bio: str = Field(default="", max_length=280)
    profile_photo_url: str | None = None
    interests: list[str] = Field(default_factory=list)
    skills_offered: list[str] = Field(default_factory=list)
    skills_wanted: list[str] = Field(default_factory=list)


class ProfileResponse(ProfileUpsertRequest):
    user_id: str
