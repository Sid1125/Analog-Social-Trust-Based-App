from app.db.base import Base
from app.db.session import engine
from app.models import (  # noqa: F401
    ActivePresence,
    Block,
    MeetupConfirmation,
    MeetupRequest,
    Report,
    SosEvent,
    TrustStats,
    User,
    UserInterest,
    UserProfile,
    UserSkill,
    VerificationRecord,
)


def init_db() -> None:
    Base.metadata.create_all(bind=engine)
