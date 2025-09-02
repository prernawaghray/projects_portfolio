"""Business logic + repository (for now).

We keep storage behind a small interface so we can swap JSON with SQLite later.
"""
import json
from pathlib import Path
from typing import List # helps with explicit type checking hints
from .models import Task

TASK_FILE = Path("tasks.json")

class TaskRepository:
    def load(self) -> List[Task]: # returning list type of Task object
        if not TASK_FILE.exists(): # if the file does not exist then return an empty list
            return []
        try:
            data = json.loads(TASK_FILE.read_text(encoding="utf-8"))
            return [Task(**obj) for obj in data]
        except json.JSONDecodeError:
            return []

    def save(self, tasks: List[Task]) -> None:
        payload = [t.__dict__ for t in tasks] # converting the task 't' from Task object to dictionary
        # to be stored in json file
        TASK_FILE.write_text(json.dumps(payload, indent=2), encoding="utf-8")

class TaskService:
    def __init__(self, repo: TaskRepository | None = None): # allows passing a custom repository
        # if repo is None creates a default TaskRepository
        self.repo = repo or TaskRepository()
        """
        repo: TaskRepository | None = None: This parameter allows you to optionally pass in a TaskRepository object. 
        The | symbol (introduced in Python 3.10) is a modern type hint that means the repo can be either a 
        TaskRepository object or None.
        self.repo = repo or TaskRepository(): This line is a concise way to handle the optional repo parameter. 
        If a repo is passed in, it uses that one. If repo is None (meaning no repository was provided), 
        it creates a new, default TaskRepository instance. 
        This is a form of dependency injection, a design pattern where a class receives the objects it 
        depends on rather than creating them itself.
        """

    def add_task(self, title: str) -> Task: # returns a Task object
        tasks = self.repo.load()
        task = Task(title=title)
        tasks.append(task)
        self.repo.save(tasks)
        return task

    def list_tasks(self) -> List[Task]: # returns a list of tasks of type - Task object
        return self.repo.load()

    def mark_done(self, task_id: str) -> bool:
        tasks = self.repo.load()
        hit = False
        for t in tasks:
            if t.id == task_id:
                t.completed = True
                hit = True
                break
        if hit:
            self.repo.save(tasks)
        return hit

    def delete_task(self, task_id: str) -> bool:
        tasks = self.repo.load()
        new_tasks = [t for t in tasks if t.id != task_id] # creating a new tasks list without the task required to be deleted
        changed = len(new_tasks) != len(tasks) # verifying if the length of new tasks list is different from the original tasks list
        if changed: # if the length is different then save the new tasks list to repo
            self.repo.save(new_tasks)
        return changed # return whatever is the status
