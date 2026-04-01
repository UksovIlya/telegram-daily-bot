import os
import asyncio
from database import init_db
from handlers import dp, bot
from scheduler import scheduler, scheduler_all_reminders


# Основная функция запуска бота
async def main():
    # Проверяем существует ли файл базы данных
    if not os.path.isfile("tasks.db"):
        await init_db()  # Создаем базу если её нет

    # Запускаем планировщик напоминаний
    scheduler.start()
    await scheduler_all_reminders()

    print("Бот запускается...")
    # Запускаем бота
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())  # Запускаем main