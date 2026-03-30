# Internal API Contract: TodoService

**Feature**: 001-cli-todo-manager
**Date**: 2026-03-28
**Purpose**: Define the interface contract for todo business logic

## Overview

This document defines the internal API contract for the `TodoService` class, which encapsulates all business logic for task management. This is not a REST API - it's the internal Python interface between the CLI layer and the data layer.

---

## Class: TodoService

**Responsibility**: Manage task CRUD operations and enforce business rules.

**Storage**: In-memory dictionary of tasks.

---

## Methods

### 1. add_task

**Purpose**: Create a new task with the given description.

**Signature**:
```python
def add_task(self, description: str) -> tuple[bool, str, int | None]:
    """
    Add a new task.

    Args:
        description: Task description text

    Returns:
        (success, message, task_id)
        - success: True if task created, False if validation failed
        - message: Success confirmation or error message
        - task_id: ID of created task, or None if failed

    Examples:
        >>> service.add_task("Buy milk")
        (True, "Task added successfully", 1)

        >>> service.add_task("")
        (False, "Description cannot be empty", None)
    """
```

**Validation**:
- Description MUST NOT be empty or whitespace-only
- Description MUST NOT exceed 500 characters
- Description is trimmed of leading/trailing whitespace

**Side Effects**:
- Creates new Task with auto-generated ID
- Increments next_id counter
- Adds task to storage dictionary

**Error Cases**:
- Empty description → (False, "Description cannot be empty", None)
- Too long → (False, "Description too long (max 500 characters)", None)

---

### 2. get_all_tasks

**Purpose**: Retrieve all tasks in the system.

**Signature**:
```python
def get_all_tasks(self) -> list[Task]:
    """
    Get all tasks.

    Returns:
        List of all tasks, ordered by ID (insertion order)

    Examples:
        >>> service.get_all_tasks()
        [Task(id=1, description="Buy milk", completed=False),
         Task(id=2, description="Write code", completed=True)]

        >>> service.get_all_tasks()  # Empty list
        []
    """
```

**Validation**: None

**Side Effects**: None (read-only)

**Error Cases**: None (returns empty list if no tasks)

---

### 3. get_task

**Purpose**: Retrieve a specific task by ID.

**Signature**:
```python
def get_task(self, task_id: int) -> Task | None:
    """
    Get a task by ID.

    Args:
        task_id: Task identifier

    Returns:
        Task object if found, None if not found

    Examples:
        >>> service.get_task(1)
        Task(id=1, description="Buy milk", completed=False)

        >>> service.get_task(999)
        None
    """
```

**Validation**: None (returns None for invalid ID)

**Side Effects**: None (read-only)

**Error Cases**: Returns None if task_id not found

---

### 4. update_task

**Purpose**: Update the description of an existing task.

**Signature**:
```python
def update_task(self, task_id: int, new_description: str) -> tuple[bool, str]:
    """
    Update a task's description.

    Args:
        task_id: Task identifier
        new_description: New description text

    Returns:
        (success, message)
        - success: True if updated, False if validation failed
        - message: Success confirmation or error message

    Examples:
        >>> service.update_task(1, "Buy milk and eggs")
        (True, "Task updated successfully")

        >>> service.update_task(999, "New description")
        (False, "Task ID 999 not found")

        >>> service.update_task(1, "")
        (False, "Description cannot be empty")
    """
```

**Validation**:
- Task ID MUST exist
- New description MUST NOT be empty or whitespace-only
- New description MUST NOT exceed 500 characters
- New description is trimmed of leading/trailing whitespace

**Side Effects**:
- Updates task description in storage
- Preserves task ID and completed status

**Error Cases**:
- Task not found → (False, "Task ID {id} not found")
- Empty description → (False, "Description cannot be empty")
- Too long → (False, "Description too long (max 500 characters)")

---

### 5. delete_task

**Purpose**: Remove a task from the system.

**Signature**:
```python
def delete_task(self, task_id: int) -> tuple[bool, str]:
    """
    Delete a task.

    Args:
        task_id: Task identifier

    Returns:
        (success, message)
        - success: True if deleted, False if not found
        - message: Success confirmation or error message

    Examples:
        >>> service.delete_task(1)
        (True, "Task deleted successfully")

        >>> service.delete_task(999)
        (False, "Task ID 999 not found")
    """
```

**Validation**:
- Task ID MUST exist

**Side Effects**:
- Removes task from storage dictionary
- ID is not reused (next_id counter not decremented)

**Error Cases**:
- Task not found → (False, "Task ID {id} not found")

---

### 6. mark_complete

**Purpose**: Mark a task as completed.

**Signature**:
```python
def mark_complete(self, task_id: int) -> tuple[bool, str]:
    """
    Mark a task as complete.

    Args:
        task_id: Task identifier

    Returns:
        (success, message)
        - success: True if marked complete, False if error
        - message: Success confirmation or error message

    Examples:
        >>> service.mark_complete(1)
        (True, "Task marked as complete")

        >>> service.mark_complete(1)  # Already complete
        (False, "Task 1 is already complete")

        >>> service.mark_complete(999)
        (False, "Task ID 999 not found")
    """
```

**Validation**:
- Task ID MUST exist
- Task MUST NOT already be completed

**Side Effects**:
- Sets task.completed = True

**Error Cases**:
- Task not found → (False, "Task ID {id} not found")
- Already complete → (False, "Task {id} is already complete")

---

## Data Types

### Task

```python
from dataclasses import dataclass

@dataclass
class Task:
    """Represents a todo task."""
    id: int
    description: str
    completed: bool = False
```

---

## Usage Example

```python
# Initialize service
service = TodoService()

# Add tasks
success, msg, task_id = service.add_task("Buy groceries")
# (True, "Task added successfully", 1)

success, msg, task_id = service.add_task("Write documentation")
# (True, "Task added successfully", 2)

# View all tasks
tasks = service.get_all_tasks()
# [Task(id=1, ...), Task(id=2, ...)]

# Mark complete
success, msg = service.mark_complete(1)
# (True, "Task marked as complete")

# Update task
success, msg = service.update_task(2, "Write comprehensive documentation")
# (True, "Task updated successfully")

# Delete task
success, msg = service.delete_task(1)
# (True, "Task deleted successfully")
```

---

## Error Handling Strategy

All methods return tuples with:
1. **Success flag** (bool): True if operation succeeded
2. **Message** (str): Human-readable success/error message
3. **Optional data**: Additional return values (e.g., task_id)

**Rationale**:
- No exceptions for business logic errors (validation failures)
- Exceptions reserved for unexpected errors (system failures)
- CLI layer can directly display messages to user
- Simple pattern for testing

---

## Testing Requirements

Each method requires:
1. **Happy path test**: Valid input, successful operation
2. **Validation tests**: Each validation rule tested
3. **Edge case tests**: Empty lists, boundary values
4. **Error path tests**: Invalid IDs, duplicate operations

Minimum test coverage: 80% per constitution.

---

## Thread Safety

**Not thread-safe**: Single-threaded application, no concurrent access expected.

**Future consideration**: If multi-threading added, use locks around storage operations.

---

## Performance Characteristics

All operations are O(1) except `get_all_tasks()` which is O(n).

Expected performance with 1000 tasks:
- add_task: <1ms
- get_task: <1ms
- update_task: <1ms
- delete_task: <1ms
- mark_complete: <1ms
- get_all_tasks: <10ms

All well within <1 second requirement.
