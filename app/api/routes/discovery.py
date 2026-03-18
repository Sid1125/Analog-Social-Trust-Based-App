from fastapi import APIRouter, Query

from app.schemas.discovery import DiscoveryResponse, DiscoveryUserCard
from app.schemas.presence import Intent

router = APIRouter()


@router.get("/nearby", response_model=DiscoveryResponse)
def get_nearby_users(
    lat: float = Query(..., ge=-90, le=90),
    lng: float = Query(..., ge=-180, le=180),
    radius_km: float = Query(5, ge=1, le=50),
    intent: Intent | None = None,
) -> DiscoveryResponse:
    return DiscoveryResponse(
        results=[
            DiscoveryUserCard(
                user_id="user-1",
                first_name="Riya",
                distance_km=min(radius_km, 1.2),
                verified=True,
                intent=intent or "study_together",
                interests=["design", "reading"],
                completed_meetup_count=8,
                completed_skill_swap_count=2,
            ),
        ]
    )
