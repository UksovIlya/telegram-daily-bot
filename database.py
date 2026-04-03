import aiosqlite
from datetime import datetime

DB_PATH = "tasks.db"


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


async def add_task(user_id: int, title: str, description: str = None, 
                   deadline: str = None, remind_before: int = None):
    async with aiosqlite.connect(DB_PATH) as db:
        cursor = await db.execute('''
            INSERT INTO tasks (user_id, title, description, deadline, remind_before)
            VALUES (?, ?, ?, ?, ?)
        ''', (user_id, title, description, deadline, remind_before))
        await db.commit()
        return cursor.lastrowid


# === Исправленная функция для планировщика ===
async def get_active_tasks_for_scheduler():
    """Возвращает все активные задачи с дедлайном для планирования"""
    async with aiosqlite.connect(DB_PATH) as db:
        db.row_factory = aiosqlite.Row
        cursor = await db.execute('''
            SELECT id, user_id, title, description, deadline, remind_before
            FROM tasks
            WHERE status = 'active'
              AND deadline IS NOT NULL
              AND remind_before IS NOT NULL
        ''')
        rows = await cursor.fetchall()
        return [dict(row) for row in rows]


# Остальные функции без изменений (get_active_tasks, get_archive_tasks и т.д.)
async def get_active_tasks(user_id: int):
    async with aiosqlite.connect(DB_PATH) as db:
        db.row_factory = aiosqlite.Row
        cursor = await db.execute('''
            SELECT id, title, description, deadline, remind_before
            FROM tasks
            WHERE status = 'active' AND user_id = ?
            ORDER BY deadline
        ''', (user_id,))
        rows = await cursor.fetchall()
        return [dict(row) for row in rows]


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


async def archive_task(task_id: int):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute('''
            UPDATE tasks
            SET status = 'archived', updated_at = CURRENT_TIMESTAMP
            WHERE id = ?
        ''', (task_id,))
        await db.commit()


async def delete_task(task_id: int):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute('DELETE FROM tasks WHERE id = ?', (task_id,))
        await db.commit()


async def update_task(task_id: int, **kwargs):
    pass  