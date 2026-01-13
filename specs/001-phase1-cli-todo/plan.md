# Implementation Plan: Phase I - CLI Todo Application

**Branch**: `001-phase1-cli-todo` | **Date**: 2025-12-29 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/001-phase1-cli-todo/spec.md`

## Summary

Phase I delivers a minimal viable CLI todo application enabling basic task management through an in-memory Python console interface. The application provides CRUD operations (Create, Read, Update, Delete) plus task completion tracking, all accessible through a menu-driven text interface. No persistence is required; tasks exist only during runtime. The technical approach uses native Python data structures (dictionaries) for task storage, a simple class-based architecture separating data management from user interface, and standard input/output for CLI interaction.

## Technical Context

**Language/Version**: Python 3.11+
**Primary Dependencies**: None (stdlib only for Phase I)
**Storage**: In-memory data structures (dictionary mapping task ID to Task objects)
**Testing**: pytest for unit and integration tests
**Target Platform**: Cross-platform console (Windows, macOS, Linux)
**Project Type**: Single-file Python CLI application (may refactor to modules if complexity warrants)
**Performance Goals**: Sub-second response for all operations with up to 100 tasks
**Constraints**: No external dependencies, no file I/O, no network operations, single-threaded synchronous execution
**Scale/Scope**: Personal use (1 user, 1-100 tasks typical, 500 tasks maximum)

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### Principle I: Spec-Driven Development Mandate
- ✅ **PASS**: Planning phase follows approved specification from `specs/001-phase1-cli-todo/spec.md`
- ✅ **PASS**: No implementation begun; design-only phase
- ✅ **PASS**: All design decisions traceable to spec requirements (FR-001 through FR-015)

### Principle II: Agent Behavior Rules
- ✅ **PASS**: No features beyond spec requirements (5 user stories: View, Add, Mark Complete, Update, Delete)
- ✅ **PASS**: No deviation from approved specification
- ✅ **PASS**: Architecture choices serve spec requirements only (e.g., in-memory storage per FR-004)

### Principle III: Phase Governance
- ✅ **PASS**: Phase I scope maintained (CLI, in-memory, single-user)
- ✅ **PASS**: No Phase II+ features (no persistence, no authentication, no FastAPI, no databases)
- ✅ **PASS**: No Phase III+ features (no Next.js, no web interface, no APIs)
- ✅ **PASS**: No Phase IV+ features (no Docker, Kubernetes, Kafka, Dapr)
- ✅ **PASS**: No Phase V+ features (no OpenAI Agents SDK, no MCP)
- ✅ **PASS**: Architecture is Phase I-appropriate; will evolve through updated specs in future phases

### Principle IV: Technology Stack Constraints
- ✅ **PASS**: Python 3.11+ per constitutional mandate
- ✅ **PASS**: No premature framework choices (stdlib only; FastAPI reserved for Phase II)
- ✅ **PASS**: No database dependencies (Neon DB reserved for Phase II)
- ✅ **PASS**: Development tools align with constitution (pytest for testing, Black/Ruff for quality)

### Principle V: Clean Architecture Principles
- ✅ **PASS**: Separation of concerns: Task data model separate from CLI interface
- ✅ **PASS**: Business logic (task CRUD operations) separated from presentation (menu/display)
- ✅ **PASS**: Single responsibility: TaskManager handles data, CLI handles user interaction
- ✅ **PASS**: Explicit boundaries: Clear separation between models, services, and interface layers
- ✅ **PASS**: No framework lock-in: Pure Python with no external dependencies

### Principle VI: Quality and Testing Standards
- ✅ **PASS**: Type hints required for all functions per constitution
- ✅ **PASS**: Testing strategy defined: pytest for unit tests of business logic
- ✅ **PASS**: Linting/formatting: Black + Ruff configured
- ✅ **PASS**: Error handling strategy covers all edge cases from spec (invalid IDs, empty descriptions)
- ✅ **PASS**: Docstrings required for all public functions

**Constitution Compliance: ✅ APPROVED - All principles satisfied, no violations**

## Project Structure

### Documentation (this feature)

```text
specs/001-phase1-cli-todo/
├── plan.md              # This file (/sp.plan command output)
├── spec.md              # Feature specification (already exists)
├── research.md          # Phase 0 output (generated next)
├── data-model.md        # Phase 1 output (generated next)
├── quickstart.md        # Phase 1 output (user guide)
└── checklists/
    └── requirements.md  # Spec quality validation (already exists)
```

### Source Code (repository root)

```text
src/
├── models/
│   └── task.py          # Task data class
├── services/
│   └── task_manager.py  # Task CRUD operations and in-memory storage
├── cli/
│   └── interface.py     # Menu display, user input, output formatting
└── main.py              # Application entry point, main loop

tests/
├── unit/
│   ├── test_task.py              # Task model tests
│   └── test_task_manager.py     # TaskManager business logic tests
└── integration/
    └── test_cli_workflow.py      # End-to-end workflow tests
```

**Structure Decision**: Single project structure with clear module separation. While this could be a single file for simplicity, the three-layer architecture (models, services, cli) establishes clean separation of concerns and prepares for Phase II evolution where services will interact with databases instead of in-memory storage. This aligns with Constitutional Principle V (Clean Architecture) while remaining appropriately simple for Phase I scope.

## Complexity Tracking

> No constitutional violations or unjustified complexity detected. All architecture decisions serve Phase I spec requirements directly.

---

## Phase 0: Research & Design Decisions

### Data Structure Selection

**Decision**: Use Python dictionary mapping `int` (task ID) → `Task` object for in-memory storage

**Rationale**:
- O(1) lookup, insertion, deletion by task ID meets performance requirement SC-006 (100 tasks, sub-second operations)
- Natural fit for ID-based operations (FR-006, FR-007, FR-008 require task ID for operations)
- Supports sparse IDs (FR-013: deleted tasks don't renumber; ID gaps are acceptable)
- Simple, stdlib-only, no external dependencies

**Alternatives Considered**:
- **List of Task objects**: Rejected - O(n) lookup by ID, auto-renumbering on deletion violates FR-013
- **OrderedDict**: Rejected - Unnecessary complexity; insertion order not required by spec
- **SQLite in-memory database**: Rejected - Over-engineering for Phase I; database reserved for Phase II per Phase Governance

**Impacts**: TaskManager service will use dict methods (`.get()`, `.pop()`, `.values()`) for all CRUD operations

---

### ID Generation Strategy

**Decision**: Use simple integer counter starting at 1, incrementing by 1 for each new task, never reusing deleted IDs

**Rationale**:
- Meets FR-003 requirement: "unique sequential numeric ID starting from 1"
- Simple implementation: `next_id` counter attribute in TaskManager
- Never reuses IDs even after deletion (user expectation: ID 5 stays ID 5 in history)
- Thread-safe for Phase I (single-threaded per spec constraints)

**Alternatives Considered**:
- **UUID**: Rejected - Not sequential, not numeric integer, over-engineered for Phase I
- **Reuse deleted IDs**: Rejected - Confusing UX (ID 3 appears twice in session), complicates logic

**Impacts**: TaskManager tracks `next_id` attribute; increments after each task creation

---

### Error Handling Strategy

**Decision**: Raise custom exceptions from business logic (TaskManager), catch and display user-friendly messages in CLI layer

**Rationale**:
- Clean separation: Business logic (services) doesn't know about presentation (CLI)
- Meets FR-011 requirement: "clear error messages for invalid inputs"
- Testable: Unit tests can assert exceptions; integration tests verify user sees friendly messages
- Aligns with Clean Architecture Principle V (separation of concerns)

**Custom Exceptions**:
- `TaskNotFoundError`: Raised when invalid task ID provided (FR-010 validation)
- `EmptyDescriptionError`: Raised when description is empty/whitespace (FR-009 validation)
- `InvalidInputError`: Raised for malformed input (e.g., non-numeric ID)

**Error Flow**:
1. User provides input via CLI
2. CLI validates basic format, raises `InvalidInputError` for non-numeric IDs
3. CLI calls TaskManager method
4. TaskManager validates business rules, raises domain exceptions
5. CLI catches exceptions, displays user-friendly error from spec edge cases
6. Application returns to main menu (FR-015: continuous loop)

**Alternatives Considered**:
- **Return error codes/tuples**: Rejected - Forces error checking at every call site, easy to ignore
- **Print errors from TaskManager**: Rejected - Violates separation of concerns; business logic shouldn't know about presentation

**Impacts**: All TaskManager methods may raise exceptions; CLI must handle with try/except blocks

---

### CLI Architecture Pattern

**Decision**: Menu-driven loop with command pattern - each menu choice maps to a TaskManager method call

**Rationale**:
- Meets FR-001: "text-based menu interface displaying all available operations"
- Meets FR-015: "run continuously in a loop, returning to main menu after each operation"
- Simple state machine: display menu → get choice → execute action → display result → loop
- Testable: Integration tests can simulate user input sequences

**Menu Structure**:
```
=== Todo Application ===
1. View all tasks
2. Add a task
3. Mark task complete/incomplete
4. Update task description
5. Delete a task
6. Exit
Enter your choice:
```

**Control Flow**:
```python
while True:
    display_menu()
    choice = get_user_input()

    if choice == '6':  # Exit
        break

    try:
        execute_action(choice)
    except CustomException as e:
        display_error(e)

    # Loop continues
```

**Alternatives Considered**:
- **Command-line arguments** (e.g., `todo add "task"`): Rejected - Doesn't meet FR-015 continuous loop requirement
- **REPL with command parsing** (e.g., `> add Buy milk`): Rejected - More complex, spec requires menu-based interface

**Impacts**: CLI module provides `display_menu()`, `get_user_input()`, `execute_action()`, `display_error()` functions

---

### Input Validation Strategy

**Decision**: Two-layer validation: CLI validates format (numeric, non-empty), TaskManager validates business rules (ID exists, description non-empty after strip)

**Rationale**:
- CLI layer: Validates user input format before calling business logic
  - Checks if ID input is numeric (edge case: "abc" should show "Invalid task ID")
  - Prevents type errors from propagating
- TaskManager layer: Validates business rules
  - Checks if task ID exists in storage (FR-010)
  - Checks if description is non-empty after `.strip()` (FR-009)
- Separation of concerns: Format validation (presentation) vs. business rule validation (domain)

**Validation Rules (from spec edge cases)**:
- Non-numeric ID: CLI catches, displays "Invalid task ID. Please enter a number."
- Non-existent ID: TaskManager catches, raises TaskNotFoundError → CLI displays "Task not found. Please provide a valid task ID."
- Empty description: TaskManager catches, raises EmptyDescriptionError → CLI displays "Task description cannot be empty. Please enter a description."
- Invalid menu choice: CLI catches, displays "Invalid choice. Please select a valid option from the menu."

**Impacts**: CLI has input parsing functions; TaskManager has validation logic in each method

---

## Phase 1: Design Artifacts

### Data Model (see data-model.md)

**Task Entity**:
- **Attributes**: `id: int`, `description: str`, `completed: bool`
- **Validation**: Description must be non-empty after strip; ID is immutable; completed defaults to False
- **Methods**: None needed (data class); business logic lives in TaskManager service

**TaskManager Service**:
- **State**: `tasks: dict[int, Task]`, `next_id: int`
- **Methods**:
  - `add_task(description: str) -> Task`
  - `get_task(task_id: int) -> Task`
  - `get_all_tasks() -> list[Task]`
  - `update_task(task_id: int, description: str) -> Task`
  - `delete_task(task_id: int) -> None`
  - `toggle_complete(task_id: int) -> Task`

### API Contracts (N/A for Phase I)

**Rationale**: Phase I is a standalone CLI application with no external interfaces. No REST/GraphQL APIs exist. The "contract" is the function signatures in TaskManager, documented in data-model.md. API contracts are deferred to Phase II (FastAPI backend).

### Quickstart Guide (see quickstart.md)

**Purpose**: User-facing guide explaining how to run the application and use each feature

**Sections**:
1. Prerequisites (Python 3.11+ installed)
2. Running the Application (`python src/main.py`)
3. Feature Walkthrough (each menu option with examples)
4. Limitations (no persistence reminder)

---

## Constitution Re-Check (Post-Design)

Re-evaluating constitutional compliance after detailed design:

### Principle I: Spec-Driven Development Mandate
- ✅ **PASS**: All design decisions traceable to spec requirements
- ✅ **PASS**: No implementation yet; ready for task breakdown phase

### Principle II: Agent Behavior Rules
- ✅ **PASS**: No features beyond spec (CRUD + mark complete only)
- ✅ **PASS**: No abstractions beyond what spec requires (e.g., no plugin system, no config files)

### Principle III: Phase Governance
- ✅ **PASS**: No Phase II+ features in design (confirmed: no FastAPI, no SQLModel, no Neon DB, no file I/O)
- ✅ **PASS**: Architecture appropriate for Phase I; evolution path noted for Phase II (TaskManager storage backend will change)

### Principle IV: Technology Stack Constraints
- ✅ **PASS**: Python 3.11+ only; stdlib only; no external dependencies
- ✅ **PASS**: Testing with pytest (allowed development tool)

### Principle V: Clean Architecture Principles
- ✅ **PASS**: Three-layer architecture maintained (models / services / cli)
- ✅ **PASS**: Business logic (TaskManager) independent of presentation (CLI)
- ✅ **PASS**: Task model has single responsibility (data representation)
- ✅ **PASS**: No framework dependencies (pure Python)

### Principle VI: Quality and Testing Standards
- ✅ **PASS**: Type hints specified for all functions in design
- ✅ **PASS**: Error handling strategy defined and compliant
- ✅ **PASS**: Testing strategy covers unit (business logic) and integration (workflows)
- ✅ **PASS**: Docstrings required for all public functions

**Final Constitution Compliance: ✅ APPROVED**

---

## Next Steps

1. **Generate detailed design documents**:
   - `data-model.md`: Complete Task class and TaskManager service specifications
   - `quickstart.md`: User guide for running and using the application

2. **Execute `/sp.tasks` command**: Generate task breakdown (tasks.md) with:
   - Phase 1: Setup (project structure, dependencies)
   - Phase 2: Foundational (Task model, TaskManager service)
   - Phase 3-7: User story implementations (one phase per user story, P1-P5)
   - Phase 8: Polish (documentation, testing, validation)

3. **Implementation order** (per user story priorities):
   - P1: View tasks (foundation)
   - P2: Add tasks (MVP with P1)
   - P3: Mark complete/incomplete
   - P4: Update task description
   - P5: Delete task

4. **Validation gates**:
   - All tests pass (unit + integration)
   - Constitution compliance verified
   - quickstart.md walkthrough successfully executed

---

**Planning Phase Complete** | **Ready for Task Breakdown** (`/sp.tasks`)
