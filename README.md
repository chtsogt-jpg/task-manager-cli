# Task Manager CLI

A command-line task management tool built with Python, Click, and SQLite.

## Features

- Add, list, complete, and delete tasks
- Task priorities (high / medium / low) with color-coded output
- Due dates with overdue highlighting
- Filter tasks by status or priority
- Sort by date, priority, or due date
- Search tasks by title
- Persistent storage with SQLite

## Setup

```bash
pip install -e .
```

## Usage

```bash
# Add tasks
task add "Buy groceries"
task add "Finish homework" --priority high --due 2026-04-01
task add "Clean room" --priority low

# List all tasks
task list

# Filter and sort
task list --filter pending
task list --priority high
task list --sort due

# Complete a task
task complete 1

# Search tasks
task search "homework"

# Delete a task
task delete 2
```

## Running Tests

```bash
python -m pytest tests/ -v
```

## Project Structure

```
task_manager/
  cli.py      - Click commands (UI layer)
  db.py       - SQLite connection and schema
  models.py   - CRUD operations (data layer)
  utils.py    - Color formatting and display helpers
tests/
  test_models.py - Unit tests for all CRUD operations
```

## Dependencies

- Python 3.8+
- Click
