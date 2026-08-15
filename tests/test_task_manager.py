# tests/test_task_manager.py
from src.models import Task
from src.storage import save_tasks, load_tasks

def test_task_to_dict_and_back():
    original = Task(id=1, title='اختبار', priority='high')
    restored = Task.from_dict(original.to_dict())
    assert restored.priority == 'high'

def test_save_and_load_tasks(tmp_path, monkeypatch):
    monkeypatch.setattr('src.storage.TASKS_FILE', tmp_path / 'tasks.json')
    save_tasks([Task(id=1, title='مهمة تجريبية')])
    assert len(load_tasks()) == 1
