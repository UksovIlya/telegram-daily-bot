from apscheduler.schedulers.asyncio import AsyncIOScheduler
from datetime import datetime, timedelta
from database import get_tasks_for_reminders
from bot import bot

# Создаем экземпляр планировщика
scheduler = AsyncIOScheduler()


# Настраиваем все напоминания при старте бота
async def scheduler_all_reminders():
    tasks = await get_tasks_for_reminders()
    for task in tasks:
        # Вычисляем время отправки напоминания
        run_time = datetime.fromisoformat(task['deadline']) - timedelta(minutes=task['remind_before'])

        # Добавляем задачу в планировщик
        scheduler.add_job(
            send_reminder,
            'date',  # Задача выполнится один раз в указанное время
            run_date=run_time,
            args=[task['user_id'], task['title'], task['remind_before']],
            id=f"reminder_{task['id']}"  # Уникальный ID для задачи
        )


# Функция отправки напоминания пользователю
async def send_reminder(user_id: int, title: str, remind_before: int):
    await bot.send_message(
        user_id,
        f"Напоминание: Срок окончания {title} через {remind_before} минут"
    )