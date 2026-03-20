from datetime import datetime, timedelta
from app.models.user import User

# Create user
user = User("Meghana", "meghana@email.com")

# Create tasks
task1 = user.create_task(
    "Study DSA",
    datetime.now() + timedelta(hours=2),
    priority=2,
    tags=["coding", "cp"]
)

task2 = user.create_task(
    "Go to gym",
    datetime.now() + timedelta(hours=5),
    priority=1
)

# Print tasks
print("All Tasks:")
print(user.get_tasks())

# Mark one complete
task1.mark_complete()

print("\nCompleted Tasks:")
print(user.get_completed_tasks())
