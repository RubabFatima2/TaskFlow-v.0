# Research: CLI Todo Manager

**Feature**: 001-cli-todo-manager
**Date**: 2026-03-28
**Purpose**: Resolve technical unknowns and establish implementation approach

## Research Questions

1. Which Python testing framework should we use?
2. Do we need a CLI library for an interactive menu application?
3. Should we implement --help and --version flags?
4. What are best practices for menu-driven CLI apps?

---

## Decision 1: Testing Framework

**Decision**: Use pytest

**Rationale**:
- **TDD-optimized**: Minimal boilerplate enables faster red-green-refactor cycles
- **Simple assertions**: No need for `self.assertEqual()` - just use `assert`
- **Better developer experience**: Clear output, automatic test discovery
- **Built-in coverage**: `pytest-cov` integrates seamlessly for 80% coverage target
- **Type-safe**: Works perfectly with mypy and type hints
- **Performance**: Faster test execution, easily meets <5 second requirement
- **Industry standard**: More widely adopted in modern Python projects

**Alternatives Considered**:
- **unittest**: Standard library option, but more verbose with class-based structure and assertion methods. Slower TDD feedback loop due to boilerplate. Adequate but not optimal for test-first development.

**Implementation**:
```toml
# pyproject.toml
[tool.pytest.ini_options]
testpaths = ["tests"]
python_files = ["test_*.py"]
addopts = "--cov=src --cov-report=term-missing --cov-fail-under=80"

[project.optional-dependencies]
dev = ["pytest>=8.0", "pytest-cov>=4.1", "mypy>=1.8"]
```

---

## Decision 2: CLI Library

**Decision**: Use built-in `input()` - no external CLI library needed

**Rationale**:
- **Simplicity (YAGNI)**: CLI libraries (Click, Typer, argparse) are for parsing command-line arguments, not interactive menus
- **Zero dependencies**: Built-in Python functions are sufficient for menu-driven interaction
- **Appropriate tool**: Our app is interactive (user selects from menu), not argument-based (e.g., `todo add "task"`)
- **Easier testing**: Simpler to mock `input()` than CLI framework abstractions
- **Constitution compliance**: Follows Principle II (Simplicity & YAGNI) - no abstractions until proven necessary

**Alternatives Considered**:
- **Click/Typer**: Excellent for command-line argument parsing, but overkill for interactive menus. Would add unnecessary complexity and dependencies.
- **argparse**: Standard library, but designed for argument parsing, not interactive flows.

**Implementation Pattern**:
```python
def display_menu():
    print("\n=== Todo App ===")
    print("1. Add task")
    print("2. View tasks")
    print("3. Mark complete")
    print("4. Update task")
    print("5. Delete task")
    print("6. Exit")

def get_menu_choice():
    while True:
        choice = input("Select option (1-6): ").strip()
        if choice in ['1', '2', '3', '4', '5', '6']:
            return choice
        print("Invalid choice. Please enter 1-6.", file=sys.stderr)
```

---

## Decision 3: Command-Line Flags

**Decision**: Implement minimal --help and --version flags

**Rationale**:
- **CLI conventions**: Even interactive apps should support basic flags
- **User expectations**: Users expect `--help` to work on any CLI tool
- **Minimal effort**: Simple `sys.argv` check before entering interactive mode
- **Constitution compliance**: Principle IV (CLI-First Design) requires --help and --version

**Implementation**:
```python
import sys

def main():
    # Handle flags before interactive mode
    if len(sys.argv) > 1:
        if sys.argv[1] in ['--help', '-h']:
            print("Todo App - Interactive task manager")
            print("Usage: python main.py")
            print("Run without arguments to start interactive menu")
            sys.exit(0)
        elif sys.argv[1] in ['--version', '-v']:
            print("todo-app 0.1.0")
            sys.exit(0)
        else:
            print(f"Unknown option: {sys.argv[1]}", file=sys.stderr)
            sys.exit(1)

    run_menu()
```

---

## Decision 4: Input Validation & Error Handling

**Decision**: Centralized validation functions with consistent error output

**Rationale**:
- **Reusability**: Common validation logic in dedicated functions
- **Consistency**: All errors go to stderr, all normal output to stdout
- **Graceful degradation**: Handle Ctrl+C and Ctrl+D without stack traces
- **Clear feedback**: Actionable error messages guide users to correct input

**Implementation Pattern**:
```python
def get_input(prompt, allow_empty=False):
    """Reusable input with validation"""
    while True:
        try:
            value = input(prompt).strip()
            if value or allow_empty:
                return value
            print("Input cannot be empty.", file=sys.stderr)
        except (EOFError, KeyboardInterrupt):
            print("\nOperation cancelled.")
            return None

def get_integer_input(prompt, min_val=None, max_val=None):
    """Get validated integer input"""
    while True:
        try:
            value = int(input(prompt))
            if min_val and value < min_val:
                print(f"Value must be >= {min_val}", file=sys.stderr)
                continue
            if max_val and value > max_val:
                print(f"Value must be <= {max_val}", file=sys.stderr)
                continue
            return value
        except ValueError:
            print("Please enter a valid number.", file=sys.stderr)
        except (EOFError, KeyboardInterrupt):
            return None
```

---

## Best Practices Summary

### CLI Conventions
- ✅ stdout for normal output (default `print()`)
- ✅ stderr for errors (`print(..., file=sys.stderr)`)
- ✅ Exit code 0 for success, non-zero for errors
- ✅ Handle KeyboardInterrupt (Ctrl+C) gracefully
- ✅ Handle EOFError (Ctrl+D) gracefully
- ✅ Support --help and --version flags

### Menu Design
- Clear numbered options (1-6)
- Visual separator between menu and output
- Return to menu after each operation
- Confirm actions (e.g., "Task added successfully")

### Input Validation
- Validate menu choices (1-6 only)
- Validate task IDs (must exist, must be integer)
- Reject empty task descriptions
- Provide clear error messages with guidance

### Error Handling
- Never expose stack traces to users
- Use specific exception types (ValueError, KeyError, etc.)
- Log errors with context for debugging
- Graceful exit on interrupts

---

## Dependencies

**Production**:
- Python 3.13+ (standard library only)

**Development**:
- pytest >= 8.0
- pytest-cov >= 4.1
- mypy >= 1.8

**Total External Dependencies**: 3 (all dev-only)

---

## Technical Decisions Summary

| Decision | Choice | Rationale |
|----------|--------|-----------|
| Testing Framework | pytest | TDD-optimized, simple assertions, fast |
| CLI Library | None (built-in input) | YAGNI - interactive menu doesn't need argument parser |
| Command Flags | --help, --version only | Minimal CLI convention compliance |
| Input Validation | Centralized functions | Reusability and consistency |
| Error Output | stderr + exit codes | Standard CLI conventions |

All decisions align with constitution principles: Test-First Development, Simplicity & YAGNI, CLI-First Design.
