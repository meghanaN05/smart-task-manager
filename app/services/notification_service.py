import threading


class NotificationService:
    def send_notification(self, user, message: str):
        # simulate sending notification
        print(f"[NOTIFICATION] To {user.name}: {message}")

    def notify_async(self, user, message: str):
        thread = threading.Thread(
            target=self.send_notification,
            args=(user, message)
        )
        thread.start()
