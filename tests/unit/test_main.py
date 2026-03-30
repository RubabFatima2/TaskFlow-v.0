"""Tests for main entry point."""
import pytest
from unittest.mock import Mock, patch, MagicMock
import sys
from src.main import main


class TestMain:
    """Tests for main function."""

    @patch('src.main.run_menu')
    @patch('src.main.TodoService')
    @patch('sys.argv', ['main.py'])
    def test_main_normal_execution(self, mock_service_class, mock_run_menu):
        """Test normal execution without arguments."""
        mock_service = Mock()
        mock_service_class.return_value = mock_service

        main()

        mock_service_class.assert_called_once()
        mock_run_menu.assert_called_once_with(mock_service)

    @patch('sys.argv', ['main.py', '--help'])
    def test_main_help_flag(self, capsys):
        """Test --help flag."""
        with pytest.raises(SystemExit) as exc_info:
            main()

        assert exc_info.value.code == 0
        captured = capsys.readouterr()
        assert "Todo App - Interactive task manager" in captured.out
        assert "Usage: python -m src.main" in captured.out

    @patch('sys.argv', ['main.py', '-h'])
    def test_main_help_short_flag(self, capsys):
        """Test -h flag."""
        with pytest.raises(SystemExit) as exc_info:
            main()

        assert exc_info.value.code == 0
        captured = capsys.readouterr()
        assert "Todo App - Interactive task manager" in captured.out

    @patch('sys.argv', ['main.py', '--version'])
    def test_main_version_flag(self, capsys):
        """Test --version flag."""
        with pytest.raises(SystemExit) as exc_info:
            main()

        assert exc_info.value.code == 0
        captured = capsys.readouterr()
        assert "todo-app 0.1.0" in captured.out

    @patch('sys.argv', ['main.py', '-v'])
    def test_main_version_short_flag(self, capsys):
        """Test -v flag."""
        with pytest.raises(SystemExit) as exc_info:
            main()

        assert exc_info.value.code == 0
        captured = capsys.readouterr()
        assert "todo-app 0.1.0" in captured.out

    @patch('sys.argv', ['main.py', '--unknown'])
    def test_main_unknown_flag(self, capsys):
        """Test unknown flag."""
        with pytest.raises(SystemExit) as exc_info:
            main()

        assert exc_info.value.code == 1
        captured = capsys.readouterr()
        assert "Unknown option: --unknown" in captured.err
        assert "Use --help for usage information" in captured.err

    @patch('src.main.run_menu', side_effect=KeyboardInterrupt)
    @patch('src.main.TodoService')
    @patch('sys.argv', ['main.py'])
    def test_main_keyboard_interrupt(self, mock_service_class, mock_run_menu, capsys):
        """Test KeyboardInterrupt handling."""
        mock_service = Mock()
        mock_service_class.return_value = mock_service

        with pytest.raises(SystemExit) as exc_info:
            main()

        assert exc_info.value.code == 0
        captured = capsys.readouterr()
        assert "Exiting..." in captured.out

    @patch('src.main.run_menu', side_effect=EOFError)
    @patch('src.main.TodoService')
    @patch('sys.argv', ['main.py'])
    def test_main_eof_error(self, mock_service_class, mock_run_menu, capsys):
        """Test EOFError handling."""
        mock_service = Mock()
        mock_service_class.return_value = mock_service

        with pytest.raises(SystemExit) as exc_info:
            main()

        assert exc_info.value.code == 0
        captured = capsys.readouterr()
        assert "Exiting..." in captured.out

    @patch('src.main.run_menu', side_effect=Exception("Test error"))
    @patch('src.main.TodoService')
    @patch('sys.argv', ['main.py'])
    def test_main_generic_exception(self, mock_service_class, mock_run_menu, capsys):
        """Test generic exception handling."""
        mock_service = Mock()
        mock_service_class.return_value = mock_service

        with pytest.raises(SystemExit) as exc_info:
            main()

        assert exc_info.value.code == 1
        captured = capsys.readouterr()
        assert "Error: Test error" in captured.err

    @patch('src.main.TodoService', side_effect=Exception("Service init error"))
    @patch('sys.argv', ['main.py'])
    def test_main_service_init_error(self, mock_service_class, capsys):
        """Test exception during service initialization."""
        with pytest.raises(SystemExit) as exc_info:
            main()

        assert exc_info.value.code == 1
        captured = capsys.readouterr()
        assert "Error: Service init error" in captured.err
