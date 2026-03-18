from pydantic import BaseModel


class TrustResponse(BaseModel):
    user_id: str
    completed_meetup_count: int
    completed_skill_swap_count: int
    account_age_days: int
    verified: bool
