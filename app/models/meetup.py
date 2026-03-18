from sqlalchemy import Boolean, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base
from app.models.mixins import TimestampMixin, UUIDPrimaryKeyMixin


class MeetupRequest(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "meetup_requests"

    requester_user_id: Mapped[str] = mapped_column(ForeignKey("users.id"), nullable=False)
    recipient_user_id: Mapped[str] = mapped_column(ForeignKey("users.id"), nullable=False)
    intent: Mapped[str] = mapped_column(String(32), nullable=False)
    message: Mapped[str | None] = mapped_column(Text, nullable=True)
    time_preference: Mapped[str | None] = mapped_column(String(120), nullable=True)
    suggested_place_name: Mapped[str | None] = mapped_column(String(120), nullable=True)
    status: Mapped[str] = mapped_column(String(16), default="pending", nullable=False)
    accepted_at: Mapped[str | None] = mapped_column(String(64), nullable=True)
    scheduled_for: Mapped[str | None] = mapped_column(String(64), nullable=True)

    requester: Mapped["User"] = relationship(back_populates="sent_meetups", foreign_keys=[requester_user_id])
    recipient: Mapped["User"] = relationship(back_populates="received_meetups", foreign_keys=[recipient_user_id])
    confirmations: Mapped[list["MeetupConfirmation"]] = relationship(back_populates="meetup", cascade="all, delete-orphan")


class MeetupConfirmation(UUIDPrimaryKeyMixin, Base):
    __tablename__ = "meetup_confirmations"

    meetup_request_id: Mapped[str] = mapped_column(ForeignKey("meetup_requests.id"), index=True, nullable=False)
    user_id: Mapped[str] = mapped_column(ForeignKey("users.id"), index=True, nullable=False)
    confirmed_completed: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    confirmed_at: Mapped[str | None] = mapped_column(String(64), nullable=True)

    meetup: Mapped["MeetupRequest"] = relationship(back_populates="confirmations")
