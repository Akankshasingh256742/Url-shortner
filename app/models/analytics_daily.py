import uuid
from datetime import datetime
from sqlalchemy import Date, foreignKey, Integer, UniqueConstraint
from sqlalchemy.dialects.postgresql import JSON, UUID
from sqlalchemy import mapped_column, Mapped
from app.models.base import UUIDMixin, Base

class AnalyticsDaiy(UUIDMixin, Base):
    __tablename__ = "analytics_daily"
    url_id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid = True),
        foreignKey("short_urls.id", ondelete="CASCADE"),
        nullable = Fales,
        index = True
    )
    date: Mapped[date] = mapped_column(Date, nullable=Fales, index = True)

    click_count: Mapped[int] = mapped_column(Integer, default=0, nullable= False)
    unique_ips: Mapped[int] = mapped_column(Integer, default=0, nullable= False)

    top_counteries: Mapped[dict] = mapped_column(JSON, nullable= True)
    top_referers: Mapped[dict] = mapped_column(JSON, nullable=True)

    top_devices: Mapped[dict] = mapped_column(JSON, nullable:False)

    __table_args__ = (
        UniqueConstraint("url_id", "date", name="uq_analytics_url_date"),
    )

    def __repr__(self) -> str :
        return f"<AnalyticsDaily url_id = {self.url_id} date = {self.date} clicks = {self.click_count}>"