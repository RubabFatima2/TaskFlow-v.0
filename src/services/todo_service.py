"""TodoService for managing tasks."""
from src.models.task import Task
from src.cli.validators import validate_description, validate_task_id


class TodoService:
    """Service for managing todo tasks.

    Attributes:
        tasks: Dictionary mapping task IDs to Task objects
        next_id: Counter for generating unique task IDs
    """

    def __init__(self) -> None:
        """Initialize TodoService with empty storage."""
        self.tasks: dict[int, Task] = {}
        self.next_id: int = 1

    def add_task(self, description: str) -> tuple[bool, str, int | None]:
        """Add a new task.

        Args:
            description: Task description text

        Returns:
            Tuple of (success, message, task_id)
        """
        # Trim whitespace
        description = description.strip()

        # Validate description
        is_valid, error = validate_description(description)
        if not is_valid:
            return (False, error, None)

        # Create task
        task = Task(id=self.next_id, description=description, completed=False)
        self.tasks[self.next_id] = task

        # Increment ID counter
        task_id = self.next_id
        self.next_id += 1

        return (True, "Task added successfully", task_id)

    def get_all_tasks(self) -> list[Task]:
        """Get all tasks.

        Returns:
            List of all tasks, ordered by ID
        """
        return list(self.tasks.values())

    def mark_complete(self, task_id: int) -> tuple[bool, str]:
        """Mark a task as complete.

        Args:
            task_id: Task identifier

        Returns:
            Tuple of (success, message)
        """
        # Validate task ID exists
        is_valid, error = validate_task_id(task_id, self.tasks)
        if not is_valid:
            return (False, error)

        # Check if already complete
        task = self.tasks[task_id]
        if task.completed:
            return (False, f"Task {task_id} is already complete")

        # Mark as complete
        task.completed = True
        return (True, "Task marked as complete")

    def update_task(self, task_id: int, new_description: str) -> tuple[bool, str]:
        """Update a task's description.

        Args:
            task_id: Task identifier
            new_description: New description text

        Returns:
            Tuple of (success, message)
        """
        # Validate task ID exists
        is_valid, error = validate_task_id(task_id, self.tasks)
        if not is_valid:
            return (False, error)

        # Trim and validate new description
        new_description = new_description.strip()
        is_valid, error = validate_description(new_description)
        if not is_valid:
            return (False, error)

        # Update description
        self.tasks[task_id].description = new_description
        return (True, "Task updated successfully")

    def delete_task(self, task_id: int) -> tuple[bool, str]:
        """Delete a task.

        Args:
            task_id: Task identifier

        Returns:
            Tuple of (success, message)
        """
        # Validate task ID exists
        is_valid, error = validate_task_id(task_id, self.tasks)
        if not is_valid:
            return (False, error)

        # Delete task
        del self.tasks[task_id]
        return (True, "Task deleted successfully")
