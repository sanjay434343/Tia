"""
Productivity, notes, todo list, time & date calculation tools.
"""

import time
import json
from datetime import datetime, timezone, timedelta
from pathlib import Path
import pyperclip

STORAGE_DIR = Path(__file__).resolve().parent.parent / "storage"
NOTES_FILE = STORAGE_DIR / "notes.json"
TODOS_FILE = STORAGE_DIR / "todos.json"
STORAGE_DIR.mkdir(parents=True, exist_ok=True)


def time_get_current_utc() -> dict:
    """Get current UTC time in ISO 8601 format."""
    now = datetime.now(timezone.utc)
    return {"status": "success", "utc": now.isoformat(), "message": now.strftime("%Y-%m-%d %H:%M:%S UTC")}


def time_get_local_time() -> dict:
    """Get current system local time and date."""
    now = datetime.now()
    return {"status": "success", "local_time": now.isoformat(), "message": now.strftime("%A, %B %d, %Y %I:%M:%S %p")}


def time_get_day_of_week() -> dict:
    """Get current day of the week name."""
    day = datetime.now().strftime("%A")
    return {"status": "success", "day": day, "message": day}


def time_check_leap_year(year: int = None) -> dict:
    """Check if a given year is a leap year."""
    y = int(year) if year else datetime.now().year
    is_leap = (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)
    return {"status": "success", "year": y, "is_leap_year": is_leap, "message": f"{y} is {'a leap year' if is_leap else 'not a leap year'}"}


def time_calculate_date_difference(date_str_1: str, date_str_2: str) -> dict:
    """Calculate days difference between two dates (YYYY-MM-DD)."""
    d1 = datetime.strptime(date_str_1.strip(), "%Y-%m-%d")
    d2 = datetime.strptime(date_str_2.strip(), "%Y-%m-%d")
    diff = abs((d2 - d1).days)
    return {"status": "success", "days": diff, "message": f"{diff} days apart"}


def time_add_days(date_str: str, days: int) -> dict:
    """Add days to date (YYYY-MM-DD) and return new date."""
    d = datetime.strptime(date_str.strip(), "%Y-%m-%d")
    res = d + timedelta(days=int(days))
    out = res.strftime("%Y-%m-%d")
    return {"status": "success", "result_date": out, "message": out}


def notes_save_note(title: str, content: str) -> dict:
    """Save a quick note to persistent storage."""
    notes = {}
    if NOTES_FILE.exists():
        try:
            notes = json.loads(NOTES_FILE.read_text(encoding="utf-8"))
        except Exception:
            pass
    notes[title] = {"content": content, "timestamp": datetime.now().isoformat()}
    NOTES_FILE.write_text(json.dumps(notes, indent=2), encoding="utf-8")
    return {"status": "success", "title": title, "message": f"Saved note '{title}'"}


def notes_read_all() -> dict:
    """Read all saved notes."""
    if not NOTES_FILE.exists():
        return {"status": "success", "notes": {}, "message": "No notes saved yet."}
    try:
        notes = json.loads(NOTES_FILE.read_text(encoding="utf-8"))
        return {"status": "success", "notes": notes, "message": f"{len(notes)} note(s) found"}
    except Exception as e:
        return {"status": "error", "message": f"Failed to read notes: {e}"}


def notes_delete_note(title: str) -> dict:
    """Delete a note by title."""
    if not NOTES_FILE.exists():
        return {"status": "error", "message": "No notes exist."}
    notes = json.loads(NOTES_FILE.read_text(encoding="utf-8"))
    if title in notes:
        del notes[title]
        NOTES_FILE.write_text(json.dumps(notes, indent=2), encoding="utf-8")
        return {"status": "success", "message": f"Deleted note '{title}'"}
    return {"status": "error", "message": f"Note '{title}' not found"}


def todo_add_item(task: str) -> dict:
    """Add a task to the todo list."""
    todos = []
    if TODOS_FILE.exists():
        try:
            todos = json.loads(TODOS_FILE.read_text(encoding="utf-8"))
        except Exception:
            pass
    todos.append({"task": task, "done": False, "created_at": datetime.now().isoformat()})
    TODOS_FILE.write_text(json.dumps(todos, indent=2), encoding="utf-8")
    return {"status": "success", "message": f"Added todo: '{task}'"}


def todo_list_items() -> dict:
    """List all tasks in the todo list."""
    if not TODOS_FILE.exists():
        return {"status": "success", "todos": [], "message": "Todo list is empty."}
    todos = json.loads(TODOS_FILE.read_text(encoding="utf-8"))
    return {"status": "success", "todos": todos, "message": f"{len(todos)} task(s)"}


def todo_complete_item(task_index: int) -> dict:
    """Mark a todo task as completed by index (1-based)."""
    if not TODOS_FILE.exists():
        return {"status": "error", "message": "Todo list is empty."}
    todos = json.loads(TODOS_FILE.read_text(encoding="utf-8"))
    idx = int(task_index) - 1
    if 0 <= idx < len(todos):
        todos[idx]["done"] = True
        TODOS_FILE.write_text(json.dumps(todos, indent=2), encoding="utf-8")
        return {"status": "success", "message": f"Marked task #{task_index} complete."}
    return {"status": "error", "message": f"Invalid task index {task_index}."}


def clipboard_clear() -> dict:
    """Clear clipboard contents."""
    pyperclip.copy("")
    return {"status": "success", "message": "Clipboard cleared."}


def clipboard_append(text: str) -> dict:
    """Append text to the existing clipboard content."""
    old = pyperclip.paste()
    new = old + "\n" + text if old else text
    pyperclip.copy(new)
    return {"status": "success", "message": f"Appended {len(text)} chars to clipboard."}
