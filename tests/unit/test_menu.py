"""Tests for CLI menu functions."""
import pytest
from unittest.mock import Mock, patch, call
from io import StringIO
from src.cli.menu import (
    display_menu,
    get_menu_choice,
    handle_add_task,
    handle_view_tasks,
    handle_mark_complete,
    handle_update_task,
    handle_delete_task,
    run_menu
)
from src.models.task import Task


class TestDisplayMenu:
    """Tests for display_menu function."""

    def test_display_menu_output(self, capsys):
        """Test that menu displays correctly."""
        display_menu()
        captured = capsys.readouterr()

        assert "=== Todo App ===" in captured.out
        assert "1. Add task" in captured.out
        assert "2. View tasks" in captured.out
        assert "3. Mark complete" in captured.out
        assert "4. Update task" in captured.out
        assert "5. Delete task" in captured.out
        assert "6. Exit" in captured.out


class TestGetMenuChoice:
    """Tests for get_menu_choice function."""

    @patch('builtins.input', return_value='1')
    def test_valid_choice(self, mock_input):
        """Test valid menu choice."""
        result = get_menu_choice()
        assert result == '1'

    @patch('builtins.input', side_effect=['invalid', '7', '3'])
    def test_invalid_then_valid_choice(self, mock_input, capsys):
        """Test invalid choices followed by valid choice."""
        result = get_menu_choice()
        assert result == '3'
        captured = capsys.readouterr()
        assert "Invalid choice" in captured.err

    @patch('builtins.input', side_effect=EOFError)
    def test_eof_error(self, mock_input):
        """Test EOFError handling."""
        with pytest.raises(SystemExit) as exc_info:
            get_menu_choice()
        assert exc_info.value.code == 0

    @patch('builtins.input', side_effect=KeyboardInterrupt)
    def test_keyboard_interrupt(self, mock_input):
        """Test KeyboardInterrupt handling."""
        with pytest.raises(SystemExit) as exc_info:
            get_menu_choice()
        assert exc_info.value.code == 0


class TestHandleAddTask:
    """Tests for handle_add_task function."""

    @patch('builtins.input', return_value='New task')
    def test_add_task_success(self, mock_input, capsys):
        """Test successful task addition."""
        service = Mock()
        service.add_task.return_value = (True, "Success", 1)

        handle_add_task(service)

        service.add_task.assert_called_once_with('New task')
        captured = capsys.readouterr()
        assert "Task added successfully (ID: 1)" in captured.out

    @patch('builtins.input', return_value='')
    def test_add_task_empty_description(self, mock_input, capsys):
        """Test adding task with empty description."""
        service = Mock()

        handle_add_task(service)

        service.add_task.assert_not_called()
        captured = capsys.readouterr()
        assert "Description cannot be empty" in captured.err

    @patch('builtins.input', return_value='Task')
    def test_add_task_failure(self, mock_input, capsys):
        """Test failed task addition."""
        service = Mock()
        service.add_task.return_value = (False, "Error message", None)

        handle_add_task(service)

        captured = capsys.readouterr()
        assert "Error message" in captured.err

    @patch('builtins.input', side_effect=EOFError)
    def test_add_task_eof(self, mock_input, capsys):
        """Test EOFError during task addition."""
        service = Mock()

        handle_add_task(service)

        captured = capsys.readouterr()
        assert "Operation cancelled" in captured.out

    @patch('builtins.input', side_effect=KeyboardInterrupt)
    def test_add_task_keyboard_interrupt(self, mock_input, capsys):
        """Test KeyboardInterrupt during task addition."""
        service = Mock()

        handle_add_task(service)

        captured = capsys.readouterr()
        assert "Operation cancelled" in captured.out


class TestHandleViewTasks:
    """Tests for handle_view_tasks function."""

    def test_view_tasks_with_tasks(self, capsys):
        """Test viewing tasks when tasks exist."""
        service = Mock()
        task1 = Task(1, "Task 1", False)
        task2 = Task(2, "Task 2", True)
        service.get_all_tasks.return_value = [task1, task2]

        handle_view_tasks(service)

        captured = capsys.readouterr()
        assert "[1] Task 1 (incomplete)" in captured.out
        assert "[2] Task 2 (complete)" in captured.out

    def test_view_tasks_empty(self, capsys):
        """Test viewing tasks when no tasks exist."""
        service = Mock()
        service.get_all_tasks.return_value = []

        handle_view_tasks(service)

        captured = capsys.readouterr()
        assert "No tasks available" in captured.out


class TestHandleMarkComplete:
    """Tests for handle_mark_complete function."""

    @patch('src.cli.menu.get_integer_input', return_value=1)
    def test_mark_complete_success(self, mock_input, capsys):
        """Test successful task completion."""
        service = Mock()
        service.get_all_tasks.return_value = [Task(1, "Task", False)]
        service.mark_complete.return_value = (True, "Task marked complete")

        handle_mark_complete(service)

        service.mark_complete.assert_called_once_with(1)
        captured = capsys.readouterr()
        assert "Task marked complete" in captured.out

    def test_mark_complete_no_tasks(self, capsys):
        """Test marking complete when no tasks exist."""
        service = Mock()
        service.get_all_tasks.return_value = []

        handle_mark_complete(service)

        captured = capsys.readouterr()
        assert "No tasks available" in captured.err

    @patch('src.cli.menu.get_integer_input', return_value=None)
    def test_mark_complete_cancelled(self, mock_input, capsys):
        """Test cancelled mark complete operation."""
        service = Mock()
        service.get_all_tasks.return_value = [Task(1, "Task", False)]

        handle_mark_complete(service)

        captured = capsys.readouterr()
        assert "Operation cancelled" in captured.out

    @patch('src.cli.menu.get_integer_input', return_value=99)
    def test_mark_complete_failure(self, mock_input, capsys):
        """Test failed mark complete operation."""
        service = Mock()
        service.get_all_tasks.return_value = [Task(1, "Task", False)]
        service.mark_complete.return_value = (False, "Task not found")

        handle_mark_complete(service)

        captured = capsys.readouterr()
        assert "Task not found" in captured.err


class TestHandleUpdateTask:
    """Tests for handle_update_task function."""

    @patch('builtins.input', return_value='Updated description')
    @patch('src.cli.menu.get_integer_input', return_value=1)
    def test_update_task_success(self, mock_int_input, mock_input, capsys):
        """Test successful task update."""
        service = Mock()
        service.get_all_tasks.return_value = [Task(1, "Task", False)]
        service.update_task.return_value = (True, "Task updated")

        handle_update_task(service)

        service.update_task.assert_called_once_with(1, 'Updated description')
        captured = capsys.readouterr()
        assert "Task updated" in captured.out

    def test_update_task_no_tasks(self, capsys):
        """Test updating when no tasks exist."""
        service = Mock()
        service.get_all_tasks.return_value = []

        handle_update_task(service)

        captured = capsys.readouterr()
        assert "No tasks available" in captured.err

    @patch('src.cli.menu.get_integer_input', return_value=None)
    def test_update_task_cancelled_at_id(self, mock_input, capsys):
        """Test cancelled update at ID input."""
        service = Mock()
        service.get_all_tasks.return_value = [Task(1, "Task", False)]

        handle_update_task(service)

        captured = capsys.readouterr()
        assert "Operation cancelled" in captured.out

    @patch('builtins.input', return_value='')
    @patch('src.cli.menu.get_integer_input', return_value=1)
    def test_update_task_empty_description(self, mock_int_input, mock_input, capsys):
        """Test update with empty description."""
        service = Mock()
        service.get_all_tasks.return_value = [Task(1, "Task", False)]

        handle_update_task(service)

        service.update_task.assert_not_called()
        captured = capsys.readouterr()
        assert "Description cannot be empty" in captured.err

    @patch('builtins.input', side_effect=EOFError)
    @patch('src.cli.menu.get_integer_input', return_value=1)
    def test_update_task_eof(self, mock_int_input, mock_input, capsys):
        """Test EOFError during update."""
        service = Mock()
        service.get_all_tasks.return_value = [Task(1, "Task", False)]

        handle_update_task(service)

        captured = capsys.readouterr()
        assert "Operation cancelled" in captured.out

    @patch('builtins.input', return_value='New desc')
    @patch('src.cli.menu.get_integer_input', return_value=99)
    def test_update_task_failure(self, mock_int_input, mock_input, capsys):
        """Test failed update operation."""
        service = Mock()
        service.get_all_tasks.return_value = [Task(1, "Task", False)]
        service.update_task.return_value = (False, "Task not found")

        handle_update_task(service)

        captured = capsys.readouterr()
        assert "Task not found" in captured.err


class TestHandleDeleteTask:
    """Tests for handle_delete_task function."""

    @patch('src.cli.menu.get_integer_input', return_value=1)
    def test_delete_task_success(self, mock_input, capsys):
        """Test successful task deletion."""
        service = Mock()
        service.get_all_tasks.return_value = [Task(1, "Task", False)]
        service.delete_task.return_value = (True, "Task deleted")

        handle_delete_task(service)

        service.delete_task.assert_called_once_with(1)
        captured = capsys.readouterr()
        assert "Task deleted" in captured.out

    def test_delete_task_no_tasks(self, capsys):
        """Test deleting when no tasks exist."""
        service = Mock()
        service.get_all_tasks.return_value = []

        handle_delete_task(service)

        captured = capsys.readouterr()
        assert "No tasks available" in captured.err

    @patch('src.cli.menu.get_integer_input', return_value=None)
    def test_delete_task_cancelled(self, mock_input, capsys):
        """Test cancelled delete operation."""
        service = Mock()
        service.get_all_tasks.return_value = [Task(1, "Task", False)]

        handle_delete_task(service)

        captured = capsys.readouterr()
        assert "Operation cancelled" in captured.out

    @patch('src.cli.menu.get_integer_input', return_value=99)
    def test_delete_task_failure(self, mock_input, capsys):
        """Test failed delete operation."""
        service = Mock()
        service.get_all_tasks.return_value = [Task(1, "Task", False)]
        service.delete_task.return_value = (False, "Task not found")

        handle_delete_task(service)

        captured = capsys.readouterr()
        assert "Task not found" in captured.err


class TestRunMenu:
    """Tests for run_menu function."""

    @patch('src.cli.menu.get_menu_choice', side_effect=['6'])
    @patch('src.cli.menu.display_menu')
    def test_run_menu_exit(self, mock_display, mock_choice, capsys):
        """Test menu exit."""
        service = Mock()

        with pytest.raises(SystemExit) as exc_info:
            run_menu(service)

        assert exc_info.value.code == 0
        captured = capsys.readouterr()
        assert "Goodbye!" in captured.out

    @patch('src.cli.menu.handle_add_task')
    @patch('src.cli.menu.get_menu_choice', side_effect=['1', '6'])
    @patch('src.cli.menu.display_menu')
    def test_run_menu_add_task(self, mock_display, mock_choice, mock_add):
        """Test menu add task option."""
        service = Mock()

        with pytest.raises(SystemExit):
            run_menu(service)

        mock_add.assert_called_once_with(service)

    @patch('src.cli.menu.handle_view_tasks')
    @patch('src.cli.menu.get_menu_choice', side_effect=['2', '6'])
    @patch('src.cli.menu.display_menu')
    def test_run_menu_view_tasks(self, mock_display, mock_choice, mock_view):
        """Test menu view tasks option."""
        service = Mock()

        with pytest.raises(SystemExit):
            run_menu(service)

        mock_view.assert_called_once_with(service)

    @patch('src.cli.menu.handle_mark_complete')
    @patch('src.cli.menu.get_menu_choice', side_effect=['3', '6'])
    @patch('src.cli.menu.display_menu')
    def test_run_menu_mark_complete(self, mock_display, mock_choice, mock_mark):
        """Test menu mark complete option."""
        service = Mock()

        with pytest.raises(SystemExit):
            run_menu(service)

        mock_mark.assert_called_once_with(service)

    @patch('src.cli.menu.handle_update_task')
    @patch('src.cli.menu.get_menu_choice', side_effect=['4', '6'])
    @patch('src.cli.menu.display_menu')
    def test_run_menu_update_task(self, mock_display, mock_choice, mock_update):
        """Test menu update task option."""
        service = Mock()

        with pytest.raises(SystemExit):
            run_menu(service)

        mock_update.assert_called_once_with(service)

    @patch('src.cli.menu.handle_delete_task')
    @patch('src.cli.menu.get_menu_choice', side_effect=['5', '6'])
    @patch('src.cli.menu.display_menu')
    def test_run_menu_delete_task(self, mock_display, mock_choice, mock_delete):
        """Test menu delete task option."""
        service = Mock()

        with pytest.raises(SystemExit):
            run_menu(service)

        mock_delete.assert_called_once_with(service)
