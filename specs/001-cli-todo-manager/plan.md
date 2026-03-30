# Implementation Plan: CLI Todo Manager

**Branch**: `001-cli-todo-manager` | **Date**: 2026-03-28 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `/specs/001-cli-todo-manager/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Build a command-line todo application in Python that allows users to manage tasks (add, view, update, delete, mark complete) through an interactive menu interface. Tasks are stored in memory for phase 1, with focus on simplicity and test-first development.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: None (production), pytest + pytest-cov + mypy (dev only)
**Storage**: In-memory (list/dict data structures)
**Testing**: pytest with pytest-cov for coverage
**Target Platform**: Cross-platform CLI (Windows, Linux, macOS)
**Project Type**: single
**Performance Goals**: Interactive response time <1 second for all operations, support up to 1000 tasks
**Constraints**: No external database, no file persistence (phase 1), runs in standard terminal, no external CLI libraries
**Scale/Scope**: Single-user, session-based, ~5 core operations, <500 LOC for MVP

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### Principle I: Test-First Development (NON-NEGOTIABLE)
- ✅ **Compliant**: Plan includes test framework selection in Phase 0
- ✅ **Compliant**: Tasks will be structured with tests written before implementation
- ✅ **Compliant**: Unit tests for business logic, integration tests for user flows

### Principle II: Simplicity & YAGNI
- ✅ **Compliant**: In-memory storage (no premature database abstraction)
- ✅ **Compliant**: Simple menu-driven interface (no complex CLI framework unless justified)
- ✅ **Compliant**: Core CRUD operations only, no speculative features

### Principle III: Data Integrity
- ⚠️ **Attention Required**: In-memory storage means data loss on exit (acceptable for phase 1 per spec)
- ✅ **Compliant**: Input validation required for all operations
- ✅ **Compliant**: Clear error messages for invalid operations

### Principle IV: CLI-First Design
- ✅ **Compliant**: Interactive menu via stdin/stdout
- ✅ **Compliant**: Error messages to stderr
- ✅ **Compliant**: Exit codes (0=success, non-zero=error)
- ✅ **Compliant**: --help and --version flags will be implemented (minimal CLI convention)

### Development Standards
- ✅ **Compliant**: Python 3.13+ specified
- ✅ **Compliant**: Type hints mandatory (will be enforced)
- ✅ **Compliant**: PEP 8 style guidelines
- ✅ **Compliant**: Function length <50 lines, complexity <10

### Quality Gates
- ✅ **Compliant**: All tests must pass
- ✅ **Compliant**: Type checking with mypy
- ✅ **Compliant**: Linting configured
- ✅ **Compliant**: 80% coverage target
- ✅ **Compliant**: Tests run in <5 seconds (small codebase)

**Gate Status**: ✅ PASSED with research items identified

## Project Structure

### Documentation (this feature)

```text
specs/001-cli-todo-manager/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
src/
├── models/
│   └── task.py          # Task data model
├── services/
│   └── todo_service.py  # Business logic for CRUD operations
├── cli/
│   ├── menu.py          # Menu display and input handling
│   └── validators.py    # Input validation functions
└── main.py              # Entry point with flag handling

tests/
├── unit/
│   ├── test_task.py
│   ├── test_todo_service.py
│   └── test_validators.py
└── integration/
    └── test_user_flows.py

pyproject.toml           # Project configuration
README.md                # Project documentation
```

**Structure Decision**: Single project structure selected. This is a simple CLI application with no frontend/backend separation needed. All source code in `src/`, all tests in `tests/` with unit and integration subdirectories. This follows Python best practices and keeps the project simple per Principle II (YAGNI).

## Complexity Tracking

> **No violations detected** - All constitution principles satisfied.

The implementation follows all constitutional requirements:
- Test-first development with pytest
- Simplicity (no external dependencies, built-in Python only)
- Data integrity (validation at all entry points)
- CLI-first design (stdin/stdout/stderr, exit codes, flags)

No complexity justifications needed.
