from datetime import datetime

from sqlalchemy import ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base
from app.models.mixins import TimestampMixin, UUIDPrimaryKeyMixin


class User(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "users"

    email: Mapped[str] = mapped_column(String(255), unique=True, index=True, nullable=False)
    phone_number: Mapped[str | None] = mapped_column(String(32), nullable=True)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    status: Mapped[str] = mapped_column(String(32), default="active", nullable=False)

    profile: Mapped["UserProfile"] = relationship(back_populates="user", uselist=False)
    interests: Mapped[list["UserInterest"]] = relationship(back_populates="user", cascade="all, delete-orphan")
    skills: Mapped[list["UserSkill"]] = relationship(back_populates="user", cascade="all, delete-orphan")
    verification_records: Mapped[list["VerificationRecord"]] = relationship(back_populates="user", cascade="all, delete-orphan")
    presence: Mapped["ActivePresence"] = relationship(back_populates="user", uselist=False)
    sent_meetups: Mapped[list["MeetupRequest"]] = relationship(back_populates="requester", foreign_keys="MeetupRequest.requester_user_id")
    received_meetups: Mapped[list["MeetupRequest"]] = relationship(back_populates="recipient", foreign_keys="MeetupRequest.recipient_user_id")
    trust_stats: Mapped["TrustStats"] = relationship(back_populates="user", uselist=False)


class UserProfile(TimestampMixin, Base):
    __tablename__ = "user_profiles"

    user_id: Mapped[str] = mapped_column(ForeignKey("users.id"), primary_key=True)
    first_name: Mapped[str] = mapped_column(String(50), nullable=False)
    age_range: Mapped[str] = mapped_column(String(16), nullable=False)
    bio: Mapped[str] = mapped_column(Text, default="", nullable=False)
    profile_photo_url: Mapped[str | None] = mapped_column(String(500), nullable=True)
    account_visibility: Mapped[str] = mapped_column(String(16), default="visible", nullable=False)

    user: Mapped["User"] = relationship(back_populates="profile")


class UserInterest(UUIDPrimaryKeyMixin, Base):
    __tablename__ = "user_interests"

    user_id: Mapped[str] = mapped_column(ForeignKey("users.id"), index=True, nullable=False)
    interest_name: Mapped[str] = mapped_column(String(64), nullable=False)

    user: Mapped["User"] = relationship(back_populates="interests")


class UserSkill(UUIDPrimaryKeyMixin, Base):
    __tablename__ = "user_skills"

    user_id: Mapped[str] = mapped_column(ForeignKey("users.id"), index=True, nullable=False)
    skill_name: Mapped[str] = mapped_column(String(64), nullable=False)
    skill_type: Mapped[str] = mapped_column(String(16), nullable=False)

    user: Mapped["User"] = relationship(back_populates="skills")


class VerificationRecord(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "verification_records"

    user_id: Mapped[str] = mapped_column(ForeignKey("users.id"), index=True, nullable=False)
    verification_status: Mapped[str] = mapped_column(String(16), default="pending", nullable=False)
    selfie_asset_url: Mapped[str | None] = mapped_column(String(500), nullable=True)
    review_notes: Mapped[str | None] = mapped_column(Text, nullable=True)
    verified_at: Mapped[datetime | None] = mapped_column(nullable=True)

    user: Mapped["User"] = relationship(back_populates="verification_records")
