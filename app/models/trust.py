from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base
from app.models.mixins import TimestampMixin


class TrustStats(TimestampMixin, Base):
    __tablename__ = "trust_stats"

    user_id: Mapped[str] = mapped_column(ForeignKey("users.id"), primary_key=True)
    completed_meetup_count: Mapped[int] = mapped_column(default=0, nullable=False)
    completed_skill_swap_count: Mapped[int] = mapped_column(default=0, nullable=False)

    user: Mapped["User"] = relationship(back_populates="trust_stats")
