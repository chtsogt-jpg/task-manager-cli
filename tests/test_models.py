import sqlite3
import unittest
from unittest.mock import patch

import task_manager.db as db

# Shared in-memory database URI so multiple connections share state
TEST_DB = "file:testdb?mode=memory&cache=shared"


def make_test_connection():
    """Return a connection to the shared in-memory test database."""
    conn = sqlite3.connect(TEST_DB, uri=True)
    conn.row_factory = sqlite3.Row
    return conn


class TestTaskModels(unittest.TestCase):
    def setUp(self):
        """Create schema and patch get_connection for each test."""
        # Keep one connection alive so the in-memory DB persists
        self._keeper = sqlite3.connect(TEST_DB, uri=True)
        self._keeper.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                priority TEXT DEFAULT 'medium',
                due_date TEXT,
                completed INTEGER DEFAULT 0,
                created_at TEXT DEFAULT (datetime('now', 'localtime'))
            )
        """)
        self._keeper.execute("DELETE FROM tasks")
        self._keeper.commit()

        self.patcher = patch.object(db, "get_connection", side_effect=make_test_connection)
        self.patcher.start()

        from task_manager.models import (
            add_task, get_all_tasks, get_task,
            complete_task, delete_task, search_tasks,
        )
        self.add_task = add_task
        self.get_all_tasks = get_all_tasks
        self.get_task = get_task
        self.complete_task = complete_task
        self.delete_task = delete_task
        self.search_tasks = search_tasks

    def tearDown(self):
        self.patcher.stop()
        self._keeper.close()

    def test_add_task_returns_id(self):
        task_id = self.add_task("Test task")
        self.assertIsInstance(task_id, int)
        self.assertGreater(task_id, 0)

    def test_add_task_with_priority(self):
        task_id = self.add_task("Urgent task", priority="high")
        task = self.get_task(task_id)
        self.assertEqual(task["priority"], "high")

    def test_add_task_with_due_date(self):
        task_id = self.add_task("Due soon", due_date="2026-04-01")
        task = self.get_task(task_id)
        self.assertEqual(task["due_date"], "2026-04-01")

    def test_get_all_tasks(self):
        self.add_task("Task 1")
        self.add_task("Task 2")
        tasks = self.get_all_tasks()
        self.assertEqual(len(tasks), 2)

    def test_get_all_tasks_filter_status(self):
        id1 = self.add_task("Task 1")
        self.add_task("Task 2")
        self.complete_task(id1)
        done = self.get_all_tasks(status="done")
        pending = self.get_all_tasks(status="pending")
        self.assertEqual(len(done), 1)
        self.assertEqual(len(pending), 1)

    def test_get_all_tasks_filter_priority(self):
        self.add_task("High", priority="high")
        self.add_task("Low", priority="low")
        high_tasks = self.get_all_tasks(priority="high")
        self.assertEqual(len(high_tasks), 1)
        self.assertEqual(high_tasks[0]["title"], "High")

    def test_complete_task(self):
        task_id = self.add_task("Complete me")
        result = self.complete_task(task_id)
        self.assertTrue(result)
        task = self.get_task(task_id)
        self.assertEqual(task["completed"], 1)

    def test_complete_nonexistent_task(self):
        result = self.complete_task(9999)
        self.assertFalse(result)

    def test_delete_task(self):
        task_id = self.add_task("Delete me")
        result = self.delete_task(task_id)
        self.assertTrue(result)
        task = self.get_task(task_id)
        self.assertIsNone(task)

    def test_delete_nonexistent_task(self):
        result = self.delete_task(9999)
        self.assertFalse(result)

    def test_search_tasks(self):
        self.add_task("Buy groceries")
        self.add_task("Buy new shoes")
        self.add_task("Clean room")
        results = self.search_tasks("Buy")
        self.assertEqual(len(results), 2)

    def test_search_no_results(self):
        self.add_task("Something")
        results = self.search_tasks("nonexistent")
        self.assertEqual(len(results), 0)


if __name__ == "__main__":
    unittest.main()
