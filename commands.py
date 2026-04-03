from aiogram import F
from aiogram.types import Message
from aiogram.filters import CommandStart
from keyboards import kb, bk

# Импортируем dp из bot.py ВНУТРИ функции регистрации, чтобы избежать циклических импортов
# dp будет доступен позже при импорте этого модуля из bot.py

def register_commands(dp):
    @dp.message(CommandStart())
    async def start_handler(message: Message):
        await message.answer("Привет! Я твой новый бот-ежедневник.", reply_markup=bk)

    @dp.message(F.text == 'Давай начнем!')
    async def main_menu(message: Message):
        await message.answer('Главное меню', reply_markup=kb)
