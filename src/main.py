"""Main entry point for todo application."""
import sys
from src.cli.menu import run_menu
from src.services.todo_service import TodoService


def main() -> None:
    """Main entry point."""
    try:
        # Handle command-line flags
        if len(sys.argv) > 1:
            if sys.argv[1] in ['--help', '-h']:
                print("Todo App - Interactive task manager")
                print("Usage: python -m src.main")
                print("Run without arguments to start interactive menu")
                sys.exit(0)
            elif sys.argv[1] in ['--version', '-v']:
                print("todo-app 0.1.0")
                sys.exit(0)
            else:
                print(f"Unknown option: {sys.argv[1]}", file=sys.stderr)
                print("Use --help for usage information", file=sys.stderr)
                sys.exit(1)

        # Start interactive menu
        service = TodoService()
        run_menu(service)

    except KeyboardInterrupt:
        print("\n\nExiting...")
        sys.exit(0)
    except EOFError:
        print("\n\nExiting...")
        sys.exit(0)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
