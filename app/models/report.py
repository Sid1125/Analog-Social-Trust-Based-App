from sqlalchemy import ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base
from app.models.mixins import TimestampMixin, UUIDPrimaryKeyMixin


class Report(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "reports"

    reporter_user_id: Mapped[str] = mapped_column(ForeignKey("users.id"), index=True, nullable=False)
    reported_user_id: Mapped[str] = mapped_column(ForeignKey("users.id"), index=True, nullable=False)
    meetup_request_id: Mapped[str | None] = mapped_column(ForeignKey("meetup_requests.id"), nullable=True)
    reason_code: Mapped[str] = mapped_column(String(32), nullable=False)
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)
    status: Mapped[str] = mapped_column(String(16), default="open", nullable=False)


class SosEvent(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "sos_events"

    user_id: Mapped[str] = mapped_column(ForeignKey("users.id"), index=True, nullable=False)
    meetup_request_id: Mapped[str | None] = mapped_column(ForeignKey("meetup_requests.id"), nullable=True)
    event_type: Mapped[str] = mapped_column(String(32), nullable=False)
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)
