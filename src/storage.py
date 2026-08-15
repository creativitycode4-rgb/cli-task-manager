# src/storage.py
import json
from pathlib import Path
from .models import Task

TASKS_FILE = Path('tasks.json')

def load_tasks() -> list[Task]:
    if not TASKS_FILE.exists():
        return []
    try:
        with open(TASKS_FILE, 'r', encoding='utf-8') as f:
            raw = json.load(f)
    except json.JSONDecodeError:
        return []
    return [Task.from_dict(t) for t in raw]

def save_tasks(tasks: list[Task]) -> None:
    with open(TASKS_FILE, 'w', encoding='utf-8') as f:
        json.dump([t.to_dict() for t in tasks], f, ensure_ascii=False, indent=2)
