# Data Model: CLI Todo Manager

**Feature**: 001-cli-todo-manager
**Date**: 2026-03-28
**Purpose**: Define data structures and validation rules

## Overview

This document defines the data model for the CLI todo manager. The application uses in-memory storage (Python data structures) with no database persistence in phase 1.

---

## Entity: Task

**Purpose**: Represents a single todo item with description and completion status.

### Attributes

| Attribute | Type | Required | Constraints | Description |
|-----------|------|----------|-------------|-------------|
| id | int | Yes | Unique, auto-increment starting at 1 | Unique identifier for the task |
| description | str | Yes | Non-empty, max 500 characters | Task description text |
| completed | bool | Yes | Default: False | Completion status |

### Validation Rules

1. **ID Assignment**:
   - Auto-generated on task creation
   - Sequential integers starting from 1
   - Never reused (even after deletion)

2. **Description**:
   - MUST NOT be empty string
   - MUST NOT be only whitespace
   - Maximum length: 500 characters
   - Supports unicode and special characters
   - Leading/trailing whitespace trimmed on input

3. **Completed Status**:
   - Boolean: True (completed) or False (incomplete)
   - Default value: False on creation
   - Can only transition False → True (no uncomplete operation in phase 1)

### State Transitions

```
[New Task] → id assigned, description set, completed=False
    ↓
[Incomplete Task] → completed=False
    ↓ (mark complete)
[Completed Task] → completed=True
    ↓ (delete)
[Deleted] → removed from storage
```

**Note**: Tasks cannot be "uncompleted" in phase 1. Once marked complete, they stay complete until deleted.

### Invariants

- Every task MUST have a unique ID
- Every task MUST have a non-empty description
- ID sequence MUST be monotonically increasing
- Completed status MUST be boolean (no null/undefined)

---

## Storage Structure

**Implementation**: In-memory Python data structures

### Primary Storage

```python
# Dictionary for O(1) lookup by ID
tasks: dict[int, Task] = {}

# Counter for ID generation
next_id: int = 1
```

**Rationale**:
- Dictionary provides O(1) lookup for get/update/delete operations
- Maintains insertion order (Python 3.7+) for consistent display
- Simple counter for ID generation
- No need for complex indexing in phase 1

### Alternative Considered

```python
# List-based storage
tasks: list[Task] = []
```

**Rejected because**:
- O(n) lookup by ID requires linear search
- Deletion creates gaps in indices
- More complex ID management
- Dictionary is simpler and faster for this use case

---

## Operations & Complexity

| Operation | Time Complexity | Space Complexity | Notes |
|-----------|----------------|------------------|-------|
| Add task | O(1) | O(1) | Append to dict, increment counter |
| Get task by ID | O(1) | O(1) | Direct dict lookup |
| Update task | O(1) | O(1) | Direct dict access |
| Delete task | O(1) | O(1) | Remove from dict |
| Mark complete | O(1) | O(1) | Update boolean field |
| List all tasks | O(n) | O(n) | Iterate dict values |

**Performance**: All operations meet <1 second requirement even with 1000 tasks.

---

## Data Validation

### Input Validation (Pre-Storage)

```python
def validate_description(description: str) -> tuple[bool, str]:
    """
    Validate task description.

    Returns:
        (is_valid, error_message)
    """
    if not description or not description.strip():
        return (False, "Description cannot be empty")

    if len(description) > 500:
        return (False, "Description too long (max 500 characters)")

    return (True, "")

def validate_task_id(task_id: int, tasks: dict[int, Task]) -> tuple[bool, str]:
    """
    Validate task ID exists.

    Returns:
        (is_valid, error_message)
    """
    if task_id not in tasks:
        return (False, f"Task ID {task_id} not found")

    return (True, "")
```

### Validation Points

1. **On Add**: Validate description before creating task
2. **On Update**: Validate description and task ID
3. **On Delete**: Validate task ID exists
4. **On Mark Complete**: Validate task ID exists

---

## Error Handling

### Error Scenarios

| Scenario | Validation | Error Message | Recovery |
|----------|------------|---------------|----------|
| Empty description | Pre-storage | "Description cannot be empty" | Prompt again |
| Description too long | Pre-storage | "Description too long (max 500 characters)" | Prompt again |
| Invalid task ID | Pre-operation | "Task ID {id} not found" | Show valid IDs |
| Already completed | Pre-operation | "Task {id} is already complete" | Return to menu |
| Empty task list | Pre-operation | "No tasks available" | Suggest adding tasks |

### Data Integrity Guarantees

- **Atomicity**: All operations complete fully or not at all (no partial updates)
- **Consistency**: All validation rules enforced before storage
- **Isolation**: Single-user, single-threaded (no concurrency issues)
- **Durability**: N/A (in-memory only, data lost on exit per spec)

---

## Example Data

```python
# Sample task storage state
tasks = {
    1: Task(id=1, description="Buy groceries", completed=False),
    2: Task(id=2, description="Write documentation", completed=True),
    3: Task(id=3, description="Review pull request", completed=False),
}
next_id = 4
```

---

## Future Considerations (Out of Scope for Phase 1)

- Task priority levels
- Due dates and reminders
- Task categories/tags
- File persistence
- Task history/audit log
- Undo/redo operations
- Uncomplete operation
- Task search/filter

These features are explicitly excluded per Principle II (YAGNI) until proven necessary.
