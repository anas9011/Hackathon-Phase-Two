# Evolution of Todo - Phase II Backend

This is the FastAPI backend for Phase II of the Evolution of Todo project.

## Quick Start

### 1. Install Dependencies

```bash
cd backend
pip install -e .
```

### 2. Configure Environment

Copy `.env.example` to `.env` and fill in your Neon PostgreSQL connection URL:

```bash
cp .env.example .env
# Edit .env with your DATABASE_URL and AUTH_SECRET
```

### 3. Initialize Database

```bash
python -m src.db.init
```

Or just start the server - it will initialize the database automatically.

### 4. Run the Server

```bash
uvicorn src.main:app --reload
```

The API will be available at `http://localhost:8000`

## API Documentation

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Environment Variables

| Variable | Description |
|----------|-------------|
| `DATABASE_URL` | Neon PostgreSQL connection string |
| `AUTH_SECRET` | Secret for JWT token signing |
| `JWT_ALGORITHM` | JWT algorithm (default: HS256) |
| `JWT_EXPIRATION_DAYS` | Token expiration in days (default: 7) |
| `API_HOST` | Server host (default: 0.0.0.0) |
| `API_PORT` | Server port (default: 8000) |

## Project Structure

```
backend/
├── src/
│   ├── api/           # FastAPI routes
│   │   ├── auth.py    # Authentication endpoints
│   │   ├── todos.py   # Todo CRUD endpoints
│   │   ├── dependencies.py  # Auth dependencies
│   │   └── exceptions.py    # Exception handlers
│   ├── models/        # SQLModel entities
│   │   ├── user.py
│   │   └── todo.py
│   ├── schemas/       # Pydantic schemas
│   │   ├── user.py
│   │   └── todo.py
│   ├── services/      # Business logic
│   │   ├── auth_service.py
│   │   └── todo_service.py
│   ├── repositories/  # Data access
│   │   ├── user_repository.py
│   │   └── todo_repository.py
│   ├── db/            # Database utilities
│   │   └── connection.py
│   ├── config.py      # Configuration
│   └── main.py        # FastAPI app
├── tests/
│   ├── unit/
│   ├── integration/
│   └── contract/
└── pyproject.toml
```

## API Endpoints

### Authentication

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/v1/auth/signup` | Register new user |
| POST | `/api/v1/auth/signin` | Sign in user |
| POST | `/api/v1/auth/signout` | Sign out user |
| GET | `/api/v1/auth/me` | Get current user |

### Todos

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/v1/todos` | List all todos |
| POST | `/api/v1/todos` | Create new todo |
| GET | `/api/v1/todos/{id}` | Get single todo |
| PUT | `/api/v1/todos/{id}` | Update todo |
| DELETE | `/api/v1/todos/{id}` | Delete todo |
| PATCH | `/api/v1/todos/{id}/toggle` | Toggle completion |

All todo endpoints require authentication via JWT token in the `Authorization` header.
