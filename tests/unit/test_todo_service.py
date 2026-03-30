"""Tests for TodoService."""
import pytest
from src.services.todo_service import TodoService
from src.models.task import Task


def test_todo_service_initialization() -> None:
    """Test TodoService initializes with empty storage."""
    service = TodoService()
    assert len(service.tasks) == 0
    assert service.next_id == 1


def test_todo_service_empty_tasks() -> None:
    """Test getting tasks from empty service."""
    service = TodoService()
    tasks = service.get_all_tasks()
    assert tasks == []


# User Story 1 Tests - Add Task
def test_add_task_success() -> None:
    """Test adding a valid task."""
    service = TodoService()
    success, msg, task_id = service.add_task("Buy groceries")

    assert success is True
    assert task_id == 1
    assert "successfully" in msg.lower()
    assert len(service.tasks) == 1
    assert service.next_id == 2


def test_add_task_empty_description() -> None:
    """Test adding task with empty description fails."""
    service = TodoService()
    success, msg, task_id = service.add_task("")

    assert success is False
    assert task_id is None
    assert "cannot be empty" in msg.lower()
    assert len(service.tasks) == 0


def test_add_task_whitespace_description() -> None:
    """Test adding task with whitespace-only description fails."""
    service = TodoService()
    success, msg, task_id = service.add_task("   ")

    assert success is False
    assert task_id is None
    assert "cannot be empty" in msg.lower()


def test_add_task_too_long() -> None:
    """Test adding task with description over 500 chars fails."""
    service = TodoService()
    long_desc = "x" * 501
    success, msg, task_id = service.add_task(long_desc)

    assert success is False
    assert task_id is None
    assert "too long" in msg.lower()


def test_add_task_increments_id() -> None:
    """Test that task IDs increment correctly."""
    service = TodoService()
    _, _, id1 = service.add_task("Task 1")
    _, _, id2 = service.add_task("Task 2")
    _, _, id3 = service.add_task("Task 3")

    assert id1 == 1
    assert id2 == 2
    assert id3 == 3


def test_add_task_trims_whitespace() -> None:
    """Test that task description is trimmed."""
    service = TodoService()
    success, msg, task_id = service.add_task("  Buy milk  ")

    assert success is True
    task = service.tasks[task_id]
    assert task.description == "Buy milk"


# User Story 1 Tests - Get All Tasks
def test_get_all_tasks_single() -> None:
    """Test getting a single task."""
    service = TodoService()
    service.add_task("Task 1")

    tasks = service.get_all_tasks()
    assert len(tasks) == 1
    assert tasks[0].description == "Task 1"
    assert tasks[0].completed is False


def test_get_all_tasks_multiple() -> None:
    """Test getting multiple tasks."""
    service = TodoService()
    service.add_task("Task 1")
    service.add_task("Task 2")
    service.add_task("Task 3")

    tasks = service.get_all_tasks()
    assert len(tasks) == 3
    assert tasks[0].id == 1
    assert tasks[1].id == 2
    assert tasks[2].id == 3


# User Story 2 Tests - Mark Complete
def test_mark_complete_success() -> None:
    """Test marking a task as complete."""
    service = TodoService()
    service.add_task("Task 1")

    success, msg = service.mark_complete(1)

    assert success is True
    assert "complete" in msg.lower()
    assert service.tasks[1].completed is True


def test_mark_complete_invalid_id() -> None:
    """Test marking non-existent task fails."""
    service = TodoService()
    service.add_task("Task 1")

    success, msg = service.mark_complete(999)

    assert success is False
    assert "not found" in msg.lower()
    assert "999" in msg


def test_mark_complete_already_complete() -> None:
    """Test marking already completed task fails."""
    service = TodoService()
    service.add_task("Task 1")
    service.mark_complete(1)

    success, msg = service.mark_complete(1)

    assert success is False
    assert "already complete" in msg.lower()


# User Story 3 Tests - Update Task
def test_update_task_success() -> None:
    """Test updating a task description."""
    service = TodoService()
    service.add_task("Buy milk")

    success, msg = service.update_task(1, "Buy milk and eggs")

    assert success is True
    assert "updated" in msg.lower()
    assert service.tasks[1].description == "Buy milk and eggs"


def test_update_task_invalid_id() -> None:
    """Test updating non-existent task fails."""
    service = TodoService()

    success, msg = service.update_task(999, "New description")

    assert success is False
    assert "not found" in msg.lower()


def test_update_task_empty_description() -> None:
    """Test updating with empty description fails."""
    service = TodoService()
    service.add_task("Task 1")

    success, msg = service.update_task(1, "")

    assert success is False
    assert "cannot be empty" in msg.lower()


# User Story 4 Tests - Delete Task
def test_delete_task_success() -> None:
    """Test deleting a task."""
    service = TodoService()
    service.add_task("Task 1")

    success, msg = service.delete_task(1)

    assert success is True
    assert "deleted" in msg.lower()
    assert 1 not in service.tasks


def test_delete_task_invalid_id() -> None:
    """Test deleting non-existent task fails."""
    service = TodoService()

    success, msg = service.delete_task(999)

    assert success is False
    assert "not found" in msg.lower()


def test_delete_task_id_not_reused() -> None:
    """Test that deleted task IDs are not reused."""
    service = TodoService()
    service.add_task("Task 1")
    service.add_task("Task 2")
    service.delete_task(1)

    # Add new task - should get ID 3, not 1
    _, _, new_id = service.add_task("Task 3")
    assert new_id == 3
    assert 1 not in service.tasks

