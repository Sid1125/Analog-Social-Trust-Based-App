from typing import Literal

from pydantic import BaseModel


VerificationStatus = Literal["pending", "verified", "rejected"]


class VerificationStartResponse(BaseModel):
    verification_id: str
    status: VerificationStatus


class VerificationStatusResponse(BaseModel):
    user_id: str
    status: VerificationStatus
