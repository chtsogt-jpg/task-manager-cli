from task_manager.db import get_connection


def add_task(title):
    """Add a new task and return its ID."""
    conn = get_connection()
    cursor = conn.execute(
        "INSERT INTO tasks (title) VALUES (?)",
        (title,)
    )
    task_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return task_id


def get_all_tasks():
    """Return all tasks as a list of dicts."""
    conn = get_connection()
    rows = conn.execute("SELECT * FROM tasks ORDER BY created_at DESC").fetchall()
    conn.close()
    return [dict(row) for row in rows]


def get_task(task_id):
    """Return a single task by ID, or None."""
    conn = get_connection()
    row = conn.execute("SELECT * FROM tasks WHERE id = ?", (task_id,)).fetchone()
    conn.close()
    return dict(row) if row else None


def complete_task(task_id):
    """Mark a task as completed. Returns True if task exists."""
    conn = get_connection()
    cursor = conn.execute(
        "UPDATE tasks SET completed = 1 WHERE id = ?",
        (task_id,)
    )
    conn.commit()
    conn.close()
    return cursor.rowcount > 0


def delete_task(task_id):
    """Delete a task by ID. Returns True if task existed."""
    conn = get_connection()
    cursor = conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    conn.commit()
    conn.close()
    return cursor.rowcount > 0
