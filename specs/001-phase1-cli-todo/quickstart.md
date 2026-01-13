# Quickstart Guide: Phase I - CLI Todo Application

**Version**: Phase I (In-Memory CLI)
**Last Updated**: 2025-12-29

## What is This?

A simple command-line todo list application that helps you track tasks during a single session. Perfect for quick task management without the overhead of databases or persistent storage.

**Key Features**:
- ✅ Add tasks with descriptions
- ✅ View all your tasks with completion status
- ✅ Mark tasks as complete or incomplete
- ✅ Update task descriptions
- ✅ Delete tasks you no longer need
- ⚠️ **Important**: Tasks are stored in memory only and will be lost when you exit the application

---

## Prerequisites

Before running the application, ensure you have:

1. **Python 3.11 or higher** installed on your system
   - Check your version: `python --version` or `python3 --version`
   - Download from: https://www.python.org/downloads/

2. **Command Line Access**
   - Windows: Command Prompt or PowerShell
   - macOS/Linux: Terminal

---

## Running the Application

### Step 1: Navigate to the Project Directory

```bash
cd /path/to/Todo App
```

### Step 2: Launch the Application

```bash
python src/main.py
```

Or, if `python` points to Python 2.x on your system:

```bash
python3 src/main.py
```

### Step 3: You Should See the Main Menu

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

---

## Feature Walkthrough

### 1. View All Tasks

**Purpose**: See your current task list with IDs, descriptions, and completion status

**How to Use**:
1. From the main menu, enter `1` and press Enter
2. You'll see your tasks displayed like this:

```
=== Your Tasks ===
[1] [ ] Buy groceries
[2] [✓] Write report
[3] [ ] Call dentist

[ ] = Incomplete task
[✓] = Completed task
```

**If No Tasks Exist**:
```
No tasks found. Add your first task to get started!
```

---

### 2. Add a Task

**Purpose**: Create a new task with a description

**How to Use**:
1. From the main menu, enter `2` and press Enter
2. You'll see the prompt: `Enter task description:`
3. Type your task description (e.g., "Buy groceries")
4. Press Enter

**Example**:
```
Enter your choice: 2
Enter task description: Buy groceries
Task added successfully: [1] Buy groceries
```

**What Happens**:
- Task is assigned a unique ID (1, 2, 3, ...)
- Task is marked as incomplete by default
- Task ID is never reused, even if you delete tasks

**Error Cases**:
- If you enter an empty description or just whitespace:
  ```
  Task description cannot be empty. Please enter a description.
  ```

---

### 3. Mark Task Complete/Incomplete

**Purpose**: Toggle a task's completion status

**How to Use**:
1. From the main menu, enter `3` and press Enter
2. You'll see the prompt: `Enter task ID:`
3. Enter the ID number of the task you want to toggle (e.g., `1`)
4. Press Enter

**Example** (Marking Task Complete):
```
Enter your choice: 3
Enter task ID: 1
Task marked as complete: [1] Buy groceries
```

**Example** (Marking Task Incomplete Again):
```
Enter your choice: 3
Enter task ID: 1
Task marked as incomplete: [1] Buy groceries
```

**What Happens**:
- If task is incomplete → becomes complete
- If task is complete → becomes incomplete
- You can toggle the same task multiple times

**Error Cases**:
- If you enter a non-numeric ID (e.g., "abc"):
  ```
  Invalid task ID. Please enter a number.
  ```
- If you enter an ID that doesn't exist (e.g., 99 when you only have 3 tasks):
  ```
  Task not found. Please provide a valid task ID.
  ```

---

### 4. Update Task Description

**Purpose**: Edit the description of an existing task

**How to Use**:
1. From the main menu, enter `4` and press Enter
2. You'll see the prompt: `Enter task ID:`
3. Enter the ID of the task you want to update (e.g., `1`)
4. Press Enter
5. You'll see the prompt: `Enter new description:`
6. Type the new description (e.g., "Buy groceries and eggs")
7. Press Enter

**Example**:
```
Enter your choice: 4
Enter task ID: 1
Enter new description: Buy groceries and eggs
Task updated successfully: [1] Buy groceries and eggs
```

**What Happens**:
- Only the description changes
- Task ID stays the same
- Completion status stays the same

**Error Cases**:
- If you enter a non-numeric ID:
  ```
  Invalid task ID. Please enter a number.
  ```
- If you enter an ID that doesn't exist:
  ```
  Task not found. Please provide a valid task ID.
  ```
- If you enter an empty description:
  ```
  Task description cannot be empty. Please enter a description.
  ```

---

### 5. Delete a Task

**Purpose**: Remove a task you no longer need

**How to Use**:
1. From the main menu, enter `5` and press Enter
2. You'll see the prompt: `Enter task ID:`
3. Enter the ID of the task you want to delete (e.g., `2`)
4. Press Enter

**Example**:
```
Enter your choice: 5
Enter task ID: 2
Task deleted successfully: [2] Write report
```

**What Happens**:
- Task is permanently removed from the list
- Task ID is never reused (if you had tasks 1, 2, 3 and delete 2, future tasks will be 4, 5, 6...)
- Remaining tasks keep their original IDs

**Example** (ID Preservation):
```
Before deletion:
[1] Buy groceries
[2] Write report
[3] Call dentist

After deleting task 2:
[1] Buy groceries
[3] Call dentist  ← ID 3 stays as 3 (no renumbering)

After adding a new task:
[1] Buy groceries
[3] Call dentist
[4] Pay bills    ← New task gets ID 4 (skips deleted ID 2)
```

**Error Cases**:
- If you enter a non-numeric ID:
  ```
  Invalid task ID. Please enter a number.
  ```
- If you enter an ID that doesn't exist:
  ```
  Task not found. Please provide a valid task ID.
  ```

---

### 6. Exit the Application

**Purpose**: Close the application gracefully

**How to Use**:
1. From the main menu, enter `6` and press Enter
2. Application exits

**Example**:
```
Enter your choice: 6
Goodbye!
```

**⚠️ Important**: All tasks are lost when you exit. This is expected behavior for Phase I (no persistence).

---

## Complete Workflow Example

Here's a typical session using all features:

```
=== Todo Application ===
1. View all tasks
2. Add a task
3. Mark task complete/incomplete
4. Update task description
5. Delete a task
6. Exit
Enter your choice: 1

No tasks found. Add your first task to get started!

=== Todo Application ===
Enter your choice: 2
Enter task description: Buy groceries
Task added successfully: [1] Buy groceries

=== Todo Application ===
Enter your choice: 2
Enter task description: Write report
Task added successfully: [2] Write report

=== Todo Application ===
Enter your choice: 2
Enter task description: Call dentist
Task added successfully: [3] Call dentist

=== Todo Application ===
Enter your choice: 1

=== Your Tasks ===
[1] [ ] Buy groceries
[2] [ ] Write report
[3] [ ] Call dentist

=== Todo Application ===
Enter your choice: 3
Enter task ID: 2
Task marked as complete: [2] Write report

=== Todo Application ===
Enter your choice: 1

=== Your Tasks ===
[1] [ ] Buy groceries
[2] [✓] Write report
[3] [ ] Call dentist

=== Todo Application ===
Enter your choice: 4
Enter task ID: 1
Enter new description: Buy groceries and eggs
Task updated successfully: [1] Buy groceries and eggs

=== Todo Application ===
Enter your choice: 5
Enter task ID: 3
Task deleted successfully: [3] Call dentist

=== Todo Application ===
Enter your choice: 1

=== Your Tasks ===
[1] [ ] Buy groceries and eggs
[2] [✓] Write report

=== Todo Application ===
Enter your choice: 6
Goodbye!
```

---

## Common Error Messages

| Error Message | Cause | Solution |
|---------------|-------|----------|
| `Invalid task ID. Please enter a number.` | You entered non-numeric text when a task ID was expected | Enter a numeric ID (e.g., 1, 2, 3) |
| `Task not found. Please provide a valid task ID.` | The task ID you entered doesn't exist | View all tasks (option 1) to see valid IDs |
| `Task description cannot be empty. Please enter a description.` | You tried to add or update a task with an empty description | Provide a description with at least one character |
| `Invalid choice. Please select a valid option from the menu.` | You entered a menu choice that isn't 1-6 | Enter a number between 1 and 6 |

---

## Limitations (Phase I)

**No Persistence**:
- Tasks are stored in memory only
- All tasks are lost when you exit the application
- **Workaround**: Keep the application running during your work session

**Single User**:
- Only one person can use the application at a time
- No user accounts or authentication

**No Advanced Features**:
- No due dates, priorities, or categories
- No search or filtering
- No task notes or attachments
- No undo/redo functionality

**Why These Limitations?**:
Phase I is a minimal viable product (MVP) focusing on core CRUD operations. Future phases will add:
- **Phase II**: Persistent storage (database), multi-user support
- **Phase III**: Web interface, real-time updates
- **Phase IV**: Cloud deployment, scalability features
- **Phase V**: AI-powered features, advanced integrations

---

## Troubleshooting

### Problem: `python: command not found`
**Solution**: Try `python3` instead, or install Python 3.11+ from https://www.python.org/downloads/

### Problem: `ModuleNotFoundError: No module named 'src'`
**Solution**: Make sure you're running the command from the project root directory (where the `src/` folder is located)

### Problem: Application crashes or freezes
**Solution**:
1. Press `Ctrl+C` to force quit
2. Restart the application
3. Note: All tasks will be lost (no persistence in Phase I)

### Problem: Task IDs have gaps (e.g., 1, 3, 5)
**Solution**: This is expected behavior. When you delete a task, its ID is never reused. The gaps indicate which tasks were deleted during the session.

---

## Tips for Effective Use

1. **View tasks often**: Use option 1 regularly to check your task list and get current task IDs

2. **Write clear descriptions**: Since you can't add notes or details, make your task descriptions specific (e.g., "Buy milk, eggs, bread" instead of "Shopping")

3. **Mark tasks complete**: Get the satisfaction of marking tasks complete with option 3

4. **Delete completed tasks periodically**: Use option 5 to remove tasks you no longer need

5. **Keep the session running**: Since tasks aren't saved, keep the application open during your work session

6. **Note: ID gaps are normal**: Don't worry if your task IDs are 1, 3, 7 after deletions—this is expected

---

## Next Steps

After using Phase I, you'll be ready for:

- **Phase II**: Tasks saved to database (no more data loss!)
- **Phase III**: Web interface (use from your browser)
- **Phase IV**: Cloud deployment (access from anywhere)
- **Phase V**: AI features (smart task suggestions)

For now, enjoy the simplicity of Phase I! 🎉

---

## Support

If you encounter issues not covered in this guide:

1. Check the error message against the "Common Error Messages" table
2. Verify you're using Python 3.11 or higher
3. Ensure you're running the command from the project root directory
4. Try restarting the application

---

**Happy Task Managing!** ✅
