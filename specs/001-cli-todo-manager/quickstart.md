# Quickstart Guide: CLI Todo Manager

**Feature**: 001-cli-todo-manager
**Date**: 2026-03-28
**Purpose**: Get developers up and running quickly

## Prerequisites

- Python 3.13 or higher
- Git (for version control)

## Setup

### 1. Clone and Navigate

```bash
cd todo-app
git checkout 001-cli-todo-manager
```

### 2. Install Dependencies

```bash
# Install development dependencies
pip install pytest pytest-cov mypy

# Or using the project file
pip install -e ".[dev]"
```

### 3. Verify Setup

```bash
# Run tests (should pass once implemented)
pytest

# Run type checking
mypy src/

# Check coverage
pytest --cov=src --cov-report=term-missing
```

---

## Project Structure

```
todo-app/
├── src/
│   ├── models/
│   │   └── task.py              # Task data model
│   ├── services/
│   │   └── todo_service.py      # Business logic
│   ├── cli/
│   │   ├── menu.py              # Menu display and navigation
│   │   └── validators.py        # Input validation
│   └── main.py                  # Entry point
├── tests/
│   ├── unit/
│   │   ├── test_task.py
│   │   ├── test_todo_service.py
│   │   └── test_validators.py
│   └── integration/
│       └── test_user_flows.py
├── specs/001-cli-todo-manager/
│   ├── spec.md                  # Feature specification
│   ├── plan.md                  # Implementation plan
│   ├── research.md              # Technical decisions
│   ├── data-model.md            # Data structures
│   └── contracts/
│       └── todo-service.md      # API contract
├── pyproject.toml               # Project configuration
└── README.md
```

---

## Running the Application

### Interactive Mode (Default)

```bash
python src/main.py
```

### Command-Line Flags

```bash
# Show help
python src/main.py --help

# Show version
python src/main.py --version
```

---

## Development Workflow (TDD)

### Step 1: Write a Failing Test

```python
# tests/unit/test_todo_service.py
def test_add_task_success():
    service = TodoService()
    success, msg, task_id = service.add_task("Buy milk")

    assert success is True
    assert task_id == 1
    assert "successfully" in msg.lower()
```

### Step 2: Run Tests (Should Fail)

```bash
pytest tests/unit/test_todo_service.py::test_add_task_success -v
```

Expected: **FAILED** (red)

### Step 3: Implement Minimal Code

```python
# src/services/todo_service.py
class TodoService:
    def add_task(self, description: str) -> tuple[bool, str, int | None]:
        # Minimal implementation to pass test
        return (True, "Task added successfully", 1)
```

### Step 4: Run Tests (Should Pass)

```bash
pytest tests/unit/test_todo_service.py::test_add_task_success -v
```

Expected: **PASSED** (green)

### Step 5: Refactor

Improve code quality while keeping tests green.

### Step 6: Repeat

Continue with next test case.

---

## Testing

### Run All Tests

```bash
pytest
```

### Run Specific Test File

```bash
pytest tests/unit/test_todo_service.py
```

### Run Specific Test

```bash
pytest tests/unit/test_todo_service.py::test_add_task_success
```

### Run with Coverage

```bash
pytest --cov=src --cov-report=term-missing --cov-fail-under=80
```

### Run Integration Tests Only

```bash
pytest tests/integration/
```

---

## Type Checking

```bash
# Check all source files
mypy src/

# Check specific file
mypy src/services/todo_service.py

# Strict mode
mypy --strict src/
```

---

## Code Quality

### Linting

```bash
# Using ruff (recommended)
pip install ruff
ruff check src/

# Using flake8
pip install flake8
flake8 src/
```

### Formatting

```bash
# Using black
pip install black
black src/ tests/

# Check without modifying
black --check src/ tests/
```

---

## Common Tasks

### Add a New Feature

1. Write tests first (TDD)
2. Implement minimal code to pass
3. Refactor for quality
4. Ensure coverage ≥80%
5. Run type checker
6. Commit changes

### Debug a Test Failure

```bash
# Run with verbose output
pytest -v

# Run with print statements visible
pytest -s

# Drop into debugger on failure
pytest --pdb
```

### Check Constitution Compliance

Before committing, verify:

- ✅ Tests written before implementation
- ✅ All tests passing
- ✅ Type hints on all functions
- ✅ Coverage ≥80%
- ✅ No functions >50 lines
- ✅ Cyclomatic complexity <10
- ✅ No external dependencies (production)

---

## Example User Flow

```bash
$ python src/main.py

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
1. Add task
2. View tasks
3. Mark complete
4. Update task
5. Delete task
6. Exit

Select option (1-6): 2

Tasks:
[1] Buy groceries (incomplete)

=== Todo App ===
...
```

---

## Troubleshooting

### Tests Failing

```bash
# Check Python version
python --version  # Should be 3.13+

# Reinstall dependencies
pip install --force-reinstall pytest pytest-cov mypy

# Clear pytest cache
pytest --cache-clear
```

### Type Errors

```bash
# Check mypy version
mypy --version

# Run with verbose output
mypy --verbose src/
```

### Import Errors

```bash
# Ensure src/ is in Python path
export PYTHONPATH="${PYTHONPATH}:$(pwd)/src"

# Or install in editable mode
pip install -e .
```

---

## Performance Testing

```bash
# Time a test run
time pytest

# Profile test execution
pytest --durations=10
```

Expected: All tests complete in <5 seconds.

---

## Next Steps

1. Read [spec.md](spec.md) for feature requirements
2. Read [plan.md](plan.md) for implementation approach
3. Read [data-model.md](data-model.md) for data structures
4. Read [contracts/todo-service.md](contracts/todo-service.md) for API contract
5. Start with `/sp.tasks` to generate task list
6. Follow TDD workflow for implementation

---

## Resources

- [Python 3.13 Documentation](https://docs.python.org/3.13/)
- [pytest Documentation](https://docs.pytest.org/)
- [mypy Documentation](https://mypy.readthedocs.io/)
- [PEP 8 Style Guide](https://peps.python.org/pep-0008/)
- [Constitution](../../.specify/memory/constitution.md)

---

## Getting Help

- Check constitution for project principles
- Review spec.md for requirements
- Review contracts for API definitions
- Ask team members for clarification
- Create issues for bugs or questions
