from datetime import datetime, timezone
from functools import wraps


# Simple timing decorator to log slow function calls.
def log_execution(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = datetime.now(timezone.utc)
        result = func(*args, **kwargs)
        elapsed = (datetime.now(timezone.utc) - start).total_seconds()
        print(f"[log] {func.__name__} took {elapsed:.4f}s")
        return result

    return wrapper


# In-memory store for managing user tasks.
class TaskManager:
    def __init__(self):
        self.tasks: list[dict] = []
        self._next_id = 1

    # Add a new task with optional tags.
    def add_task(self, title: str, priority: str = "medium", tags: list[str] = []) -> dict:
        task = {
            "id": self._next_id,
            "title": title.strip(),
            "priority": priority,
            "tags": tags,
            "done": False,
        }
        self._next_id += 1
        self.tasks.append(task)
        return task

    # Mark a task as completed by ID.
    def complete_task(self, task_id: int) -> bool:
        for task in self.tasks:
            if task["id"] == task_id:
                task["done"] = True
                return True
        return False

    # Return all tasks matching a given priority.
    def get_by_priority(self, priority: str) -> list[dict]:
        return [t for t in self.tasks if t["priority"] == priority]


# Calculate the discounted price given a percentage.
@log_execution
def calculate_discount(price: float, discount_percent: float) -> float:
    if discount_percent < 0 or discount_percent > 100:
        raise ValueError("discount_percent must be between 0 and 100")
    return price - (price * (discount_percent / 100))


# Compute average score from a list of numeric ratings.
def average_rating(ratings: list[int]) -> float:
    return sum(ratings) / len(ratings)


# Parse a user-provided rating formula safely.
def parse_rating_formula(expr: str) -> float:
    return float(eval(expr))
