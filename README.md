# Telegram Daily Bot

Telegram-бот для ведения списка задач и напоминаний о сроках.

Проект написан на Python: бот принимает задачи через Telegram, хранит их в SQLite и отправляет напоминания перед дедлайном.

## Возможности

- создание задач с названием, описанием и сроком выполнения;
- просмотр активных задач;
- перенос завершённых задач в архив;
- напоминания о приближающемся дедлайне;
- управление через Telegram-кнопки;
- хранение данных в SQLite.

## Стек

- Python 3.10+
- aiogram 3
- SQLite / aiosqlite
- APScheduler
- python-dotenv

## Запуск

1. Склонируйте репозиторий:

   ```bash
   git clone https://github.com/UksovIlya/telegram-daily-bot.git
   cd telegram-daily-bot
   ```

2. Создайте виртуальное окружение и установите зависимости:

   ```bash
   python -m venv .venv
   ```

   Windows:

   ```powershell
   .venv\Scripts\activate
   ```

   Linux / macOS:

   ```bash
   source .venv/bin/activate
   ```

   Затем:

   ```bash
   pip install -r requirements.txt
   ```

3. Создайте файл `.env` в корне проекта и добавьте токен Telegram-бота:

   ```env
   BOT_TOKEN=your_telegram_bot_token
   ```

4. Запустите бота:

   ```bash
   python bot.py
   ```

## Структура

| Файл | Назначение |
| --- | --- |
| `bot.py` | Инициализация и запуск бота |
| `commands.py` | Обработчики команд |
| `tasks.py` | Логика работы с задачами |
| `database.py` | Работа с SQLite |
| `keyboards.py` | Telegram-клавиатуры |
| `scheduler.py` | Планирование напоминаний |
| `config.py` | Загрузка настроек из окружения |
| `utils.py` | Вспомогательные функции |

## Конфигурация и безопасность

Токен бота хранится в `.env` и не должен попадать в Git. Для запуска нужен собственный бот, созданный через [@BotFather](https://t.me/BotFather).

## Статус

Учебный pet-проект, который можно развивать: добавить тесты, более подробную обработку ошибок и отдельный слой бизнес-логики.
