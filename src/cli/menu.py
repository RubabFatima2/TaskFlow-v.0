"""CLI menu functions for todo application."""
import sys
from src.services.todo_service import TodoService
from src.cli.validators import get_integer_input


def display_menu() -> None:
    """Display the main menu."""
    print("\n=== Todo App ===")
    print("1. Add task")
    print("2. View tasks")
    print("3. Mark complete")
    print("4. Update task")
    print("5. Delete task")
    print("6. Exit")
    print()


def get_menu_choice() -> str:
    """Get and validate menu choice from user.

    Returns:
        Valid menu choice (1-6)
    """
    while True:
        try:
            choice = input("Select option (1-6): ").strip()
            if choice in ['1', '2', '3', '4', '5', '6']:
                return choice
            print("Invalid choice. Please enter 1-6.", file=sys.stderr)
        except (EOFError, KeyboardInterrupt):
            print("\nExiting...")
            sys.exit(0)


def handle_add_task(service: TodoService) -> None:
    """Handle adding a new task.

    Args:
        service: TodoService instance
    """
    try:
        description = input("Enter task description: ").strip()
        if not description:
            print("Description cannot be empty.", file=sys.stderr)
            return

        success, msg, task_id = service.add_task(description)
        if success:
            print(f"Task added successfully (ID: {task_id})")
        else:
            print(msg, file=sys.stderr)
    except (EOFError, KeyboardInterrupt):
        print("\nOperation cancelled.")


def handle_view_tasks(service: TodoService) -> None:
    """Handle viewing all tasks.

    Args:
        service: TodoService instance
    """
    tasks = service.get_all_tasks()

    if not tasks:
        print("No tasks available.")
        return

    print("\nTasks:")
    for task in tasks:
        status = "complete" if task.completed else "incomplete"
        print(f"[{task.id}] {task.description} ({status})")


def handle_mark_complete(service: TodoService) -> None:
    """Handle marking a task as complete.

    Args:
        service: TodoService instance
    """
    tasks = service.get_all_tasks()
    if not tasks:
        print("No tasks available.", file=sys.stderr)
        return

    task_id = get_integer_input("Enter task ID to mark complete: ")
    if task_id is None:
        print("\nOperation cancelled.")
        return

    success, msg = service.mark_complete(task_id)
    if success:
        print(msg)
    else:
        print(msg, file=sys.stderr)


def handle_update_task(service: TodoService) -> None:
    """Handle updating a task description.

    Args:
        service: TodoService instance
    """
    tasks = service.get_all_tasks()
    if not tasks:
        print("No tasks available.", file=sys.stderr)
        return

    task_id = get_integer_input("Enter task ID to update: ")
    if task_id is None:
        print("\nOperation cancelled.")
        return

    try:
        new_description = input("Enter new description: ").strip()
        if not new_description:
            print("Description cannot be empty.", file=sys.stderr)
            return

        success, msg = service.update_task(task_id, new_description)
        if success:
            print(msg)
        else:
            print(msg, file=sys.stderr)
    except (EOFError, KeyboardInterrupt):
        print("\nOperation cancelled.")


def handle_delete_task(service: TodoService) -> None:
    """Handle deleting a task.

    Args:
        service: TodoService instance
    """
    tasks = service.get_all_tasks()
    if not tasks:
        print("No tasks available.", file=sys.stderr)
        return

    task_id = get_integer_input("Enter task ID to delete: ")
    if task_id is None:
        print("\nOperation cancelled.")
        return

    success, msg = service.delete_task(task_id)
    if success:
        print(msg)
    else:
        print(msg, file=sys.stderr)


def run_menu(service: TodoService) -> None:
    """Run the main menu loop.

    Args:
        service: TodoService instance
    """
    while True:
        display_menu()
        choice = get_menu_choice()

        if choice == '1':
            handle_add_task(service)
        elif choice == '2':
            handle_view_tasks(service)
        elif choice == '3':
            handle_mark_complete(service)
        elif choice == '4':
            handle_update_task(service)
        elif choice == '5':
            handle_delete_task(service)
        elif choice == '6':
            print("Goodbye!")
            sys.exit(0)
