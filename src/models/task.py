"""
Task data model for the Todo CLI application.

This module defines the Task entity representing a single todo item.
"""

from dataclasses import dataclass


@dataclass
class Task:
    """
    Represents a single todo item.

    Attributes:
        id: Unique numeric identifier (positive integer, immutable)
        description: Text description of the task (non-empty, mutable)
        completed: Boolean indicating completion status (defaults to False)

    Raises:
        ValueError: If id < 1 or description is empty/whitespace-only

    References:
        - FR-003: Sequential numeric ID starting from 1
        - FR-009: Non-empty description validation
        - spec.md lines 154-157: Key Entities section
    """

    id: int
    description: str
    completed: bool = False

    def __post_init__(self) -> None:
        """
        Validates task attributes after initialization.

        Raises:
            ValueError: If id < 1 or description is empty after stripping whitespace
        """
        if self.id < 1:
            raise ValueError("Task ID must be a positive integer (>= 1)")
        if not self.description or not self.description.strip():
            raise ValueError("Task description cannot be empty")
