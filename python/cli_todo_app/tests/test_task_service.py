from cli_todo_app.todo.models import Task
from cli_todo_app.todo.services import TaskService, TaskRepository
from pathlib import Path
import json

class TmpRepo(TaskRepository):
    def __init__(self, path: Path):
        self.path = path

    def load(self):
        if not self.path.exists():
            return []
        try:
            data = json.loads(self.path.read_text(encoding="utf-8"))
            return [Task(**obj) for obj in data]
        except json.JSONDecodeError:
            return []

    def save(self, tasks):
        payload = [t.__dict__ for t in tasks]
        self.path.write_text(json.dumps(payload, indent=2), encoding="utf-8")

def test_add_and_list(tmp_path):
    repo = TmpRepo(tmp_path / "tasks.json")
    svc = TaskService(repo)
    t = svc.add_task("Learn patterns")
    assert t.title == "Learn patterns"
    items = svc.list_tasks()
    assert len(items) == 1
    assert items[0].title == "Learn patterns"

def test_done_and_delete(tmp_path):
    repo = TmpRepo(tmp_path / "tasks.json")
    svc = TaskService(repo)
    t = svc.add_task("X")
    assert svc.mark_done(t.id) is True
    items = svc.list_tasks()
    assert items[0].completed is True
    assert svc.delete_task(t.id) is True
    assert svc.list_tasks() == []
