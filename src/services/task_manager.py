"""
TaskManager service for the Todo CLI application.

This module provides the TaskManager service that manages in-memory task storage,
ID generation, and all CRUD operations.
"""

from models.exceptions import EmptyDescriptionError, TaskNotFoundError
from models.task import Task


class TaskManager:
    """
    Manages in-memory task storage, ID generation, and CRUD operations.

    This service acts as the single source of truth for the task list during
    runtime. It provides methods for creating, reading, updating, and deleting
    tasks, as well as toggling completion status.

    Attributes:
        tasks: Dictionary mapping task ID (int) to Task objects
        next_id: Counter for generating sequential task IDs, starts at 1

    References:
        - FR-004: In-memory storage
        - research.md decision 1: dict[int, Task] storage for O(1) access
    """

    def __init__(self) -> None:
        """Initialize TaskManager with empty task storage."""
        self.tasks: dict[int, Task] = {}
        self.next_id: int = 1

    def get_task(self, task_id: int) -> Task:
        """
        Retrieve a task by its ID.

        Args:
            task_id: The unique identifier of the task

        Returns:
            The Task object with the specified ID

        Raises:
            TaskNotFoundError: If no task exists with the given ID

        References:
            - FR-010: Validate task IDs exist
        """
        task = self.tasks.get(task_id)
        if task is None:
            raise TaskNotFoundError("Task not found. Please provide a valid task ID.")
        return task

    def get_all_tasks(self) -> list[Task]:
        """
        Retrieve all tasks in the task list.

        Returns:
            List of all Task objects, sorted by ID (ascending)

        References:
            - FR-005: View all tasks
            - spec.md line 22: Sequential numbering
        """
        return sorted(self.tasks.values(), key=lambda t: t.id)

    def add_task(self, description: str) -> Task:
        """
        Add a new task to the task list.

        Args:
            description: Text description of the task (non-empty after strip)

        Returns:
            The newly created Task object

        Raises:
            EmptyDescriptionError: If description is empty or whitespace-only

        References:
            - FR-002: Add tasks
            - FR-003: Sequential ID assignment
            - FR-009: Validate non-empty description
            - spec.md lines 37-38: Add task acceptance criteria
        """
        cleaned_desc = description.strip()
        if not cleaned_desc:
            raise EmptyDescriptionError(
                "Task description cannot be empty. Please enter a description."
            )

        task = Task(id=self.next_id, description=cleaned_desc, completed=False)
        self.tasks[self.next_id] = task
        self.next_id += 1
        return task

    def toggle_complete(self, task_id: int) -> Task:
        """
        Toggle the completion status of a task (complete ↔ incomplete).

        Args:
            task_id: The unique identifier of the task to toggle

        Returns:
            The Task object with updated completion status

        Raises:
            TaskNotFoundError: If no task exists with the given ID

        References:
            - FR-006: Mark tasks complete/incomplete
            - spec.md lines 54-55: Toggle completion acceptance criteria
        """
        task = self.get_task(task_id)  # Raises TaskNotFoundError if not found
        task.completed = not task.completed
        return task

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

        References:
            - FR-007: Update task descriptions
            - FR-009: Validate non-empty description
            - FR-010: Validate task ID exists
            - spec.md lines 70-74: Update task acceptance criteria
        """
        task = self.get_task(task_id)  # Raises TaskNotFoundError if not found

        cleaned_desc = description.strip()
        if not cleaned_desc:
            raise EmptyDescriptionError(
                "Task description cannot be empty. Please enter a description."
            )

        task.description = cleaned_desc
        return task

    def delete_task(self, task_id: int) -> None:
        """
        Delete a task from the task list.

        Args:
            task_id: The unique identifier of the task to delete

        Raises:
            TaskNotFoundError: If no task exists with the given ID

        References:
            - FR-008: Delete tasks
            - FR-010: Validate task ID exists
            - FR-013: Preserve task IDs (never reuse deleted IDs)
            - spec.md lines 88-91: Delete task acceptance criteria
        """
        if task_id not in self.tasks:
            raise TaskNotFoundError("Task not found. Please provide a valid task ID.")

        del self.tasks[task_id]
        # Note: next_id is NOT decremented; deleted IDs are never reused
