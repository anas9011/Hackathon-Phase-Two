"""
Custom exception classes for the Todo CLI application.

This module defines domain-specific exceptions for business rule violations,
enabling clean error handling and user-friendly messages.
"""


class TodoAppError(Exception):
    """Base exception for all todo application errors."""

    pass


class TaskNotFoundError(TodoAppError):
    """
    Raised when a task ID does not exist in storage.

    This exception is raised by TaskManager methods when attempting to
    operate on a non-existent task ID (FR-010 validation failure).
    """

    pass


class EmptyDescriptionError(TodoAppError):
    """
    Raised when task description is empty or whitespace-only.

    This exception is raised when task description validation fails
    (FR-009 validation failure).
    """

    pass


class InvalidInputError(TodoAppError):
    """
    Raised when user input is malformed or invalid format.

    This exception is raised by the CLI layer when user input cannot
    be parsed (e.g., non-numeric value when task ID expected).
    """

    pass
