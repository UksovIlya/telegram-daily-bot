import os
import asyncio
from config import BOT_TOKEN
from aiogram import Dispatcher, Bot
from database import init_db
from scheduler import scheduler, scheduler_all_reminders, set_bot

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

set_bot(bot)

# Импортируем после создания dp и bot
import commands
import tasks

commands.register_commands(dp)
tasks.register_tasks(dp)


async def main():
    if not os.path.isfile("tasks.db"):
        await init_db()

    scheduler.start()
    await scheduler_all_reminders()

    print("Бот запускается...")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())