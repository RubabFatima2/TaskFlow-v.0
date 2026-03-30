"""Tests for input validators."""
import pytest
from src.cli.validators import validate_description, validate_task_id, get_integer_input


def test_validate_description_success() -> None:
    """Test valid description passes."""
    is_valid, error = validate_description("Buy groceries")
    assert is_valid is True
    assert error == ""


def test_validate_description_empty() -> None:
    """Test empty description fails."""
    is_valid, error = validate_description("")
    assert is_valid is False
    assert "cannot be empty" in error.lower()


def test_validate_description_whitespace_only() -> None:
    """Test whitespace-only description fails."""
    is_valid, error = validate_description("   ")
    assert is_valid is False
    assert "cannot be empty" in error.lower()


def test_validate_description_too_long() -> None:
    """Test description over 500 characters fails."""
    long_desc = "x" * 501
    is_valid, error = validate_description(long_desc)
    assert is_valid is False
    assert "too long" in error.lower()


def test_validate_description_max_length() -> None:
    """Test description at exactly 500 characters passes."""
    max_desc = "x" * 500
    is_valid, error = validate_description(max_desc)
    assert is_valid is True
    assert error == ""


def test_validate_task_id_exists() -> None:
    """Test valid task ID passes."""
    tasks = {1: "task1", 2: "task2"}
    is_valid, error = validate_task_id(1, tasks)
    assert is_valid is True
    assert error == ""


def test_validate_task_id_not_found() -> None:
    """Test invalid task ID fails."""
    tasks = {1: "task1", 2: "task2"}
    is_valid, error = validate_task_id(999, tasks)
    assert is_valid is False
    assert "not found" in error.lower()
    assert "999" in error
