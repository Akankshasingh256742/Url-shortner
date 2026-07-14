from sqlalchemy import String,  Boolean
from sqlalchemy.orm import mapped_column, Mapped

from app.models.base import Base, TimestampMixin, UUIDMixin

class User(Base, TimestampMixin, UUIDMixin):
    __tablename__ = "users"
    email: Mapped[str] = mapped_column(String(255), unique=True, nullable= Fales)
    hashed_password: Mapped[str] = mapped_column(String(255), nullable= False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable= False)

    short_urls: Mapped[list["ShortUrl"]] = relationship("ShortUrl", back_populates="user")

    def __repr__(self) -> str:
        return f"User {self.email}"