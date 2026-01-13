# Phase I - CLI Todo Application

A simple command-line todo list application built with Python. This is Phase I of the Evolution of Todo project, focusing on core CRUD operations with in-memory storage.

## Features

- ✅ Add tasks with descriptions
- ✅ View all tasks with completion status
- ✅ Mark tasks as complete or incomplete
- ✅ Update task descriptions
- ✅ Delete tasks
- ⚠️ **In-memory only**: Tasks are lost when the application exits (Phase I limitation)

## Prerequisites

- **Python 3.11 or higher** is required
- Check your version: `python --version` or `python3 --version`

## Installation

1. Clone or download this repository
2. Navigate to the project directory

```bash
cd "Todo App"
```

## Running the Application

Launch the application from the terminal:

```bash
python src/main.py
```

Or if `python` points to Python 2.x on your system:

```bash
python3 src/main.py
```

## Usage

The application presents a menu-driven interface:

```
=== Todo Application ===
1. View all tasks
2. Add a task
3. Mark task complete/incomplete
4. Update task description
5. Delete a task
6. Exit
```

Select an option by entering the corresponding number (1-6).

## Development

### Install Development Dependencies

```bash
pip install -e ".[dev]"
```

### Run Tests

```bash
pytest tests/
```

### Code Quality

```bash
# Format code
black src/ tests/

# Lint code
ruff check src/ tests/

# Type check
mypy src/
```

## Phase I Scope

This implementation includes:
- In-memory task storage (no persistence)
- Single-user CLI interface
- Basic CRUD operations
- Input validation and error handling

**Not included in Phase I** (reserved for future phases):
- Persistent storage (files/databases)
- Multi-user support
- Web interface or API
- Advanced features (priorities, due dates, categories)

## Project Structure

```
.
├── src/
│   ├── models/          # Data models (Task, exceptions)
│   ├── services/        # Business logic (TaskManager)
│   ├── cli/             # User interface
│   └── main.py          # Application entry point
├── tests/
│   ├── unit/            # Unit tests
│   └── integration/     # Integration tests
├── pyproject.toml       # Project configuration
└── README.md            # This file
```

## Documentation

For detailed usage instructions, see:
- `specs/001-phase1-cli-todo/quickstart.md` - User guide
- `specs/001-phase1-cli-todo/spec.md` - Feature specification
- `specs/001-phase1-cli-todo/plan.md` - Technical plan

## License

This is an educational project for the Evolution of Todo series.

## Next Phases

- **Phase II**: Multi-user FastAPI backend with database persistence
- **Phase III**: Next.js web frontend with real-time updates
- **Phase IV**: Cloud-native deployment with Kubernetes
- **Phase V**: AI-powered features with OpenAI Agents SDK
