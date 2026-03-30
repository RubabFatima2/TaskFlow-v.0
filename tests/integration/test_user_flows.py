"""Integration tests for user flows."""
import pytest
from src.services.todo_service import TodoService


def test_add_and_view_flow() -> None:
    """Test adding a task and viewing it in the list."""
    service = TodoService()

    # Add a task
    success, msg, task_id = service.add_task("Buy groceries")
    assert success is True
    assert task_id == 1

    # View all tasks
    tasks = service.get_all_tasks()
    assert len(tasks) == 1
    assert tasks[0].id == 1
    assert tasks[0].description == "Buy groceries"
    assert tasks[0].completed is False


def test_mark_complete_flow() -> None:
    """Test adding a task, marking it complete, and verifying status."""
    service = TodoService()

    # Add a task
    service.add_task("Buy groceries")

    # View tasks - should be incomplete
    tasks = service.get_all_tasks()
    assert tasks[0].completed is False

    # Mark complete
    success, msg = service.mark_complete(1)
    assert success is True

    # View tasks again - should be complete
    tasks = service.get_all_tasks()
    assert tasks[0].completed is True


def test_update_flow() -> None:
    """Test adding a task, updating description, and verifying change."""
    service = TodoService()

    # Add a task
    service.add_task("Buy milk")

    # Update description
    success, msg = service.update_task(1, "Buy milk and eggs")
    assert success is True

    # View tasks - verify description changed
    tasks = service.get_all_tasks()
    assert tasks[0].description == "Buy milk and eggs"


def test_delete_flow() -> None:
    """Test adding multiple tasks, deleting one, and verifying removal."""
    service = TodoService()

    # Add multiple tasks
    service.add_task("Task 1")
    service.add_task("Task 2")
    service.add_task("Task 3")

    # Delete one task
    success, msg = service.delete_task(2)
    assert success is True

    # View tasks - verify task 2 is removed
    tasks = service.get_all_tasks()
    assert len(tasks) == 2
    assert tasks[0].id == 1
    assert tasks[1].id == 3
