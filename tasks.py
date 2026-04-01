from aiogram.types import Message
from aiogram.fsm.state import StatesGroup, State
from aiogram import F
from aiogram.fsm.context import FSMContext
from __init__ import dp, add_task_to_db
from keyboards import kb_accept, kb
from database import get_active_tasks, get_archive_tasks, archive_task, delete_task

# Состояния для создания новой задачи
class NewTask(StatesGroup):
    user_id = State()
    title = State()
    description = State()
    deadline = State()
    remind_before = State()

# Состояния для редактирования задачи
class UpdateTask(StatesGroup):
    task_id = State()
    title = State()
    description = State()
    deadline = State()
    remind_before = State()

# Начало создания задачи
@dp.message(F.text == 'Добавить задачу')
async def add_task_start(message: Message, state: FSMContext):
    await state.update_data(user_id=message.from_user.id)
    await state.set_state(NewTask.title)
    await message.answer('Введите название задачи:')

# Получение названия задачи
@dp.message(NewTask.title)
async def add_task_title(message: Message, state: FSMContext):
    await state.update_data(title=message.text)
    await state.set_state(NewTask.description)
    await message.answer('Введите описание:')

# Получение описания задачи
@dp.message(NewTask.description)
async def add_task_description(message: Message, state: FSMContext):
    await state.update_data(description=message.text)
    await state.set_state(NewTask.deadline)
    await message.answer('Введите дату и время в формате ГГГГ-ММ-ДД ЧЧ:ММ:')

# Получение дедлайна
@dp.message(NewTask.deadline)
async def add_task_deadline(message: Message, state: FSMContext):
    await state.update_data(deadline=message.text)
    await state.set_state(NewTask.remind_before)
    await message.answer('Введите время за которое надо напомнить (в минутах):')

# Получение времени напоминания
@dp.message(NewTask.remind_before)
async def add_task_remind_before(message: Message, state: FSMContext):
    await state.update_data(remind_before=int(message.text))
    task_data = await state.get_data()
    # Показываем пользователю все введенные данные для подтверждения
    await message.answer(
        f'Всё верно?\n'
        f'{task_data["title"]}, {task_data["description"]}, сделать до {task_data["deadline"]}, напомнить за {task_data["remind_before"]} минут',
        reply_markup=kb_accept
    )
    await state.clear()

# Подтверждение создания задачи
@dp.message(F.text == 'Всё правильно!')
async def confirm_task(message: Message, state: FSMContext):
    task_data = await state.get_data()
    if task_data:
        await add_task_to_db(task_data)
        await message.answer('Задача добавлена!', reply_markup=kb)
    else:
        await message.answer('Ошибка: данные не найдены', reply_markup=kb)

# Отмена создания задачи
@dp.message(F.text == 'Не совсем')
async def cancel_task(message: Message, state: FSMContext):
    await state.clear()
    await message.answer('Добавление задачи отменено', reply_markup=kb)

# Показ активных задач
@dp.message(F.text == 'Мои задачи')
async def return_active_tasks(message: Message):
    tasks = await get_active_tasks(message.from_user.id)
    if tasks:
        text = "Ваши задачи:\n"
        for task in tasks:
            text += f"\n- {task['title']}: {task['description']}\n  Дедлайн: {task['deadline']}\n"
        await message.answer(text)
    else:
        await message.answer('У вас нет активных задач')

# Показ архива
@dp.message(F.text == 'Архив')
async def return_archive_tasks(message: Message):
    tasks = await get_archive_tasks(message.from_user.id)
    if tasks:
        text = "Архив задач:\n"
        for task in tasks:
            text += f"\n- {task['title']}: {task['description']}\n  Дедлайн: {task['deadline']}\n"
        await message.answer(text)
    else:
        await message.answer('Архив пуст')