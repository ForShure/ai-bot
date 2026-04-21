import asyncio
import logging

from core.bot import bot
from core.dispatcher import dp
from core.database import create_tables
from app.handlers.chat import chat_router



async def main():
    logging.info("BOT ACTIVATE")

    dp.include_router(chat_router)

    await create_tables()
    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())