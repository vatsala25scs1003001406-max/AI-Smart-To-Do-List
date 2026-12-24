
import sqlite3

def connect_db():
    return sqlite3.connect("tasks.db")


def create_table():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            task TEXT NOT NULL,
            completed INTEGER DEFAULT 0
        )
    """)

    cursor.execute("PRAGMA table_info(tasks)")
    columns = [column[1] for column in cursor.fetchall()]

    if "category" not in columns:
        cursor.execute(
            "ALTER TABLE tasks ADD COLUMN category TEXT DEFAULT 'Uncategorized'"
        )

    if "priority" not in columns:
        cursor.execute(
            "ALTER TABLE tasks ADD COLUMN priority TEXT DEFAULT 'Medium'"
        )

    if "deadline" not in columns:
        cursor.execute(
            "ALTER TABLE tasks ADD COLUMN deadline TEXT"
        )

    conn.commit()
    conn.close()


def add_task(task, category, priority, deadline):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO tasks (task, category, priority, deadline)
        VALUES (?, ?, ?, ?)
    """, (task, category, priority, deadline))

    conn.commit()
    conn.close()


def get_tasks():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM tasks")
    tasks = cursor.fetchall()

    conn.close()
    return tasks


def update_task(task_id, status):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE tasks SET completed = ? WHERE id = ?",
        (status, task_id)
    )

    conn.commit()
    conn.close()


def delete_task(task_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM tasks WHERE id = ?",
        (task_id,)
    )

    conn.commit()
    conn.close()

def edit_task(task_id, new_task):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE tasks SET task = ? WHERE id = ?",
        (new_task, task_id)
    )

    conn.commit()
    conn.close()