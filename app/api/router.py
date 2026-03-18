from fastapi import APIRouter

from app.api.routes import auth, discovery, health, meetups, presence, profile, safety, trust, verification

api_router = APIRouter()
api_router.include_router(health.router, tags=["health"])
api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(profile.router, prefix="/profile", tags=["profile"])
api_router.include_router(verification.router, prefix="/verification", tags=["verification"])
api_router.include_router(presence.router, prefix="/presence", tags=["presence"])
api_router.include_router(discovery.router, prefix="/discovery", tags=["discovery"])
api_router.include_router(meetups.router, prefix="/meetups", tags=["meetups"])
api_router.include_router(trust.router, prefix="/trust", tags=["trust"])
api_router.include_router(safety.router, prefix="/safety", tags=["safety"])
