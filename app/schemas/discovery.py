from pydantic import BaseModel

from app.schemas.presence import Intent


class DiscoveryUserCard(BaseModel):
    user_id: str
    first_name: str
    distance_km: float
    verified: bool
    intent: Intent
    interests: list[str]
    completed_meetup_count: int
    completed_skill_swap_count: int


class DiscoveryResponse(BaseModel):
    results: list[DiscoveryUserCard]
