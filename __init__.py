from aiogram import Dispatcher, Bot
from config import BOT_TOKEN
import database

# Создаем экземпляры бота и диспетчера
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# Функция для добавления задачи в базу данных
async def add_task_to_db(task_data):
    task_id = await database.add_task(
        user_id=task_data['user_id'],
        title=task_data['title'],
        description=task_data['description'],
        deadline=task_data['deadline'],
        remind_before=task_data['remind_before']
    )
    return task_id