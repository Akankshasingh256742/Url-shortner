import uuid
from datetime import datetime, timezone
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.short_url import ShortUrl

class UrlRepository:
    def __init__(self, db: AsyncSession) -> None:
        self.db = db

    async def get_by_code(self, code: str) -> ShortUrl | None:
        result = await self.db.execute(select(ShortUrl).where(ShortUrl.code == code))
        return result.scalar_one_or_none()

    async def get_active_by_code(self, code: str) -> ShortUrl | None:
        """Returns the URL only if it's active and not expired."""
        now = datetime.now(timezone.utc)
        result = await self.db.execute(
            select(ShortUrl).where(
                ShortUrl.code == code,
                ShortUrl.is_active == True,
                (ShortUrl.expires_at == None) | (ShortUrl.expires_at > now),
            )
        )
        return result.scalar_one_or_none()

    async def get_all_by_user(self, user_id: uuid.UUID, offset: int, limit: int) -> list[ShortUrl]:
        result = await self.db.execute(
            select(ShortUrl)
            .where(ShortUrl.user_id == user_id, ShortUrl.is_active == True)
            .offset(offset)
            .limit(limit)
            .order_by(ShortUrl.created_at.desc())
        )
        return list(result.scalars().all())

    async def create(self, code: str, original_url: str, user_id: uuid.UUID, expires_at: datetime = None) -> ShortUrl:
        url = ShortUrl(code=code, original_url=original_url, user_id=user_id, expires_at=expires_at)
        self.db.add(url)
        await self.db.commit()
        await self.db.refresh(url)
        return url

    async def increment_click_count(self, url_id: uuid.UUID) -> None:
        url = await self.db.get(ShortUrl, url_id)
        if url:
            url.click_count += 1
            await self.db.commit()

    async def soft_delete(self, url: ShortUrl) -> None:
        url.is_active = False
        await self.db.commit()