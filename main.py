# main.py
import asyncio

from loguru import logger

from database.init_db import init_db, close_db


async def main():
    try:
        logger.info("Инициализация базы данных...")

        await init_db()

        logger.success("База данных успешно инициализирована!")

    finally:
        await close_db()


if __name__ == "__main__":
    asyncio.run(main())