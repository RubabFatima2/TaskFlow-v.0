"""Input validation functions for CLI."""
from typing import Any


def validate_description(description: str) -> tuple[bool, str]:
    """Validate task description.

    Args:
        description: Task description to validate

    Returns:
        Tuple of (is_valid, error_message)
    """
    if not description or not description.strip():
        return (False, "Description cannot be empty")

    if len(description) > 500:
        return (False, "Description too long (max 500 characters)")

    return (True, "")


def validate_task_id(task_id: int, tasks: dict[int, Any]) -> tuple[bool, str]:
    """Validate task ID exists.

    Args:
        task_id: Task identifier to validate
        tasks: Dictionary of tasks

    Returns:
        Tuple of (is_valid, error_message)
    """
    if task_id not in tasks:
        return (False, f"Task ID {task_id} not found")

    return (True, "")


def get_integer_input(prompt: str, min_val: int | None = None, max_val: int | None = None) -> int | None:
    """Get validated integer input from user.

    Args:
        prompt: Prompt to display to user
        min_val: Minimum allowed value (optional)
        max_val: Maximum allowed value (optional)

    Returns:
        Integer value or None if cancelled
    """
    import sys

    while True:
        try:
            value = int(input(prompt))
            if min_val is not None and value < min_val:
                print(f"Value must be >= {min_val}", file=sys.stderr)
                continue
            if max_val is not None and value > max_val:
                print(f"Value must be <= {max_val}", file=sys.stderr)
                continue
            return value
        except ValueError:
            print("Please enter a valid number.", file=sys.stderr)
        except (EOFError, KeyboardInterrupt):
            return None
