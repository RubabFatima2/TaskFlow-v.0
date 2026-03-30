"""Tests for Task model."""
import pytest
from src.models.task import Task


def test_task_creation() -> None:
    """Test creating a task with all fields."""
    task = Task(id=1, description="Buy groceries", completed=False)
    assert task.id == 1
    assert task.description == "Buy groceries"
    assert task.completed is False


def test_task_default_completed() -> None:
    """Test that completed defaults to False."""
    task = Task(id=1, description="Test task")
    assert task.completed is False


def test_task_completed_true() -> None:
    """Test creating a completed task."""
    task = Task(id=2, description="Done task", completed=True)
    assert task.completed is True


def test_task_with_unicode() -> None:
    """Test task with unicode characters."""
    task = Task(id=3, description="Buy 🥛 and 🍞")
    assert task.description == "Buy 🥛 and 🍞"
