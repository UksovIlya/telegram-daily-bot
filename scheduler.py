from apscheduler.schedulers.asyncio import AsyncIOScheduler
from datetime import datetime, timedelta
from database import get_active_tasks_for_scheduler

scheduler = AsyncIOScheduler()
bot = None


def set_bot(bot_instance):
    global bot
    bot = bot_instance


async def scheduler_all_reminders():
    """Планирует все будущие напоминания при старте бота"""
    tasks = await get_active_tasks_for_scheduler()
    
    for task in tasks:
        try:
            deadline = datetime.fromisoformat(task['deadline'])
            run_time = deadline - timedelta(minutes=task['remind_before'])

            if run_time > datetime.now():
                scheduler.add_job(
                    send_reminder,
                    'date',
                    run_date=run_time,
                    args=[task['user_id'], task['title'], task['remind_before']],
                    id=f"reminder_{task['id']}",
                    replace_existing=True
                )
        except Exception:
            continue  # пропускаем некорректные задачи


async def send_reminder(user_id: int, title: str, remind_before: int):
    if bot:
        await bot.send_message(
            user_id,
            f"⏰ Напоминание: Срок окончания «{title}» через {remind_before} минут!"
        )