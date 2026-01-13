# Data Model: Phase I - CLI Todo Application

**Date**: 2025-12-29
**Feature**: Phase I - CLI Todo Application
**Branch**: `001-phase1-cli-todo`

## Overview

This document defines the complete data model for Phase I, including the Task entity and TaskManager service. All definitions are derived from the feature specification's Key Entities section (spec.md lines 154-157) and functional requirements (FR-001 through FR-015).

---

## Task Entity

### Purpose
Represents a single todo item with a unique identifier, user-provided description, and completion status.

### Attributes

| Attribute | Type | Required | Default | Mutable | Description |
|-----------|------|----------|---------|---------|-------------|
| `id` | `int` | Yes | (assigned by TaskManager) | No | Unique numeric identifier, sequential starting from 1 (FR-003) |
| `description` | `str` | Yes | N/A | Yes | Text description of what needs to be done, non-empty after strip (FR-009) |
| `completed` | `bool` | Yes | `False` | Yes | Indicates whether the task is complete; defaults to incomplete (spec line 157) |

### Constraints & Validation

**ID Constraints (spec line 155)**:
- Must be positive integer (>= 1)
- Immutable after assignment
- Unique within task list (enforced by TaskManager)
- Sequential (IDs are assigned 1, 2, 3, ...) per FR-003
- Never reused after deletion (FR-013: "preserve task IDs when tasks are deleted")

**Description Constraints (spec line 156, FR-009)**:
- Must be non-empty string after trimming whitespace
- Validation: `len(description.strip()) > 0`
- No maximum length enforced (assumption: < 500 characters for display, spec line 195)
- Mutable (FR-007: users can update descriptions)

**Completed Constraints (spec line 157)**:
- Boolean value (True or False)
- Defaults to False when task is created (spec: "defaults to False/incomplete")
- Toggleable (FR-006: mark complete or incomplete)

### Python Implementation Signature

```python
from dataclasses import dataclass

@dataclass
class Task:
    """
    Represents a single todo item.

    Attributes:
        id: Unique numeric identifier (positive integer, immutable)
        description: Text description of the task (non-empty, mutable)
        completed: Boolean indicating completion status (defaults to False)
    """
    id: int
    description: str
    completed: bool = False

    def __post_init__(self) -> None:
        """Validates task attributes after initialization."""
        if self.id < 1:
            raise ValueError("Task ID must be a positive integer (>= 1)")
        if not self.description or not self.description.strip():
            raise ValueError("Task description cannot be empty")
```

### Business Rules

1. **Immutable ID**: Once assigned, a task's ID never changes (spec line 155: "immutable")
2. **Mutable Description**: Task descriptions can be updated via TaskManager.update_task() (FR-007)
3. **Toggleable Status**: Completion status can be changed via TaskManager.toggle_complete() (FR-006)
4. **No Deletion Logic**: Task entity doesn't handle its own deletion; TaskManager removes tasks from storage

### State Transitions

```
[Created] ---(defaults to)---> [Incomplete] (completed=False)
             |
             v
[Incomplete] ---toggle_complete()---> [Complete] (completed=True)
             ^                              |
             |___________toggle_complete()__|
```

---

## TaskManager Service

### Purpose
Manages in-memory task storage, ID generation, and all CRUD operations. Acts as the single source of truth for the task list during runtime.

### State

| Attribute | Type | Description |
|-----------|------|-------------|
| `tasks` | `dict[int, Task]` | In-memory storage mapping task ID to Task object |
| `next_id` | `int` | Counter for generating sequential task IDs, starts at 1 |

### Methods

#### `__init__() -> None`
**Purpose**: Initializes TaskManager with empty task storage and ID counter

**Parameters**: None

**Returns**: None

**Side Effects**:
- Initializes `tasks` as empty dictionary `{}`
- Initializes `next_id` to `1`

**Implementation Signature**:
```python
def __init__(self) -> None:
    """Initialize TaskManager with empty task storage."""
    self.tasks: dict[int, Task] = {}
    self.next_id: int = 1
```

---

#### `add_task(description: str) -> Task`
**Purpose**: Creates a new task with the provided description and adds it to storage (FR-002)

**Parameters**:
- `description` (str): Text description of the task (will be stripped of whitespace)

**Returns**: `Task` - The newly created task object

**Raises**:
- `EmptyDescriptionError`: If description is empty or whitespace-only (FR-009)

**Side Effects**:
- Creates new Task object with current `next_id`
- Adds task to `tasks` dictionary
- Increments `next_id` counter
- Task defaults to incomplete (completed=False)

**Business Rules**:
- Description is stripped before validation: `description.strip()`
- Task ID is assigned sequentially (FR-003)
- Task is marked incomplete by default (spec line 157)

**Implementation Signature**:
```python
def add_task(self, description: str) -> Task:
    """
    Add a new task to the task list.

    Args:
        description: Text description of the task (non-empty after strip)

    Returns:
        The newly created Task object

    Raises:
        EmptyDescriptionError: If description is empty or whitespace-only
    """
    cleaned_desc = description.strip()
    if not cleaned_desc:
        raise EmptyDescriptionError("Task description cannot be empty. Please enter a description.")

    task = Task(id=self.next_id, description=cleaned_desc, completed=False)
    self.tasks[self.next_id] = task
    self.next_id += 1
    return task
```

---

#### `get_task(task_id: int) -> Task`
**Purpose**: Retrieves a task by its ID

**Parameters**:
- `task_id` (int): The unique identifier of the task to retrieve

**Returns**: `Task` - The task object with the specified ID

**Raises**:
- `TaskNotFoundError`: If no task exists with the given ID (FR-010)

**Side Effects**: None (read-only operation)

**Implementation Signature**:
```python
def get_task(self, task_id: int) -> Task:
    """
    Retrieve a task by its ID.

    Args:
        task_id: The unique identifier of the task

    Returns:
        The Task object with the specified ID

    Raises:
        TaskNotFoundError: If no task exists with the given ID
    """
    task = self.tasks.get(task_id)
    if task is None:
        raise TaskNotFoundError(f"Task not found. Please provide a valid task ID.")
    return task
```

---

#### `get_all_tasks() -> list[Task]`
**Purpose**: Retrieves all tasks in the task list (FR-005)

**Parameters**: None

**Returns**: `list[Task]` - List of all Task objects, ordered by ID (ascending)

**Raises**: None (returns empty list if no tasks)

**Side Effects**: None (read-only operation)

**Business Rules**:
- Returns empty list when no tasks exist (spec edge case: "No tasks found")
- Tasks are sorted by ID for consistent display (FR-005: "tasks are numbered sequentially")

**Implementation Signature**:
```python
def get_all_tasks(self) -> list[Task]:
    """
    Retrieve all tasks in the task list.

    Returns:
        List of all Task objects, sorted by ID (ascending)
    """
    return sorted(self.tasks.values(), key=lambda t: t.id)
```

---

#### `update_task(task_id: int, description: str) -> Task`
**Purpose**: Updates the description of an existing task (FR-007)

**Parameters**:
- `task_id` (int): The unique identifier of the task to update
- `description` (str): New description for the task (will be stripped)

**Returns**: `Task` - The updated task object

**Raises**:
- `TaskNotFoundError`: If no task exists with the given ID (FR-010)
- `EmptyDescriptionError`: If new description is empty or whitespace-only (FR-009)

**Side Effects**:
- Modifies the `description` attribute of the existing Task object
- Task ID and completed status remain unchanged (spec: "task ID and completion status remain unchanged")

**Business Rules**:
- Description is stripped before validation
- Only the description is updated; ID and completed status are immutable in this operation
- Validation same as add_task (non-empty after strip)

**Implementation Signature**:
```python
def update_task(self, task_id: int, description: str) -> Task:
    """
    Update the description of an existing task.

    Args:
        task_id: The unique identifier of the task to update
        description: New description for the task (non-empty after strip)

    Returns:
        The updated Task object

    Raises:
        TaskNotFoundError: If no task exists with the given ID
        EmptyDescriptionError: If new description is empty or whitespace-only
    """
    task = self.get_task(task_id)  # Raises TaskNotFoundError if not found

    cleaned_desc = description.strip()
    if not cleaned_desc:
        raise EmptyDescriptionError("Task description cannot be empty. Please enter a description.")

    task.description = cleaned_desc
    return task
```

---

#### `delete_task(task_id: int) -> None`
**Purpose**: Removes a task from the task list (FR-008)

**Parameters**:
- `task_id` (int): The unique identifier of the task to delete

**Returns**: None

**Raises**:
- `TaskNotFoundError`: If no task exists with the given ID (FR-010)

**Side Effects**:
- Removes task from `tasks` dictionary
- Task ID is never reused (FR-013: `next_id` counter is never decremented)

**Business Rules**:
- Deleted task IDs are not reused (FR-013: "preserve task IDs when tasks are deleted")
- Remaining tasks keep their original IDs (no renumbering)
- ID gaps are acceptable (e.g., if ID 2 is deleted, list shows [1, 3, 4, ...])

**Implementation Signature**:
```python
def delete_task(self, task_id: int) -> None:
    """
    Delete a task from the task list.

    Args:
        task_id: The unique identifier of the task to delete

    Raises:
        TaskNotFoundError: If no task exists with the given ID
    """
    if task_id not in self.tasks:
        raise TaskNotFoundError("Task not found. Please provide a valid task ID.")

    del self.tasks[task_id]
    # Note: next_id is NOT decremented; deleted IDs are never reused
```

---

#### `toggle_complete(task_id: int) -> Task`
**Purpose**: Toggles the completion status of a task between complete and incomplete (FR-006)

**Parameters**:
- `task_id` (int): The unique identifier of the task to toggle

**Returns**: `Task` - The task object with updated completion status

**Raises**:
- `TaskNotFoundError`: If no task exists with the given ID (FR-010)

**Side Effects**:
- Flips the `completed` attribute: `False` → `True` or `True` → `False`
- Task ID and description remain unchanged

**Business Rules**:
- Single method handles both marking complete and marking incomplete (toggles current state)
- Idempotent: Calling twice returns task to original state

**Implementation Signature**:
```python
def toggle_complete(self, task_id: int) -> Task:
    """
    Toggle the completion status of a task (complete ↔ incomplete).

    Args:
        task_id: The unique identifier of the task to toggle

    Returns:
        The Task object with updated completion status

    Raises:
        TaskNotFoundError: If no task exists with the given ID
    """
    task = self.get_task(task_id)  # Raises TaskNotFoundError if not found
    task.completed = not task.completed
    return task
```

---

## Custom Exceptions

### Purpose
Domain-specific exceptions for business rule violations, enabling clean error handling and user-friendly messages.

### Exception Hierarchy

```
Exception (built-in)
    ↓
TodoAppError (base custom exception)
    ├─→ TaskNotFoundError
    ├─→ EmptyDescriptionError
    └─→ InvalidInputError
```

### Exception Definitions

#### `TodoAppError`
**Purpose**: Base exception for all todo application errors

**Implementation**:
```python
class TodoAppError(Exception):
    """Base exception for all todo application errors."""
    pass
```

#### `TaskNotFoundError`
**Purpose**: Raised when attempting to operate on a non-existent task ID (FR-010 validation failure)

**When Raised**:
- `get_task()` when ID doesn't exist
- `update_task()` when ID doesn't exist
- `delete_task()` when ID doesn't exist
- `toggle_complete()` when ID doesn't exist

**User-Facing Message** (displayed by CLI):
- "Task not found. Please provide a valid task ID."

**Implementation**:
```python
class TaskNotFoundError(TodoAppError):
    """Raised when a task ID does not exist in storage."""
    pass
```

#### `EmptyDescriptionError`
**Purpose**: Raised when task description is empty or whitespace-only (FR-009 validation failure)

**When Raised**:
- `add_task()` when description is empty/whitespace after strip
- `update_task()` when new description is empty/whitespace after strip

**User-Facing Message** (displayed by CLI):
- "Task description cannot be empty. Please enter a description."

**Implementation**:
```python
class EmptyDescriptionError(TodoAppError):
    """Raised when task description is empty or whitespace-only."""
    pass
```

#### `InvalidInputError`
**Purpose**: Raised by CLI layer when user input is malformed (e.g., non-numeric task ID)

**When Raised** (by CLI, not TaskManager):
- User enters non-numeric value when task ID expected (spec edge case: "abc" instead of 1)
- User enters invalid menu choice (not 1-6)

**User-Facing Messages** (displayed by CLI):
- "Invalid task ID. Please enter a number."
- "Invalid choice. Please select a valid option from the menu."

**Implementation**:
```python
class InvalidInputError(TodoAppError):
    """Raised when user input is malformed or invalid format."""
    pass
```

---

## Data Flow Diagrams

### Add Task Flow
```
User Input: "Buy milk"
    ↓
CLI: get_user_input() → description = "Buy milk"
    ↓
CLI: validate description is not empty (basic check)
    ↓
CLI: task_manager.add_task("Buy milk")
    ↓
TaskManager: description.strip() → "Buy milk"
    ↓
TaskManager: validate len(cleaned_desc) > 0 ✅
    ↓
TaskManager: task = Task(id=next_id, description="Buy milk", completed=False)
    ↓
TaskManager: tasks[next_id] = task
    ↓
TaskManager: next_id += 1
    ↓
TaskManager: return task
    ↓
CLI: display success message "Task added successfully: [1] Buy milk"
    ↓
Return to main menu
```

### View Tasks Flow
```
User selects "View all tasks"
    ↓
CLI: task_manager.get_all_tasks()
    ↓
TaskManager: return sorted(tasks.values(), key=lambda t: t.id)
    ↓
CLI: if len(tasks) == 0 → display "No tasks found. Add your first task to get started!"
CLI: else → display formatted list:
    [1] [ ] Buy milk
    [2] [✓] Write report
    [3] [ ] Call dentist
    ↓
Return to main menu
```

### Toggle Complete Flow
```
User selects "Mark task complete/incomplete"
    ↓
CLI: prompt "Enter task ID:"
    ↓
User Input: "1"
    ↓
CLI: validate input is numeric ✅
    ↓
CLI: task_id = int("1") → 1
    ↓
CLI: task_manager.toggle_complete(1)
    ↓
TaskManager: task = get_task(1) → Task(id=1, description="Buy milk", completed=False)
    ↓
TaskManager: task.completed = not False → True
    ↓
TaskManager: return task
    ↓
CLI: display "Task marked as complete: [1] Buy milk"
    ↓
Return to main menu
```

---

## Storage Schema (In-Memory)

### TaskManager.tasks Dictionary Structure

**Type**: `dict[int, Task]`

**Example State** (after adding 3 tasks, deleting ID 2):
```python
{
    1: Task(id=1, description="Buy milk", completed=False),
    # ID 2 was deleted (gap in IDs)
    3: Task(id=3, description="Write report", completed=True),
    4: Task(id=4, description="Call dentist", completed=False)
}
```

**Key Properties**:
- Keys are task IDs (positive integers)
- Values are Task objects
- Keys may have gaps (deleted tasks leave holes)
- Order is not guaranteed (Python dict since 3.7+ maintains insertion order, but we sort on retrieval)

### Memory Footprint Estimation

**Assumptions** (from spec line 197):
- Typical use: 1-100 tasks
- Maximum supported: 500 tasks (implied by "Application will handle typical personal todo list sizes (1-100 tasks)")

**Per-Task Memory** (approximate):
- Task object: ~200 bytes (Python object overhead + 3 attributes)
- Task ID (int): ~28 bytes
- Description (str): ~50-100 bytes (average ~50 characters)
- Completed (bool): ~28 bytes

**Total for 100 tasks**: ~20-40 KB (negligible memory usage)
**Total for 500 tasks**: ~100-200 KB (well within acceptable limits)

**Performance**: O(1) lookup, insert, delete meets SC-006 requirement ("100 tasks without performance degradation")

---

## Validation Summary

All data model definitions are traceable to specification requirements:

| Entity/Method | Spec Requirement | Validation |
|---------------|------------------|------------|
| Task.id | FR-003 (sequential numeric ID starting from 1) | ✅ int >= 1, assigned by TaskManager |
| Task.description | FR-009 (non-empty after trim) | ✅ Validated in add_task() and update_task() |
| Task.completed | Spec line 157 (defaults to False) | ✅ Default parameter in Task dataclass |
| add_task() | FR-002 (allow users to add tasks) | ✅ Creates Task, stores in dict, increments ID |
| get_all_tasks() | FR-005 (view all tasks with ID, description, status) | ✅ Returns sorted list of all tasks |
| update_task() | FR-007 (update task descriptions by ID) | ✅ Modifies description, validates non-empty |
| delete_task() | FR-008 (delete tasks by ID) | ✅ Removes from dict, preserves IDs (FR-013) |
| toggle_complete() | FR-006 (mark tasks complete/incomplete by ID) | ✅ Toggles completed boolean |
| TaskNotFoundError | FR-010 (validate task IDs exist) | ✅ Raised when ID not in tasks dict |
| EmptyDescriptionError | FR-009 (validate descriptions non-empty) | ✅ Raised when description empty after strip |

**Data Model Complete** | **Ready for Implementation** (`/sp.tasks`)
