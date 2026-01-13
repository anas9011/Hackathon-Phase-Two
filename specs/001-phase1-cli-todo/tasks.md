# Tasks: Phase I - CLI Todo Application

**Input**: Design documents from `/specs/001-phase1-cli-todo/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), data-model.md, research.md

**Organization**: Tasks are grouped by phase to enable incremental implementation and testing. Each phase builds on the previous one.

## Format: `[ID] [P?] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- Include exact file paths in descriptions
- Reference spec requirements (FR-###) and user stories (US#) where applicable

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root (per plan.md line 84-99)
- All paths are relative to repository root

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create project directory structure per implementation plan (plan.md lines 84-99): `src/`, `src/models/`, `src/services/`, `src/cli/`, `tests/`, `tests/unit/`, `tests/integration/`

- [ ] T002 [P] Create `pyproject.toml` with Python 3.11+ requirement, project metadata, and development dependencies (pytest, black, ruff, mypy)

- [ ] T003 [P] Create `.gitignore` for Python projects (exclude `__pycache__/`, `*.pyc`, `.pytest_cache/`, `.mypy_cache/`, `.ruff_cache/`, `*.egg-info/`, `dist/`, `build/`)

- [ ] T004 [P] Create `ruff.toml` configuration file with linting rules (target Python 3.11, select E, F, I rules, max line length 100)

- [ ] T005 [P] Create `README.md` with project overview, prerequisites (Python 3.11+), running instructions (`python src/main.py`), and Phase I scope

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T006 Create custom exception classes in `src/models/exceptions.py` (data-model.md lines 409-474):
  - `TodoAppError` (base exception)
  - `TaskNotFoundError` (raised when task ID doesn't exist, FR-010)
  - `EmptyDescriptionError` (raised when description empty after strip, FR-009)
  - `InvalidInputError` (raised by CLI for malformed input)
  - All exceptions inherit from `TodoAppError`
  - Include docstrings per Constitutional Principle VI

- [ ] T007 Create Task data model in `src/models/task.py` (data-model.md lines 12-88):
  - Import `dataclass` from dataclasses module
  - Define `Task` class with `@dataclass` decorator
  - Attributes: `id: int`, `description: str`, `completed: bool = False`
  - Implement `__post_init__()` validation:
    - Validate `id >= 1` (raise ValueError if invalid)
    - Validate `description.strip()` is non-empty (raise ValueError if empty)
  - Add docstring explaining attributes and purpose
  - References: FR-003 (sequential ID), FR-009 (non-empty description), spec.md lines 154-157

- [ ] T008 Create TaskManager service in `src/services/task_manager.py` with skeleton structure:
  - Import Task and custom exceptions
  - Define `TaskManager` class
  - `__init__()` method: initialize `self.tasks: dict[int, Task] = {}` and `self.next_id: int = 1` (data-model.md lines 106-126)
  - Add type hints for all attributes
  - Add class docstring explaining purpose (manages in-memory storage, ID generation, CRUD operations)
  - References: FR-004 (in-memory storage), research.md decision 1 (dict storage)

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - View Task List (Priority: P1) 🎯 MVP Foundation

**Goal**: Enable users to see all their tasks with IDs, descriptions, and completion status (spec.md lines 10-24)

**Independent Test**: Launch application, add sample tasks, verify list displays correctly with all details

### Implementation for User Story 1

- [ ] T009 [US1] Implement `TaskManager.get_task(task_id: int) -> Task` method in `src/services/task_manager.py` (data-model.md lines 180-205):
  - Use `self.tasks.get(task_id)` to retrieve task
  - Raise `TaskNotFoundError` if task is None (FR-010 validation)
  - Include type hints and docstring with Args, Returns, Raises sections
  - References: FR-010 (validate task IDs exist)

- [ ] T010 [US1] Implement `TaskManager.get_all_tasks() -> list[Task]` method in `src/services/task_manager.py` (data-model.md lines 207-230):
  - Return `sorted(self.tasks.values(), key=lambda t: t.id)` to get tasks ordered by ID
  - Return empty list if no tasks (handles empty list case from spec.md line 20)
  - Include type hints and docstring
  - References: FR-005 (view all tasks), spec.md line 22 (sequential numbering)

- [ ] T011 [US1] Create CLI display functions in `src/cli/interface.py`:
  - Import Task from models
  - Implement `display_task_list(tasks: list[Task]) -> None`:
    - If tasks list empty: print "No tasks found. Add your first task to get started!" (spec.md line 110, FR-012)
    - If tasks exist: print header "=== Your Tasks ===" followed by each task
    - Format: `[{id}] [{status}] {description}` where status is "✓" if completed else " " (spec.md line 23)
    - Include type hints and docstring
  - References: FR-005 (formatted list), FR-012 (empty list message), spec.md lines 20-23

**Checkpoint**: At this point, User Story 1 (View) should be fully functional and testable independently

---

## Phase 4: User Story 2 - Add New Task (Priority: P2) 🎯 MVP Core

**Goal**: Enable users to create new tasks with descriptions (spec.md lines 27-41)

**Independent Test**: Launch application, add multiple tasks with various descriptions, verify they appear in list with correct details

### Implementation for User Story 2

- [ ] T012 [US2] Implement `TaskManager.add_task(description: str) -> Task` method in `src/services/task_manager.py` (data-model.md lines 128-178):
  - Strip whitespace: `cleaned_desc = description.strip()`
  - Validate non-empty: raise `EmptyDescriptionError` if `not cleaned_desc` (FR-009)
  - Create Task: `task = Task(id=self.next_id, description=cleaned_desc, completed=False)`
  - Store in dict: `self.tasks[self.next_id] = task`
  - Increment ID: `self.next_id += 1`
  - Return task object
  - Include type hints and docstring with Args, Returns, Raises sections
  - References: FR-002 (add tasks), FR-003 (sequential ID), FR-009 (validate non-empty), spec.md lines 37-38

- [ ] T013 [US2] Implement input helper function `get_user_input(prompt: str) -> str` in `src/cli/interface.py`:
  - Use `input(prompt)` to get user input
  - Return the raw input string (validation happens in caller)
  - Include type hints and docstring

- [ ] T014 [US2] Implement `add_task_workflow(task_manager: TaskManager) -> None` in `src/cli/interface.py`:
  - Prompt user: "Enter task description: "
  - Get description from user using `get_user_input()`
  - Try to call `task_manager.add_task(description)`
  - Catch `EmptyDescriptionError`: display error message from spec.md line 104 ("Task description cannot be empty. Please enter a description.")
  - On success: display "Task added successfully: [{id}] {description}"
  - Include type hints and docstring
  - References: FR-002 (add tasks), FR-011 (error messages), spec.md lines 37-40

**Checkpoint**: At this point, User Stories 1 AND 2 work together as MVP (can add and view tasks)

---

## Phase 5: User Story 3 - Mark Task Complete/Incomplete (Priority: P3)

**Goal**: Enable users to toggle task completion status (spec.md lines 44-58)

**Independent Test**: Add tasks, mark them complete, verify status changes in list, toggle back to incomplete

### Implementation for User Story 3

- [ ] T015 [US3] Implement `TaskManager.toggle_complete(task_id: int) -> Task` method in `src/services/task_manager.py` (data-model.md lines 312-337):
  - Call `self.get_task(task_id)` to retrieve task (raises TaskNotFoundError if not found, FR-010)
  - Toggle status: `task.completed = not task.completed`
  - Return updated task object
  - Include type hints and docstring
  - References: FR-006 (mark complete/incomplete), spec.md lines 54-55

- [ ] T016 [US3] Implement `validate_numeric_input(user_input: str) -> int` helper in `src/cli/interface.py`:
  - Try to convert `user_input` to int
  - Catch ValueError: raise `InvalidInputError` with message "Invalid task ID. Please enter a number." (spec.md line 101)
  - Return the integer on success
  - Include type hints and docstring
  - References: FR-011 (error messages), research.md decision 5 (two-layer validation)

- [ ] T017 [US3] Implement `toggle_complete_workflow(task_manager: TaskManager) -> None` in `src/cli/interface.py`:
  - Prompt user: "Enter task ID: "
  - Get input and validate using `validate_numeric_input()` (catches non-numeric, displays error)
  - Try to call `task_manager.toggle_complete(task_id)`
  - Catch `TaskNotFoundError`: display error from spec.md line 98 ("Task not found. Please provide a valid task ID.")
  - Catch `InvalidInputError`: display its message
  - On success: display "Task marked as {status}: [{id}] {description}" where status is "complete" or "incomplete"
  - Include type hints and docstring
  - References: FR-006 (toggle status), FR-010 (validate ID), FR-011 (error messages), spec.md lines 54-57

**Checkpoint**: All user stories up to P3 should now be independently functional

---

## Phase 6: User Story 4 - Update Task Description (Priority: P4)

**Goal**: Enable users to edit task descriptions (spec.md lines 61-75)

**Independent Test**: Add a task, update its description, verify the change persists in the task list

### Implementation for User Story 4

- [ ] T018 [US4] Implement `TaskManager.update_task(task_id: int, description: str) -> Task` method in `src/services/task_manager.py` (data-model.md lines 232-269):
  - Call `self.get_task(task_id)` to retrieve task (raises TaskNotFoundError if not found, FR-010)
  - Strip whitespace: `cleaned_desc = description.strip()`
  - Validate non-empty: raise `EmptyDescriptionError` if `not cleaned_desc` (FR-009)
  - Update task: `task.description = cleaned_desc`
  - Return updated task object
  - Include type hints and docstring
  - References: FR-007 (update descriptions), FR-009 (validate non-empty), FR-010 (validate ID), spec.md lines 70-74

- [ ] T019 [US4] Implement `update_task_workflow(task_manager: TaskManager) -> None` in `src/cli/interface.py`:
  - Prompt user: "Enter task ID: "
  - Get input and validate using `validate_numeric_input()`
  - Prompt user: "Enter new description: "
  - Get new description from user
  - Try to call `task_manager.update_task(task_id, description)`
  - Catch `TaskNotFoundError`: display error from spec.md line 98
  - Catch `EmptyDescriptionError`: display error from spec.md line 107
  - Catch `InvalidInputError`: display its message
  - On success: display "Task updated successfully: [{id}] {description}"
  - Include type hints and docstring
  - References: FR-007 (update), FR-009 (validate), FR-010 (validate ID), FR-011 (errors), spec.md lines 70-74

**Checkpoint**: All user stories up to P4 should be independently functional

---

## Phase 7: User Story 5 - Delete Task (Priority: P5)

**Goal**: Enable users to remove tasks they no longer need (spec.md lines 78-92)

**Independent Test**: Add tasks, delete specific tasks by ID, verify they no longer appear in the task list

### Implementation for User Story 5

- [ ] T020 [US5] Implement `TaskManager.delete_task(task_id: int) -> None` method in `src/services/task_manager.py` (data-model.md lines 271-310):
  - Check if `task_id not in self.tasks`: raise `TaskNotFoundError` with message from spec.md line 98 (FR-010)
  - Delete task: `del self.tasks[task_id]`
  - Do NOT decrement `next_id` (deleted IDs never reused per FR-013)
  - Include type hints and docstring
  - References: FR-008 (delete tasks), FR-010 (validate ID), FR-013 (preserve IDs), spec.md lines 88-91

- [ ] T021 [US5] Implement `delete_task_workflow(task_manager: TaskManager) -> None` in `src/cli/interface.py`:
  - Prompt user: "Enter task ID: "
  - Get input and validate using `validate_numeric_input()`
  - Try to call `task_manager.delete_task(task_id)`
  - Catch `TaskNotFoundError`: display error from spec.md line 98
  - Catch `InvalidInputError`: display its message
  - On success: display "Task deleted successfully: [{id}]"
  - Include type hints and docstring
  - References: FR-008 (delete), FR-010 (validate ID), FR-011 (errors), spec.md lines 88-90

**Checkpoint**: All user stories (P1-P5) should now be independently functional

---

## Phase 8: Application Shell & Main Loop

**Purpose**: Implement menu system, main loop, and application entry point

- [ ] T022 Implement `display_menu() -> None` in `src/cli/interface.py` (research.md lines 188-199):
  - Print menu header: "=== Todo Application ==="
  - Print options:
    - "1. View all tasks"
    - "2. Add a task"
    - "3. Mark task complete/incomplete"
    - "4. Update task description"
    - "5. Delete a task"
    - "6. Exit"
  - Print prompt: "Enter your choice: " (no newline at end)
  - Include docstring
  - References: FR-001 (menu interface), research.md decision 4 (menu structure)

- [ ] T023 Implement `execute_action(choice: str, task_manager: TaskManager) -> bool` in `src/cli/interface.py`:
  - Parameter `choice` is the user's menu selection (string "1"-"6")
  - Returns `True` to continue loop, `False` to exit
  - If choice == "1": call `view_tasks_workflow(task_manager)`
  - If choice == "2": call `add_task_workflow(task_manager)`
  - If choice == "3": call `toggle_complete_workflow(task_manager)`
  - If choice == "4": call `update_task_workflow(task_manager)`
  - If choice == "5": call `delete_task_workflow(task_manager)`
  - If choice == "6": return `False` (exit)
  - Else: print "Invalid choice. Please select a valid option from the menu." (spec.md line 113) and continue
  - Return `True` for all non-exit choices
  - Include type hints and docstring
  - References: FR-001 (menu), FR-014 (exit), FR-015 (loop), spec.md line 113

- [ ] T024 Create `view_tasks_workflow(task_manager: TaskManager) -> None` in `src/cli/interface.py`:
  - Call `task_manager.get_all_tasks()` to get list of tasks
  - Call `display_task_list(tasks)` to display them
  - Include type hints and docstring
  - References: FR-005 (view tasks), User Story 1

- [ ] T025 Implement `main_loop() -> None` in `src/cli/interface.py` (research.md lines 200-215):
  - Create `task_manager = TaskManager()`
  - Start infinite loop: `while True:`
    - Call `display_menu()`
    - Get user choice: `choice = input().strip()`
    - Try to call `should_continue = execute_action(choice, task_manager)`
    - Catch all custom exceptions (TaskNotFoundError, EmptyDescriptionError, InvalidInputError): display error message
    - If `not should_continue`: break loop
  - After loop exits, print "Goodbye!" message
  - Include type hints and docstring
  - References: FR-015 (continuous loop), FR-014 (exit), research.md decision 4

- [ ] T026 Create application entry point in `src/main.py`:
  - Add shebang: `#!/usr/bin/env python3`
  - Import `main_loop` from `cli.interface`
  - Implement `main()` function that calls `main_loop()`
  - Add `if __name__ == "__main__":` guard that calls `main()`
  - Include module docstring: "Phase I CLI Todo Application - Main entry point"
  - Include type hints for main() function
  - References: FR-015 (main loop), quickstart.md (running instructions)

**Checkpoint**: Application should now be fully functional for manual testing

---

## Phase 9: Testing & Validation

**Purpose**: Comprehensive testing to ensure all requirements are met

- [ ] T027 [P] Create unit tests for Task model in `tests/unit/test_task.py`:
  - Test Task creation with valid data (id=1, description="Test", completed=False)
  - Test Task validation: id < 1 raises ValueError
  - Test Task validation: empty description raises ValueError
  - Test Task validation: whitespace-only description raises ValueError
  - Test Task default completed=False
  - Test Task immutability: verify id attribute exists and is set correctly
  - Use pytest framework with type hints
  - References: data-model.md lines 12-88, Constitutional Principle VI (testing)

- [ ] T028 [P] Create unit tests for TaskManager in `tests/unit/test_task_manager.py`:
  - Test `__init__`: verify tasks={} and next_id=1
  - Test `add_task`: valid description creates task with correct ID, increments next_id
  - Test `add_task`: empty description raises EmptyDescriptionError
  - Test `add_task`: whitespace-only description raises EmptyDescriptionError
  - Test `get_task`: valid ID returns correct task
  - Test `get_task`: invalid ID raises TaskNotFoundError
  - Test `get_all_tasks`: empty list when no tasks
  - Test `get_all_tasks`: returns sorted list by ID
  - Test `update_task`: valid ID and description updates task
  - Test `update_task`: invalid ID raises TaskNotFoundError
  - Test `update_task`: empty description raises EmptyDescriptionError
  - Test `delete_task`: valid ID removes task
  - Test `delete_task`: invalid ID raises TaskNotFoundError
  - Test `delete_task`: next_id not decremented (ID preservation per FR-013)
  - Test `toggle_complete`: toggles False→True and True→False
  - Test `toggle_complete`: invalid ID raises TaskNotFoundError
  - Use pytest framework with type hints
  - References: data-model.md lines 93-337, FR-003, FR-006, FR-007, FR-008, FR-009, FR-010, FR-013

- [ ] T029 Create integration tests in `tests/integration/test_cli_workflow.py`:
  - Test complete workflow: add task → view list → mark complete → view updated list → delete task
  - Test multiple tasks: add 3 tasks, verify all appear with correct IDs
  - Test ID preservation: add 3 tasks, delete middle task (ID 2), add new task, verify new task gets ID 4
  - Test error handling: attempt operations with invalid IDs, verify error messages
  - Test empty description handling: attempt add with empty description
  - Use pytest with simulated user input (monkeypatch or StringIO)
  - References: spec.md User Stories, FR-013 (ID preservation), quickstart.md workflow example

- [ ] T030 [P] Run linting and formatting checks:
  - Run `ruff check src/ tests/` to verify no linting errors
  - Run `black --check src/ tests/` to verify code is formatted
  - Run `mypy src/` to verify type hints are correct
  - Fix any issues found
  - References: Constitutional Principle VI (code quality), plan.md line 60

**Checkpoint**: All tests should pass; code should meet quality standards

---

## Phase 10: Documentation & Polish

**Purpose**: Final documentation and validation

- [ ] T031 [P] Create or verify `requirements-dev.txt` file:
  - List development dependencies: pytest, black, ruff, mypy
  - Pin versions for reproducibility
  - References: plan.md line 13 (testing framework)

- [ ] T032 [P] Verify README.md completeness:
  - Prerequisites section lists Python 3.11+ requirement
  - Running instructions: `python src/main.py`
  - Brief feature list (add, view, update, delete, mark complete)
  - Phase I limitations noted (no persistence)
  - Links to quickstart.md for detailed usage
  - References: quickstart.md, spec.md Success Criteria

- [ ] T033 Run complete manual walkthrough per quickstart.md:
  - Launch application
  - Execute workflow from quickstart.md lines 240-300 (complete example)
  - Verify all menu options work
  - Verify error messages match spec edge cases
  - Verify empty list message appears
  - Verify task IDs are preserved after deletion
  - Document any issues found
  - References: quickstart.md lines 240-300, spec.md edge cases

- [ ] T034 Create validation checklist in `specs/001-phase1-cli-todo/checklists/implementation.md`:
  - All 15 functional requirements (FR-001 to FR-015) implemented: checklist with verification notes
  - All 5 user stories (US1-US5) functional: checklist with test evidence
  - All 9 success criteria (SC-001 to SC-009) met: checklist with measurements
  - Constitutional compliance verified: checklist for all 6 principles
  - References: spec.md requirements and success criteria, constitution.md

**Checkpoint**: Phase I implementation complete and validated

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phases 3-7)**: All depend on Foundational phase completion
  - User stories can proceed sequentially in priority order (P1 → P2 → P3 → P4 → P5)
  - Each user story is independently testable after completion
- **Application Shell (Phase 8)**: Depends on all user story implementations (Phases 3-7)
- **Testing (Phase 9)**: Can proceed after each phase, but full suite runs after Phase 8
- **Documentation (Phase 10)**: Depends on Phase 8 completion

### Critical Path

```
Phase 1 (Setup)
    ↓
Phase 2 (Foundational: Task, TaskManager, Exceptions)
    ↓
Phase 3 (US1: View) → Phase 4 (US2: Add) → [MVP CHECKPOINT]
    ↓
Phase 5 (US3: Toggle Complete)
    ↓
Phase 6 (US4: Update)
    ↓
Phase 7 (US5: Delete)
    ↓
Phase 8 (Main Loop & Menu)
    ↓
Phase 9 (Testing)
    ↓
Phase 10 (Documentation & Validation)
```

### Parallel Opportunities

- **Phase 1 Setup**: T002, T003, T004, T005 can run in parallel (different files)
- **Phase 2 Foundational**: T006, T007, T008 must run sequentially (T008 depends on T006 and T007)
- **Phase 9 Testing**: T027, T028 can run in parallel (different test files)
- **Phase 10 Documentation**: T031, T032 can run in parallel (different files)

---

## Implementation Strategy

### MVP First (Phases 1-4 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1 (View)
4. Complete Phase 4: User Story 2 (Add)
5. **STOP and VALIDATE**: Test User Stories 1+2 independently
6. This delivers MVP: users can add and view tasks

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 (View) + User Story 2 (Add) → **MVP!**
3. Add User Story 3 (Toggle Complete) → Progress tracking
4. Add User Story 4 (Update) → Task editing
5. Add User Story 5 (Delete) → Task cleanup
6. Add Application Shell (Main Loop) → Complete application
7. Add Testing → Quality assurance
8. Add Documentation → Delivery ready

### Validation Gates

- **After Phase 2**: Verify Task and TaskManager can be imported and instantiated
- **After Phase 4**: Verify MVP works (can add and view tasks manually)
- **After Phase 7**: Verify all user stories work independently
- **After Phase 8**: Verify complete application runs from main.py
- **After Phase 9**: Verify all tests pass (unit + integration)
- **After Phase 10**: Verify quickstart.md walkthrough succeeds

---

## Notes

- All tasks include file paths for clarity
- Tasks reference spec requirements (FR-###) and user stories (US#)
- Each user story phase is independently completable and testable
- Commit after each task or logical group of tasks
- Stop at any checkpoint to validate functionality
- No tasks introduce Phase II+ features (verified against constitution.md)
- All tasks traceable to spec.md requirements and plan.md decisions

---

**Task Breakdown Complete** | **Total Tasks: 34** | **Ready for Implementation** (`/sp.implement`)
