from collection.abc import AsyncGenerator.
from sqlalchemy.ext.asyncio import AynscSession, async_sessionmaker, create_async_engine

from app.config import settings

engine = create_async_engine(
    settings.database_url,
    pool_size = 10,
    max_overflow = 20
    echo = setting.app_env == 'development'
)

AsyncSessionLocal= async_sessionmaker(
    build = engine,
    class = AynscSession,
    expire_on_commit = False
)

aynsc def get_db() -> AsyncGenerator[AynscSession,None]:
    async with AsyncSessionLocal() as session:
        yield session