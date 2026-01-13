# Research & Design Decisions: Phase I - CLI Todo Application

**Date**: 2025-12-29
**Feature**: Phase I - CLI Todo Application
**Branch**: `001-phase1-cli-todo`

## Purpose

This document consolidates all research findings and design decisions made during Phase 0 planning. All decisions are traceable to specification requirements and constitutional principles.

---

## Decision 1: Data Structure Selection

**Question**: What in-memory data structure should store tasks for O(1) ID-based access?

**Options Evaluated**:

1. **Python List of Task Objects**
   - **Pros**: Simple, ordered, supports iteration
   - **Cons**: O(n) lookup by ID; auto-renumbering on deletion violates FR-013
   - **Verdict**: ❌ Rejected

2. **Python Dictionary (int → Task)**
   - **Pros**: O(1) lookup/insert/delete; supports sparse IDs; stdlib only
   - **Cons**: None significant for this use case
   - **Verdict**: ✅ **Selected**

3. **OrderedDict**
   - **Pros**: Maintains insertion order; O(1) operations
   - **Cons**: Insertion order not required by spec; unnecessary complexity
   - **Verdict**: ❌ Rejected (over-engineering)

4. **SQLite In-Memory Database**
   - **Pros**: SQL query capabilities, relational model
   - **Cons**: Over-engineering for Phase I; databases reserved for Phase II per Phase Governance (Constitution Principle III)
   - **Verdict**: ❌ Rejected (constitutional violation)

**Decision**: Use Python `dict[int, Task]` for in-memory task storage

**Rationale**:
- Meets performance requirement SC-006 (100 tasks, sub-second operations with O(1) access)
- Directly supports ID-based operations (FR-006, FR-007, FR-008)
- Allows sparse IDs after deletion (FR-013: no automatic renumbering)
- Stdlib only, no external dependencies (Phase I constraint)

**Impacts**:
- TaskManager service uses dict methods: `.get()`, `.pop()`, `.values()`, `.__setitem__()`
- Task IDs must be integers (enforced by type hints)

---

## Decision 2: ID Generation Strategy

**Question**: How should unique sequential task IDs be generated starting from 1?

**Options Evaluated**:

1. **Simple Integer Counter (1, 2, 3, ...)**
   - **Pros**: Meets FR-003 exactly; simple; never reuses IDs; thread-safe for single-threaded app
   - **Cons**: None for Phase I scope
   - **Verdict**: ✅ **Selected**

2. **UUID (Universally Unique Identifier)**
   - **Pros**: Guaranteed uniqueness even across systems
   - **Cons**: Not sequential; not numeric integer; violates FR-003 requirement
   - **Verdict**: ❌ Rejected (doesn't meet spec)

3. **Reuse Deleted IDs (e.g., find lowest available ID)**
   - **Pros**: Maximizes ID space utilization
   - **Cons**: Confusing UX (ID 3 could appear twice in different sessions); complicates logic
   - **Verdict**: ❌ Rejected (poor UX, unnecessary complexity)

**Decision**: Use `next_id` counter attribute in TaskManager, starting at 1, incrementing after each task creation

**Rationale**:
- Directly implements FR-003: "unique sequential numeric ID starting from 1"
- Simple implementation: single integer attribute
- Never reuses IDs (user expectation: ID 5 remains ID 5 in conversation history)
- Thread-safe for Phase I (single-threaded per spec constraints)

**Impacts**:
- TaskManager initializes `next_id = 1` in `__init__`
- `add_task()` method assigns current `next_id` to new task, then increments
- Deleted task IDs are never reused

---

## Decision 3: Error Handling Architecture

**Question**: How should the application handle invalid inputs and display user-friendly error messages?

**Options Evaluated**:

1. **Exceptions with Custom Types**
   - **Pros**: Clean separation of concerns; testable; aligns with Clean Architecture (Principle V)
   - **Cons**: Requires try/except blocks in CLI
   - **Verdict**: ✅ **Selected**

2. **Return Error Codes or Result Tuples**
   - **Pros**: Explicit error handling at call site
   - **Cons**: Forces error checking everywhere; easy to ignore; clutters business logic
   - **Verdict**: ❌ Rejected (error-prone, violates clean architecture)

3. **Print Errors Directly from Business Logic**
   - **Pros**: Simple, fewer layers
   - **Cons**: Violates separation of concerns; business logic shouldn't know about presentation
   - **Verdict**: ❌ Rejected (architectural violation)

**Decision**: Raise custom exceptions from TaskManager, catch in CLI layer, display user-friendly messages

**Custom Exception Types**:
- **`TaskNotFoundError`**: Raised when task ID doesn't exist (FR-010 validation failure)
- **`EmptyDescriptionError`**: Raised when description is empty/whitespace-only (FR-009 validation failure)
- **`InvalidInputError`**: Raised by CLI for malformed input (e.g., non-numeric ID)

**Error Flow**:
```
User Input (CLI)
    ↓
CLI Format Validation (numeric check)
    ↓ (if invalid format)
    ├─→ Raise InvalidInputError → Display "Invalid task ID. Please enter a number."
    ↓ (if valid format)
TaskManager Business Logic (existence check, empty check)
    ↓ (if business rule violated)
    ├─→ Raise TaskNotFoundError/EmptyDescriptionError → Display spec-defined error message
    ↓ (if valid)
Operation Succeeds → Display success message
    ↓
Return to Main Menu (FR-015 loop)
```

**Rationale**:
- Meets FR-011 requirement: "clear error messages for invalid inputs"
- Clean Architecture Principle V: Business logic (TaskManager) independent of presentation (CLI)
- Testable: Unit tests assert exceptions raised; integration tests verify user-friendly messages displayed
- Error messages map directly to spec edge cases

**Impacts**:
- All TaskManager methods declare exception types in signatures
- CLI wraps all TaskManager calls in try/except blocks
- Error messages stored as constants in CLI module (spec-compliant wording)

---

## Decision 4: CLI Architecture Pattern

**Question**: What control flow pattern should implement the menu-driven interface?

**Options Evaluated**:

1. **Menu-Driven Loop (Display → Choice → Execute → Loop)**
   - **Pros**: Meets FR-001 (menu interface) and FR-015 (continuous loop); simple state machine
   - **Cons**: None for this spec
   - **Verdict**: ✅ **Selected**

2. **Command-Line Arguments (e.g., `python todo.py add "task"`)**
   - **Pros**: Common CLI pattern; scriptable
   - **Cons**: Doesn't meet FR-015 requirement (continuous loop returning to menu)
   - **Verdict**: ❌ Rejected (doesn't meet spec)

3. **REPL with Command Parsing (e.g., `> add Buy milk`)**
   - **Pros**: Flexible, REPL-style interaction
   - **Cons**: More complex parsing; spec explicitly requires menu-based interface (FR-001)
   - **Verdict**: ❌ Rejected (spec doesn't require this complexity)

**Decision**: Implement menu-driven loop with numbered options (1-6), continuous until user selects "Exit"

**Menu Structure** (meets FR-001):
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

**Control Flow** (meets FR-015):
```python
while True:
    display_menu()
    choice = get_user_input()

    if choice == '6':  # Exit option (FR-014)
        break

    try:
        execute_action(choice, task_manager)
    except (TaskNotFoundError, EmptyDescriptionError, InvalidInputError) as e:
        display_error(e)

    # Loop continues, returns to menu
```

**Rationale**:
- Directly implements FR-001: "text-based menu interface displaying all available operations"
- Directly implements FR-015: "run continuously in a loop, returning to main menu after each operation until the user chooses to exit"
- Simple state machine: 6 states (5 operations + exit)
- Testable: Integration tests can simulate user input sequences

**Impacts**:
- CLI module provides: `display_menu()`, `get_user_input()`, `execute_action()`, `display_error()`
- Each menu option (1-5) maps to one TaskManager method call
- Exit option (6) cleanly breaks loop and terminates application (FR-014)

---

## Decision 5: Input Validation Strategy

**Question**: Where should input validation occur (CLI vs. business logic)?

**Options Evaluated**:

1. **Two-Layer Validation (CLI format + TaskManager business rules)**
   - **Pros**: Clean separation of concerns; format validation at boundary, business rules in domain
   - **Cons**: Validation logic in two places
   - **Verdict**: ✅ **Selected**

2. **All Validation in CLI**
   - **Pros**: Single validation location
   - **Cons**: CLI must know business rules; violates separation of concerns
   - **Verdict**: ❌ Rejected (architectural smell)

3. **All Validation in TaskManager**
   - **Pros**: Business logic owns all validation
   - **Cons**: Must handle type errors for non-numeric IDs; domain logic handling presentation-level format issues
   - **Verdict**: ❌ Rejected (domain shouldn't validate input format)

**Decision**: CLI validates input format; TaskManager validates business rules

**Validation Layers**:

| Layer | Validates | Raises | Example |
|-------|-----------|--------|---------|
| CLI | Input format (numeric, non-null) | `InvalidInputError` | User enters "abc" for task ID → "Invalid task ID. Please enter a number." |
| TaskManager | Business rules (ID exists, description non-empty after strip) | `TaskNotFoundError`, `EmptyDescriptionError` | User enters ID 99 but only 3 tasks exist → "Task not found. Please provide a valid task ID." |

**Validation Rules** (from spec edge cases):
- **Non-numeric ID**: CLI validates, displays "Invalid task ID. Please enter a number."
- **Non-existent ID**: TaskManager validates, raises TaskNotFoundError → CLI displays "Task not found. Please provide a valid task ID."
- **Empty description**: TaskManager validates (after `.strip()`), raises EmptyDescriptionError → CLI displays "Task description cannot be empty. Please enter a description."
- **Invalid menu choice**: CLI validates, displays "Invalid choice. Please select a valid option from the menu."

**Rationale**:
- Clean separation: Format validation (presentation concern) vs. business rule validation (domain concern)
- Prevents type errors before reaching business logic
- Each layer validates what it owns: CLI owns input format, TaskManager owns business rules
- Aligns with Clean Architecture Principle V (separation of concerns)

**Impacts**:
- CLI provides `validate_numeric_input()` helper function
- TaskManager methods always receive correct types (int, str)
- TaskManager performs business validation (`.strip()` on descriptions, `.get()` for ID existence)

---

## Best Practices Applied

### Python 3.11+ Features
- **Type Hints**: All functions use type annotations (`def add_task(description: str) -> Task`)
- **Dataclasses**: Task entity uses `@dataclass` decorator for automatic `__init__`, `__repr__`, `__eq__`
- **Dict Type Hints**: Modern syntax `dict[int, Task]` instead of `Dict[int, Task]`

### Clean Architecture (Constitutional Principle V)
- **Models Layer**: Task data class (pure data, no behavior)
- **Services Layer**: TaskManager (business logic, storage management)
- **CLI Layer**: Interface module (user interaction, display formatting)
- **No Cross-Layer Dependencies**: CLI depends on TaskManager; TaskManager depends on Task; no reverse dependencies

### Testing Strategy (Constitutional Principle VI)
- **Unit Tests**: Test TaskManager methods in isolation (mocked dependencies if needed)
- **Integration Tests**: Test complete workflows (CLI → TaskManager → Task)
- **Test Framework**: pytest (industry standard, rich assertion library)

### Code Quality (Constitutional Principle VI)
- **Linting**: Ruff (modern, fast Python linter)
- **Formatting**: Black (uncompromising code formatter)
- **Type Checking**: mypy (static type checker for type hints)

---

## Research Summary

All Phase 0 research complete. Key decisions:

1. ✅ **Data Structure**: `dict[int, Task]` for O(1) ID-based access
2. ✅ **ID Generation**: Simple integer counter starting at 1, never reusing IDs
3. ✅ **Error Handling**: Custom exceptions raised from business logic, caught in CLI
4. ✅ **CLI Pattern**: Menu-driven loop (display → choice → execute → repeat)
5. ✅ **Validation**: Two-layer (CLI format validation + TaskManager business validation)

**Constitutional Compliance**: All decisions verified against six constitutional principles. No violations detected.

**Ready for Phase 1**: Proceed to detailed data model specification (data-model.md) and user guide (quickstart.md).
