import math

from fastapi import APIRouter, Depends, Query
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models.presence import ActivePresence
from app.models.trust import TrustStats
from app.models.user import User, UserInterest, UserProfile, VerificationRecord
from app.schemas.discovery import DiscoveryResponse, DiscoveryUserCard
from app.schemas.presence import Intent

router = APIRouter()


def _distance_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    radius = 6371.0
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = (
        math.sin(dlat / 2) ** 2
        + math.cos(math.radians(lat1))
        * math.cos(math.radians(lat2))
        * math.sin(dlon / 2) ** 2
    )
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return radius * c


@router.get("/nearby", response_model=DiscoveryResponse)
def get_nearby_users(
    lat: float = Query(..., ge=-90, le=90),
    lng: float = Query(..., ge=-180, le=180),
    radius_km: float = Query(5, ge=1, le=50),
    intent: Intent | None = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> DiscoveryResponse:
    query = select(ActivePresence).where(
        ActivePresence.is_active.is_(True),
        ActivePresence.user_id != current_user.id,
    )
    if intent is not None:
        query = query.where(ActivePresence.intent == intent)

    active_entries = db.scalars(query).all()
    results: list[DiscoveryUserCard] = []

    for presence in active_entries:
        distance = _distance_km(lat, lng, presence.latitude, presence.longitude)
        if distance > radius_km:
            continue

        profile = db.get(UserProfile, presence.user_id)
        if profile is None:
            continue

        interests = db.scalars(select(UserInterest).where(UserInterest.user_id == presence.user_id)).all()
        stats = db.get(TrustStats, presence.user_id)
        verified = db.query(VerificationRecord).filter(
            VerificationRecord.user_id == presence.user_id,
            VerificationRecord.verification_status == "verified",
        ).first() is not None

        results.append(
            DiscoveryUserCard(
                user_id=presence.user_id,
                first_name=profile.first_name,
                distance_km=round(distance, 2),
                verified=verified,
                intent=presence.intent,
                interests=[item.interest_name for item in interests],
                completed_meetup_count=stats.completed_meetup_count if stats else 0,
                completed_skill_swap_count=stats.completed_skill_swap_count if stats else 0,
            )
        )

    results.sort(key=lambda item: item.distance_km)
    return DiscoveryResponse(results=results)
