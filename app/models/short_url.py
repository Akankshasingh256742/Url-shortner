import uuid
from datetime import datetime

from sqlalchemy import String, Integer, ForeignKey, Boolean, DateTime
from sqlalchemy.orm import mapped_column, Mapped, relationship
from sqlalchemy.dialects.postgresql import UUID

class ShortUrl(Base, TimestampMixin, UUIDMixin):
    __tablename__ = "short_urls"
    code: Mapped[str] = mapped_column(String(6), unique=True, nullable=False, index=True)
    original_url: Mapped[str] = mapped_column(String(2048), nullable=False)
    title: Mapped[str] = mapped_column(String(255), nullable=True)

    user_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True),
        ForeignKey("users.id", ondelete="CASCADE"), 
        nullable=False,
        index=True,
    )
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    click_count: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    expiration_date: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=True)

    user: Mapped["User"] = relationship("User", back_populates="short_urls")
    clicks: Mapped[list["UrlClick"]] = relationship("UrlClick", back_populates="short_url")

    def __repr__(self) -> str:
        return f"ShortUrl {self.code} - {self.original_url}"