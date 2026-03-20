import uuid
from typing import List
from datetime import datetime
from app.models.task import Task


class User:
    def __init__(self, name: str, email: str):
        self.id = str(uuid.uuid4())
        self.name = name
        self.email = email
        self.tasks: List[Task] = []

    def create_task(
        self,
        title: str,
        deadline: datetime,
        priority: int = 1,
        tags: List[str] = None
    ) -> Task:
        task = Task(title, deadline, priority, tags)
        self.tasks.append(task)
        return task

    def get_tasks(self) -> List[Task]:
        return self.tasks

    def get_pending_tasks(self) -> List[Task]:
        return [task for task in self.tasks if task.status == "PENDING"]

    def get_completed_tasks(self) -> List[Task]:
        return [task for task in self.tasks if task.status == "COMPLETED"]

    def __repr__(self):
        return f"User(id={self.id}, name={self.name})"
