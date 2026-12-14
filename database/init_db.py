# database/init_db.py

from database.engine import engine
from database.base import Base

# Импорт моделей необходим для регистрации таблиц.
from database import models  # noqa: F401


async def init_db():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


async def close_db():
    await engine.dispose()