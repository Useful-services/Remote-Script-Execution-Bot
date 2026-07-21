from aiogram import Bot, Dispatcher
from aiogram.client.session.aiohttp import AiohttpSession
from aiogram.client.telegram import TelegramAPIServer
import asyncio
import os
from dotenv import load_dotenv
from router import router

load_dotenv()
# TODO: добавить обработку без прокси для неограниченных людей
PROXY_URL = os.getenv("PROXY_URL")
BOT_TOKEN = os.getenv("TOKEN")

async def main():
    session = AiohttpSession(
        api=TelegramAPIServer.from_base(PROXY_URL)
    )
    bot = Bot(token=BOT_TOKEN, session=session)
    dp = Dispatcher()
    dp.include_router(router)
    await dp.start_polling(bot)

if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print('Бот остановлен')