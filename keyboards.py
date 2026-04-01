from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

# Клавиатура для приветственного сообщения
bk = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text='Давай начнем!')]
    ],
    resize_keyboard=True)

# Основная клавиатура с главным меню
kb = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Мои задачи"), KeyboardButton(text="Добавить задачу")],
        [KeyboardButton(text="Архив")]
    ],
    resize_keyboard=True
)

# Клавиатура для подтверждения создания задачи
kb_accept = ReplyKeyboardMarkup(
    keyboard=[[KeyboardButton(text='Всё правильно!')],
              [KeyboardButton(text='Не совсем')]],
    resize_keyboard=True
)

# Клавиатура для редактирования
kb_update = ReplyKeyboardMarkup(
    keyboard=[[KeyboardButton(text='Изменить')]],
    resize_keyboard=True
)