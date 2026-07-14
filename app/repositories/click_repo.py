import uuid

from sqlalchemy.ext.asyncio import AsyncSession

from app.models.url_click import UrlClick


class ClickRepository:
    def __init__(self, db: AsyncSession) -> None:
        self.db = db

    async def create(
        self,
        url_id: uuid.UUID,
        ip_address: str = None,
        user_agent: str = None,
        referer: str = None,
        device_type: str = None,
        browser: str = None,
        os: str = None,
        country: str = None,
        city: str = None,
    ) -> UrlClick:
        click = UrlClick(
            url_id=url_id,
            ip_address=ip_address,
            user_agent=user_agent,
            referer=referer,
            device_type=device_type,
            browser=browser,
            os=os,
            country=country,
            city=city,
        )
        self.db.add(click)
        await self.db.commit()
        await self.db.refresh(click)
        return click