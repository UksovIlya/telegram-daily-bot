from aiogram.types import Message
from aiogram.fsm.state import StatesGroup, State
from aiogram import F
from aiogram.fsm.context import FSMContext
from keyboards import kb_accept, kb
from database import get_active_tasks, get_archive_tasks, archive_task, delete_task
from __init__ import add_task_to_db


class NewTask(StatesGroup):
    user_id = State()
    title = State()
    description = State()
    deadline = State()
    remind_before = State()


def register_tasks(dp):

    @dp.message(F.text == 'Добавить задачу')
    async def add_task_start(message: Message, state: FSMContext):
        await state.update_data(user_id=message.from_user.id)
        await state.set_state(NewTask.title)
        await message.answer('Введите название задачи:')

    @dp.message(NewTask.title)
    async def add_task_title(message: Message, state: FSMContext):
        await state.update_data(title=message.text)
        await state.set_state(NewTask.description)
        await message.answer('Введите описание:')

    @dp.message(NewTask.description)
    async def add_task_description(message: Message, state: FSMContext):
        await state.update_data(description=message.text)
        await state.set_state(NewTask.deadline)
        await message.answer('Введите дату и время в формате:\n`ГГГГ-ММ-ДД ЧЧ:ММ`', 
                           parse_mode='Markdown')

    @dp.message(NewTask.deadline)
    async def add_task_deadline(message: Message, state: FSMContext):
        await state.update_data(deadline=message.text)
        await state.set_state(NewTask.remind_before)
        await message.answer('За сколько минут до дедлайна напомнить?')

    @dp.message(NewTask.remind_before)
    async def add_task_remind_before(message: Message, state: FSMContext):
        try:
            remind_before = int(message.text)
            if remind_before <= 0:
                raise ValueError
        except ValueError:
            await message.answer('Пожалуйста, введите положительное число (минуты):')
            return

        await state.update_data(remind_before=remind_before)
        data = await state.get_data()

        await message.answer(
            f'Проверьте данные:\n\n'
            f'Название: {data["title"]}\n'
            f'Описание: {data["description"]}\n'
            f'Дедлайн: {data["deadline"]}\n'
            f'Напомнить за: {data["remind_before"]} минут',
            reply_markup=kb_accept
        )

    @dp.message(F.text == 'Всё правильно!')
    async def confirm_task(message: Message, state: FSMContext):
        data = await state.get_data()
        await state.clear()

        if data and 'user_id' in data:
            await add_task_to_db(data)
            await message.answer('✅ Задача успешно добавлена!', reply_markup=kb)
        else:
            await message.answer('❌ Ошибка: данные не найдены', reply_markup=kb)

    @dp.message(F.text == 'Не совсем')
    async def cancel_task(message: Message, state: FSMContext):
        await state.clear()
        await message.answer('Добавление задачи отменено', reply_markup=kb)

    @dp.message(F.text == 'Мои задачи')
    async def return_active_tasks(message: Message):
        tasks = await get_active_tasks(message.from_user.id)
        if tasks:
            text = "📋 **Ваши активные задачи:**\n"
            for t in tasks:
                text += f"\n• {t['title']}\n  {t['description'] or ''}\n  До: {t['deadline']}\n"
            await message.answer(text, parse_mode='Markdown')
        else:
            await message.answer('У вас пока нет активных задач.')

    @dp.message(F.text == 'Архив')
    async def return_archive_tasks(message: Message):
        tasks = await get_archive_tasks(message.from_user.id)
        if tasks:
            text = "📦 **Архив:**\n"
            for t in tasks:
                text += f"\n• {t['title']} — {t['deadline']}\n"
            await message.answer(text)
        else:
            await message.answer('Архив пуст.')