# Todo App

A simple command-line todo manager built with Python. Manage your tasks interactively through a text-based menu interface.

## Features

- ✅ Add new tasks
- 📋 View all tasks with status
- ✓ Mark tasks as complete
- ✏️ Update task descriptions
- 🗑️ Delete tasks
- 💾 In-memory storage (tasks persist during session)

## Requirements

- Python 3.13 or higher

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd todo-app
```

2. Install development dependencies (optional, for testing):
```bash
pip install pytest pytest-cov mypy
```

## Usage

### Run the application

```bash
python -m src.main
```

### Command-line options

```bash
# Show help
python -m src.main --help

# Show version
python -m src.main --version
```

### Interactive menu

Once running, you'll see a menu with these options:

```
=== Todo App ===
1. Add task
2. View tasks
3. Mark complete
4. Update task
5. Delete task
6. Exit
```

### Example session

```bash
$ python -m src.main

=== Todo App ===
1. Add task
2. View tasks
3. Mark complete
4. Update task
5. Delete task
6. Exit

Select option (1-6): 1
Enter task description: Buy groceries
Task added successfully (ID: 1)

=== Todo App ===
...

Select option (1-6): 2

Tasks:
[1] Buy groceries (incomplete)

=== Todo App ===
...

Select option (1-6): 3
Enter task ID to mark complete: 1
Task marked as complete

=== Todo App ===
...

Select option (1-6): 2

Tasks:
[1] Buy groceries (complete)
```

## Development

### Run tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src --cov-report=term-missing

# Run specific test file
pytest tests/unit/test_todo_service.py
```

### Type checking

```bash
mypy src/
```

### Project structure

```
todo-app/
├── src/
│   ├── models/          # Data models
│   ├── services/        # Business logic
│   ├── cli/             # CLI interface
│   └── main.py          # Entry point
├── tests/
│   ├── unit/            # Unit tests
│   └── integration/     # Integration tests
├── specs/               # Feature specifications
└── pyproject.toml       # Project configuration
```

## Architecture

- **Test-First Development**: All features developed using TDD
- **Simplicity**: Zero production dependencies, built-in Python only
- **Data Integrity**: Input validation at all entry points
- **CLI-First**: Standard input/output, proper exit codes

## Limitations

- Tasks are stored in memory only (lost on exit)
- Single-user, single-session
- No file persistence (planned for future release)

## License

MIT

## Contributing

1. Follow TDD approach (write tests first)
2. Ensure all tests pass: `pytest`
3. Run type checking: `mypy src/`
4. Maintain 80%+ code coverage
