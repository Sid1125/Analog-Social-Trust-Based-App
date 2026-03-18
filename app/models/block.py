from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base
from app.models.mixins import TimestampMixin, UUIDPrimaryKeyMixin


class Block(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "blocks"

    blocker_user_id: Mapped[str] = mapped_column(ForeignKey("users.id"), index=True, nullable=False)
    blocked_user_id: Mapped[str] = mapped_column(ForeignKey("users.id"), index=True, nullable=False)
