import threading
import time
from app.models.task import Task


class CalendarService:
    def sync_task(self, task: Task):
        # simulate API delay
        print(f"[CALENDAR] Syncing task '{task.title}'...")
        time.sleep(2)
        print(f"[CALENDAR] Task '{task.title}' synced successfully!")

    def async_sync(self, task: Task):
        thread = threading.Thread(
            target=self.sync_task,
            args=(task,)
        )
        thread.start()
