import aiosqlite

DB_PATH = "tasks.db"

# Инициализация базы данных - создаем таблицу если её нет
async def init_db():
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            title TEXT NOT NULL,
            description TEXT DEFAULT NULL,
            deadline TIMESTAMP,
            remind_before INTEGER,
            status TEXT DEFAULT 'active',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        ''')
        await db.commit()

# Добавление новой задачи в базу
async def add_task(user_id: int, title: str, description: str = None, deadline: str = None, remind_before: int = None):
    async with aiosqlite.connect(DB_PATH) as db:
        cursor = await db.execute('''
            INSERT INTO tasks (user_id, title, description, deadline, remind_before)
            VALUES (?, ?, ?, ?, ?)
        ''', (user_id, title, description, deadline, remind_before))
        await db.commit()
        return cursor.lastrowid  # Возвращаем ID созданной задачи

# Получение всех активных задач пользователя
async def get_active_tasks(user_id: int):
    async with aiosqlite.connect(DB_PATH) as db:
        db.row_factory = aiosqlite.Row  # Чтобы получать результат в виде словаря
        cursor = await db.execute('''
            SELECT id, title, description, deadline, remind_before
            FROM tasks
            WHERE status = 'active' AND user_id = ?
            ORDER BY deadline
        ''', (user_id,))
        rows = await cursor.fetchall()
        return [dict(row) for row in rows]

# Обновление существующей задачи
async def update_task(task_id: int, title: str = None, description: str = None, deadline: str = None, remind_before: int = None):
    async with aiosqlite.connect(DB_PATH) as db:
        fields = []
        values = []

        # Добавляем только те поля, которые нужно обновить
        if title is not None:
            fields.append("title = ?")
            values.append(title)
        if description is not None:
            fields.append("description = ?")
            values.append(description)
        if deadline is not None:
            fields.append("deadline = ?")
            values.append(deadline)
        if remind_before is not None:
            fields.append("remind_before = ?")
            values.append(remind_before)

        if not fields:
            return

        values.append(task_id)

        # Формируем запрос динамически
        await db.execute(f'''
            UPDATE tasks
            SET {', '.join(fields)}, updated_at = CURRENT_TIMESTAMP
            WHERE id = ?
        ''', values)
        await db.commit()

# Архивация задачи (меняем статус)
async def archive_task(task_id: int):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute('''
            UPDATE tasks
            SET status = 'archived', updated_at = CURRENT_TIMESTAMP
            WHERE id = ?
        ''', (task_id,))
        await db.commit()

# Получение архивированных задач пользователя
async def get_archive_tasks(user_id: int):
    async with aiosqlite.connect(DB_PATH) as db:
        db.row_factory = aiosqlite.Row
        cursor = await db.execute('''
            SELECT id, title, description, deadline, status
            FROM tasks
            WHERE status = 'archived' AND user_id = ?
            ORDER BY deadline DESC
        ''', (user_id,))
        rows = await cursor.fetchall()
        return [dict(row) for row in rows]

# Удаление задачи из базы
async def delete_task(task_id: int):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute('''
            DELETE FROM tasks
            WHERE id = ?
        ''', (task_id,))
        await db.commit()

# Получение задач для которых нужно отправить напоминание
async def get_tasks_for_reminders():
    async with aiosqlite.connect(DB_PATH) as db:
        db.row_factory = aiosqlite.Row
        cursor = await db.execute('''
            SELECT id, user_id, title, description, deadline, remind_before, status
            FROM tasks
            WHERE status = 'active'
                AND deadline IS NOT NULL
                AND remind_before IS NOT NULL
                AND datetime(deadline, '-' || remind_before || ' minutes') <= datetime('now')
        ''')
        rows = await cursor.fetchall()
        return [dict(row) for row in rows]