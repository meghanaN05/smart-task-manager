from datetime import datetime
import uuid
from typing import List


class Task:
    def __init__(
        self,
        title: str,
        deadline: datetime,
        priority: int = 1,
        tags: List[str] = None
    ):
        self.id = str(uuid.uuid4())
        self.title = title
        self.deadline = deadline
        self.priority = priority
        self.status = "PENDING"
        self.tags = tags if tags else []
        self.created_at = datetime.now()

    def update_priority(self, new_priority: int):
        self.priority = new_priority

    def mark_complete(self):
        self.status = "COMPLETED"

    def is_overdue(self) -> bool:
        return datetime.now() > self.deadline and self.status != "COMPLETED"

    def __repr__(self):
        return (
            f"Task(id={self.id}, title={self.title}, "
            f"priority={self.priority}, status={self.status})"
        )
