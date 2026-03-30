# Tasks: CLI Todo Manager

**Input**: Design documents from `/specs/001-cli-todo-manager/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Tests are REQUIRED per constitution (Test-First Development is NON-NEGOTIABLE). All tests must be written BEFORE implementation.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3, US4)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below follow single project structure from plan.md

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project directory structure (src/, src/models/, src/services/, src/cli/, tests/unit/, tests/integration/)
- [x] T002 Initialize pyproject.toml with Python 3.13+ and dev dependencies (pytest>=8.0, pytest-cov>=4.1, mypy>=1.8)
- [x] T003 [P] Configure pytest in pyproject.toml with testpaths, coverage settings (--cov=src --cov-fail-under=80)
- [x] T004 [P] Configure mypy in pyproject.toml for strict type checking
- [x] T005 [P] Create .gitignore for Python (__pycache__, *.pyc, .pytest_cache, .coverage, .mypy_cache)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T006 [P] Write tests for Task model in tests/unit/test_task.py (test creation, validation, defaults)
- [x] T007 Create Task model in src/models/task.py (id: int, description: str, completed: bool with dataclass)
- [x] T008 [P] Write tests for input validators in tests/unit/test_validators.py (validate_description, validate_task_id)
- [x] T009 Create input validation functions in src/cli/validators.py (validate_description, validate_task_id, get_integer_input)
- [x] T010 Write tests for TodoService initialization in tests/unit/test_todo_service.py (test empty storage, next_id counter)
- [x] T011 Create TodoService class skeleton in src/services/todo_service.py (initialize storage dict and next_id counter)

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add and View Tasks (Priority: P1) 🎯 MVP

**Goal**: Users can add tasks and view them in a list

**Independent Test**: Launch app, add task "Buy groceries", view all tasks, verify task appears with ID 1 and incomplete status

### Tests for User Story 1 (TDD - Write FIRST, ensure they FAIL)

- [x] T012 [P] [US1] Write unit tests for TodoService.add_task in tests/unit/test_todo_service.py (success case, empty description, too long description)
- [x] T013 [P] [US1] Write unit tests for TodoService.get_all_tasks in tests/unit/test_todo_service.py (empty list, single task, multiple tasks)
- [x] T014 [P] [US1] Write integration test for add and view flow in tests/integration/test_user_flows.py (add task, verify in list)

### Implementation for User Story 1

- [x] T015 [US1] Implement TodoService.add_task in src/services/todo_service.py (validate description, create Task, assign ID, store in dict)
- [x] T016 [US1] Implement TodoService.get_all_tasks in src/services/todo_service.py (return list of all tasks from dict)
- [x] T017 [P] [US1] Create menu display function in src/cli/menu.py (display_menu with 6 options)
- [x] T018 [P] [US1] Create menu choice handler in src/cli/menu.py (get_menu_choice with validation for 1-6)
- [x] T019 [P] [US1] Create add task handler in src/cli/menu.py (handle_add_task: prompt for description, call service, display result)
- [x] T020 [P] [US1] Create view tasks handler in src/cli/menu.py (handle_view_tasks: get all tasks, format and display with IDs and status)
- [x] T021 [US1] Create main menu loop in src/cli/menu.py (run_menu: display menu, get choice, route to handlers, loop until exit)
- [x] T022 [US1] Create main entry point in src/main.py (handle --help and --version flags, call run_menu)

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently. Users can add and view tasks.

---

## Phase 4: User Story 2 - Mark Tasks Complete (Priority: P2)

**Goal**: Users can mark tasks as complete to track progress

**Independent Test**: Add task, view tasks (shows incomplete), mark task complete by ID, view tasks again (shows complete)

### Tests for User Story 2 (TDD - Write FIRST, ensure they FAIL)

- [x] T023 [P] [US2] Write unit tests for TodoService.mark_complete in tests/unit/test_todo_service.py (success case, invalid ID, already complete)
- [x] T024 [P] [US2] Write integration test for mark complete flow in tests/integration/test_user_flows.py (add task, mark complete, verify status changed)

### Implementation for User Story 2

- [x] T025 [US2] Implement TodoService.mark_complete in src/services/todo_service.py (validate ID exists, check not already complete, set completed=True)
- [x] T026 [US2] Create mark complete handler in src/cli/menu.py (handle_mark_complete: prompt for ID, call service, display result)
- [x] T027 [US2] Integrate mark complete option into main menu loop in src/cli/menu.py (add option 3 routing)

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently. Users can add, view, and mark tasks complete.

---

## Phase 5: User Story 3 - Update Task Details (Priority: P3)

**Goal**: Users can update task descriptions without deleting and re-adding

**Independent Test**: Add task "Buy milk", update to "Buy milk and eggs", view tasks to verify description changed

### Tests for User Story 3 (TDD - Write FIRST, ensure they FAIL)

- [x] T028 [P] [US3] Write unit tests for TodoService.update_task in tests/unit/test_todo_service.py (success case, invalid ID, empty description)
- [x] T029 [P] [US3] Write integration test for update flow in tests/integration/test_user_flows.py (add task, update description, verify change)

### Implementation for User Story 3

- [x] T030 [US3] Implement TodoService.update_task in src/services/todo_service.py (validate ID exists, validate new description, update task.description)
- [x] T031 [US3] Create update task handler in src/cli/menu.py (handle_update_task: prompt for ID and new description, call service, display result)
- [x] T032 [US3] Integrate update option into main menu loop in src/cli/menu.py (add option 4 routing)

**Checkpoint**: At this point, User Stories 1, 2, AND 3 should all work independently. Users can add, view, mark complete, and update tasks.

---

## Phase 6: User Story 4 - Delete Tasks (Priority: P4)

**Goal**: Users can remove tasks they no longer need

**Independent Test**: Add multiple tasks, delete one by ID, view tasks to verify it's removed

### Tests for User Story 4 (TDD - Write FIRST, ensure they FAIL)

- [x] T033 [P] [US4] Write unit tests for TodoService.delete_task in tests/unit/test_todo_service.py (success case, invalid ID, verify ID not reused)
- [x] T034 [P] [US4] Write integration test for delete flow in tests/integration/test_user_flows.py (add multiple tasks, delete one, verify removed)

### Implementation for User Story 4

- [x] T035 [US4] Implement TodoService.delete_task in src/services/todo_service.py (validate ID exists, remove from dict, do not decrement next_id)
- [x] T036 [US4] Create delete task handler in src/cli/menu.py (handle_delete_task: prompt for ID, call service, display result)
- [x] T037 [US4] Integrate delete option into main menu loop in src/cli/menu.py (add option 5 routing)

**Checkpoint**: All user stories should now be independently functional. Full CRUD operations available.

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T038 [P] Add error handling for KeyboardInterrupt (Ctrl+C) and EOFError (Ctrl+D) in src/main.py
- [x] T039 [P] Add type hints to all functions and verify with mypy (run: mypy src/)
- [x] T040 [P] Add docstrings to all public functions in src/models/, src/services/, src/cli/
- [ ] T041 [P] Write edge case tests in tests/unit/test_validators.py (unicode characters, very long descriptions, special characters)
- [x] T042 [P] Update README.md with usage instructions, installation, and examples
- [x] T043 Run full test suite and verify 80% coverage (pytest --cov=src --cov-report=term-missing --cov-fail-under=80)
- [x] T044 Run mypy type checking and fix any errors (mypy src/)
- [x] T045 Verify all quality gates pass (tests, type check, coverage)

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-6)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3 → P4)
- **Polish (Phase 7)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - Builds on US1 but independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - Builds on US1 but independently testable
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - Builds on US1 but independently testable

### Within Each User Story

- Tests MUST be written and FAIL before implementation (TDD mandatory)
- Service methods before CLI handlers
- CLI handlers before menu integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- All Polish tasks marked [P] can run in parallel

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together:
Task T012: "Write unit tests for TodoService.add_task"
Task T013: "Write unit tests for TodoService.get_all_tasks"
Task T014: "Write integration test for add and view flow"

# After tests written and failing, launch parallel implementation tasks:
Task T017: "Create menu display function in src/cli/menu.py"
Task T018: "Create menu choice handler in src/cli/menu.py"
Task T019: "Create add task handler in src/cli/menu.py"
Task T020: "Create view tasks handler in src/cli/menu.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Demo (MVP!)
3. Add User Story 2 → Test independently → Demo
4. Add User Story 3 → Test independently → Demo
5. Add User Story 4 → Test independently → Demo
6. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- **TDD MANDATORY**: Verify tests fail before implementing (constitution requirement)
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
