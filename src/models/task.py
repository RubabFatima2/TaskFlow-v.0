"""Task model for todo application."""
from dataclasses import dataclass


@dataclass
class Task:
    """Represents a todo task.

    Attributes:
        id: Unique identifier for the task
        description: Task description text
        completed: Whether the task is completed (default: False)
    """
    id: int
    description: str
    completed: bool = False
