"""
CLI interface for the Todo application.

This module provides user interface functions for menu display, user input,
and output formatting.
"""

from models.exceptions import EmptyDescriptionError, InvalidInputError, TaskNotFoundError
from models.task import Task
from services.task_manager import TaskManager


def display_task_list(tasks: list[Task]) -> None:
    """
    Display the task list with IDs, descriptions, and completion status.

    Args:
        tasks: List of Task objects to display

    Format:
        [{id}] [{status}] {description}
        where status is "✓" if completed else " "

    References:
        - FR-005: Formatted list
        - FR-012: Empty list message
        - spec.md lines 20-23: Display format
    """
    if not tasks:
        print("\nNo tasks found. Add your first task to get started!")
        return

    print("\n=== Your Tasks ===")
    for task in tasks:
        status = "X" if task.completed else " "
        print(f"[{task.id}] [{status}] {task.description}")
    print()


def get_user_input(prompt: str) -> str:
    """
    Get input from the user.

    Args:
        prompt: The prompt to display to the user

    Returns:
        The raw input string from the user
    """
    return input(prompt)


def add_task_workflow(task_manager: TaskManager) -> None:
    """
    Handle the workflow for adding a new task.

    Args:
        task_manager: The TaskManager instance

    References:
        - FR-002: Add tasks
        - FR-011: Error messages
        - spec.md lines 37-40: Add task acceptance criteria
    """
    description = get_user_input("Enter task description: ")
    try:
        task = task_manager.add_task(description)
        print(f"Task added successfully: [{task.id}] {task.description}")
    except EmptyDescriptionError as e:
        print(f"Error: {e}")


def validate_numeric_input(user_input: str) -> int:
    """
    Validate that user input is a numeric value.

    Args:
        user_input: The raw input string from the user

    Returns:
        The integer value of the input

    Raises:
        InvalidInputError: If input is not a valid integer

    References:
        - FR-011: Error messages
        - research.md decision 5: Two-layer validation
        - spec.md line 101: Non-numeric ID error message
    """
    try:
        return int(user_input)
    except ValueError:
        raise InvalidInputError("Invalid task ID. Please enter a number.")


def toggle_complete_workflow(task_manager: TaskManager) -> None:
    """
    Handle the workflow for toggling task completion status.

    Args:
        task_manager: The TaskManager instance

    References:
        - FR-006: Toggle completion status
        - FR-010: Validate task ID exists
        - FR-011: Error messages
        - spec.md lines 54-57: Toggle completion acceptance criteria
    """
    task_id_input = get_user_input("Enter task ID: ")
    try:
        task_id = validate_numeric_input(task_id_input)
        task = task_manager.toggle_complete(task_id)
        status = "complete" if task.completed else "incomplete"
        print(f"Task marked as {status}: [{task.id}] {task.description}")
    except InvalidInputError as e:
        print(f"Error: {e}")
    except TaskNotFoundError as e:
        print(f"Error: {e}")


def update_task_workflow(task_manager: TaskManager) -> None:
    """
    Handle the workflow for updating a task description.

    Args:
        task_manager: The TaskManager instance

    References:
        - FR-007: Update task descriptions
        - FR-009: Validate non-empty description
        - FR-010: Validate task ID exists
        - FR-011: Error messages
        - spec.md lines 70-74: Update task acceptance criteria
    """
    task_id_input = get_user_input("Enter task ID: ")
    try:
        task_id = validate_numeric_input(task_id_input)
        new_description = get_user_input("Enter new description: ")
        task = task_manager.update_task(task_id, new_description)
        print(f"Task updated successfully: [{task.id}] {task.description}")
    except InvalidInputError as e:
        print(f"Error: {e}")
    except TaskNotFoundError as e:
        print(f"Error: {e}")
    except EmptyDescriptionError as e:
        print(f"Error: {e}")


def delete_task_workflow(task_manager: TaskManager) -> None:
    """
    Handle the workflow for deleting a task.

    Args:
        task_manager: The TaskManager instance

    References:
        - FR-008: Delete tasks
        - FR-010: Validate task ID exists
        - FR-011: Error messages
        - spec.md lines 88-90: Delete task acceptance criteria
    """
    task_id_input = get_user_input("Enter task ID: ")
    try:
        task_id = validate_numeric_input(task_id_input)
        task_manager.delete_task(task_id)
        print(f"Task deleted successfully: [{task_id}]")
    except InvalidInputError as e:
        print(f"Error: {e}")
    except TaskNotFoundError as e:
        print(f"Error: {e}")


def display_menu() -> None:
    """
    Display the main menu with available options.

    References:
        - FR-001: Menu interface
        - research.md lines 188-199: Menu structure
    """
    print("\n=== Todo Application ===")
    print("1. View all tasks")
    print("2. Add a task")
    print("3. Mark task complete/incomplete")
    print("4. Update task description")
    print("5. Delete a task")
    print("6. Exit")


def view_tasks_workflow(task_manager: TaskManager) -> None:
    """
    Handle the workflow for viewing all tasks.

    Args:
        task_manager: The TaskManager instance

    References:
        - FR-005: View tasks
        - User Story 1
    """
    tasks = task_manager.get_all_tasks()
    display_task_list(tasks)


def execute_action(choice: str, task_manager: TaskManager) -> bool:
    """
    Execute the action corresponding to the user's menu choice.

    Args:
        choice: The user's menu selection (string "1"-"6")
        task_manager: The TaskManager instance

    Returns:
        True to continue the loop, False to exit

    References:
        - FR-001: Menu interface
        - FR-014: Exit functionality
        - FR-015: Continuous loop
        - spec.md line 113: Invalid choice error message
    """
    if choice == "1":
        view_tasks_workflow(task_manager)
    elif choice == "2":
        add_task_workflow(task_manager)
    elif choice == "3":
        toggle_complete_workflow(task_manager)
    elif choice == "4":
        update_task_workflow(task_manager)
    elif choice == "5":
        delete_task_workflow(task_manager)
    elif choice == "6":
        return False  # Exit
    else:
        print("Error: Invalid choice. Please select a valid option from the menu.")

    return True  # Continue loop


def main_loop() -> None:
    """
    Main application loop.

    References:
        - FR-015: Continuous loop
        - FR-014: Graceful exit
        - research.md lines 200-215: Main loop structure
    """
    task_manager = TaskManager()

    while True:
        display_menu()
        choice = input("Enter your choice: ").strip()

        try:
            should_continue = execute_action(choice, task_manager)
            if not should_continue:
                break
        except (TaskNotFoundError, EmptyDescriptionError, InvalidInputError) as e:
            print(f"Error: {e}")

    print("\nGoodbye!")
