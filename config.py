from dotenv import load_dotenv
import os

# Загружаем переменные из файла .env
load_dotenv()
# Получаем токен бота из переменных окружения
BOT_TOKEN = os.getenv("BOT_TOKEN")