import threading
from typing import List
from app.models.task import Task


class TaskManager:
    def __init__(self):
        self.tasks: List[Task] = []
        self.lock = threading.Lock()

    def add_task(self, task: Task):
        with self.lock:
            self.tasks.append(task)

    def remove_task(self, task_id: str):
        with self.lock:
            self.tasks = [t for t in self.tasks if t.id != task_id]

    def get_all_tasks(self) -> List[Task]:
        with self.lock:
            return list(self.tasks)

    def get_pending_tasks(self) -> List[Task]:
        with self.lock:
            return [t for t in self.tasks if t.status == "PENDING"]

    def get_completed_tasks(self) -> List[Task]:
        with self.lock:
            return [t for t in self.tasks if t.status == "COMPLETED"]

    def check_deadlines(self):
        with self.lock:
            for task in self.tasks:
                if task.is_overdue():
                    print(f"[ALERT] Task overdue: {task.title}")

    def update_task_priority(self, task_id: str, new_priority: int):
        with self.lock:
            for task in self.tasks:
                if task.id == task_id:
                    task.update_priority(new_priority)
