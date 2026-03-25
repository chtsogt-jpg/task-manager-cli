from task_manager.db import get_connection


def add_task(title, priority="medium", due_date=None):
    """Add a new task and return its ID."""
    conn = get_connection()
    cursor = conn.execute(
        "INSERT INTO tasks (title, priority, due_date) VALUES (?, ?, ?)",
        (title, priority, due_date)
    )
    task_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return task_id


def get_all_tasks(status=None, priority=None, sort_by="created_at"):
    """Return tasks as a list of dicts, with optional filtering and sorting."""
    query = "SELECT * FROM tasks WHERE 1=1"
    params = []

    if status == "done":
        query += " AND completed = 1"
    elif status == "pending":
        query += " AND completed = 0"

    if priority:
        query += " AND priority = ?"
        params.append(priority)

    sort_map = {
        "created_at": "created_at DESC",
        "due": "CASE WHEN due_date IS NULL THEN 1 ELSE 0 END, due_date ASC",
        "priority": "CASE priority WHEN 'high' THEN 1 WHEN 'medium' THEN 2 WHEN 'low' THEN 3 END",
    }
    query += f" ORDER BY {sort_map.get(sort_by, 'created_at DESC')}"

    conn = get_connection()
    rows = conn.execute(query, params).fetchall()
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


def search_tasks(query):
    """Search tasks by title. Returns matching tasks."""
    conn = get_connection()
    rows = conn.execute(
        "SELECT * FROM tasks WHERE title LIKE ? ORDER BY created_at DESC",
        (f"%{query}%",)
    ).fetchall()
    conn.close()
    return [dict(row) for row in rows]
