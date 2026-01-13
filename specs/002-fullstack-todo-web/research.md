# Research: Phase II - Full-Stack Todo Web Application

**Date**: 2025-12-31
**Feature**: Phase II - Full-Stack Todo Web Application
**Branch**: `002-fullstack-todo-web`

## Overview

This document captures research findings for Phase II technologies: FastAPI, SQLModel, Neon PostgreSQL, Better Auth, and Next.js. All decisions are derived from the Phase II specification and constitution technology stack constraints.

---

## Backend Framework: FastAPI

### Decision: Use FastAPI for REST API

**Rationale**:
- Native Python 3.11+ support with async/await
- Automatic OpenAPI/Swagger documentation generation (per Quality Principle VI)
- Type validation via Pydantic v2 integration (per Technology Stack Constraints)
- High performance (comparable to Node.js/Go) for API workloads
- Automatic request parsing and response serialization

**Key Patterns**:
- Use `APIRouter` for modular route organization
- Dependency injection for database sessions and auth
- Exception handlers for consistent error responses
- Background tasks only for Phase III+ (not used in Phase II)

**File Structure**:
```
backend/src/
├── main.py              # FastAPI app initialization
├── api/                 # Route handlers
│   ├── __init__.py
│   ├── auth.py
│   └── todos.py
└── dependencies.py      # Shared dependencies (db, auth)
```

---

## ORM: SQLModel

### Decision: Use SQLModel for database operations

**Rationale**:
- Combines Pydantic v2 and SQLAlchemy for type-safe database operations
- Aligned with constitution mandate for Phase II+ ORM
- Automatic relationship handling between User and Todo entities
- Unified Python type hints for both API schemas and database models

**Key Patterns**:
- Define entities as SQLModel classes with SQLAlchemy-style relationships
- Use Pydantic schemas for request/response validation (separate from entities)
- Database sessions via `AsyncSession` for async FastAPI compatibility
- Type hints ensure consistency between API input and database columns

**User Entity Definition**:
```python
from sqlmodel import SQLModel, Field, Relationship
from datetime import datetime
from typing import List
import uuid

class User(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    email: str = Field(unique=True, index=True)
    password_hash: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    todos: List["Todo"] = Relationship(back_populates="user")
```

**Todo Entity Definition**:
```python
class Todo(SQLModel, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    user_id: uuid.UUID = Field(foreign_key="user.id", primary_key=True)
    title: str = Field(max_length=200)
    is_complete: bool = Field(default=False)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    user: User = Relationship(back_populates="todos")
```

---

## Database: Neon Serverless PostgreSQL

### Decision: Use Neon Serverless PostgreSQL for persistence

**Rationale**:
- Serverless PostgreSQL with autoscaling per Technology Stack Constraints
- Connection pooling via Neon proxy for serverless environment compatibility
- Type-safe queries via SQLModel integration
- Zero-configuration database initialization via SQLModel `create_all`

**Connection Pattern**:
```python
from sqlmodel import create_engine, Session
import os

DATABASE_URL = os.getenv("DATABASE_URL")  # Neon connection string

engine = create_engine(DATABASE_URL, echo=False)

def get_session():
    with Session(engine) as session:
        yield session
```

**Neon-Specific Considerations**:
- Use connection pooling to handle serverless function cold starts
- Environment variable for connection string (no hardcoded credentials)
- SSL required for Neon connections

---

## Authentication: Better Auth

### Decision: Use Better Auth for authentication

**Rationale**:
- Type-safe authentication library per Phase II+ mandate
- Built-in email/password authentication support
- React integration for frontend authentication state
- Session-based auth with JWT tokens

**Backend Integration**:
```python
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer

bearer_scheme = HTTPBearer()

async def get_current_user(token: str = Depends(bearer_scheme)) -> User:
    # Validate token and return user
    # Raise 401 if invalid
```

**Better Auth Backend Configuration**:
```python
from better_auth import BetterAuth

auth = BetterAuth(
    database=db_adapter,
    secret=os.getenv("AUTH_SECRET"),
    plugins=[email_password()],
)
```

**Frontend Integration**:
```typescript
import { createAuthClient } from "better-auth/react"

export const authClient = createAuthClient({
  baseURL: process.env.NEXT_PUBLIC_API_URL,
})

// Usage in components
const { data: session } = useSession()
```

---

## Frontend: Next.js with TypeScript

### Decision: Use Next.js 14+ App Router with TypeScript

**Rationale**:
- React 18+ per Technology Stack Constraints
- Server-side rendering for initial page load performance
- App Router provides clean route organization with route groups
- TypeScript ensures type safety across frontend codebase

**Route Structure**:
```
frontend/src/app/
├── (auth)/              # Unauthenticated routes
│   ├── signin/
│   │   └── page.tsx
│   └── signup/
│       └── page.tsx
├── (dashboard)/         # Protected routes
│   └── todos/
│       └── page.tsx
├── layout.tsx
└── page.tsx             # Redirects to /todos or /signin
```

**Route Groups Rationale**:
- `(auth)` contains sign-in and sign-up pages (unauthenticated users)
- `(dashboard)` contains todo pages (authenticated users only)
- Layouts can be defined separately for each group

**Auth State Management**:
```typescript
// lib/auth.ts
import { createAuthClient } from "better-auth/react"

export const authClient = createAuthClient({
  baseURL: process.env.NEXT_PUBLIC_API_URL,
})

// Hook for accessing auth state
export const useSession = () => authClient.useSession()
```

---

## API Communication

### Decision: REST API with JSON payloads

**Rationale**:
- RESTful design per spec requirement API-001
- JSON responses per API-008
- JWT authentication via Authorization header

**API Client Pattern**:
```typescript
// lib/api.ts
const API_BASE = process.env.NEXT_PUBLIC_API_URL

async function request<T>(
  endpoint: string,
  options: RequestInit = {}
): Promise<T> {
  const token = await getAuthToken()

  const response = await fetch(`${API_BASE}${endpoint}`, {
    ...options,
    headers: {
      "Content-Type": "application/json",
      Authorization: `Bearer ${token}`,
      ...options.headers,
    },
  })

  if (!response.ok) {
    throw new ApiError(response.status, await response.json())
  }

  return response.json()
}

export const api = {
  todos: {
    list: () => request<Todo[]>("/todos"),
    get: (id: string) => request<Todo>(`/todos/${id}`),
    create: (data: CreateTodoRequest) =>
      request<Todo>("/todos", { method: "POST", body: JSON.stringify(data) }),
    update: (id: string, data: UpdateTodoRequest) =>
      request<Todo>(`/todos/${id}`, { method: "PUT", body: JSON.stringify(data) }),
    delete: (id: string) =>
      request<void>(`/todos/${id}`, { method: "DELETE" }),
    toggle: (id: string) =>
      request<Todo>(`/todos/${id}/toggle`, { method: "PATCH" }),
  },
}
```

---

## Error Handling Strategy

### Backend Error Handling

**Decision**: Centralized exception handling with Pydantic validation errors

**Pattern**:
```python
from fastapi import HTTPException, Request
from fastapi.responses import JSONResponse

@app.exception_handler(ValidationError)
async def validation_exception_handler(request: Request, exc: ValidationError):
    return JSONResponse(
        status_code=422,
        content={"detail": exc.errors()}
    )

@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content={"detail": exc.detail}
    )
```

**HTTP Status Codes**:
- `401 Unauthorized`: Invalid or missing authentication token
- `403 Forbidden`: Authenticated but attempting unauthorized action
- `404 Not Found`: Resource doesn't exist
- `422 Unprocessable Entity`: Validation error
- `500 Internal Server Error`: Unexpected server error

### Frontend Error Handling

**Decision**: Consistent error display via toast notifications or inline messages

**Pattern**:
```typescript
try {
  await api.todos.create({ title: "New todo" })
} catch (error) {
  if (error instanceof ApiError) {
    showError(error.message)
  }
}
```

---

## Validation Approach

### Backend Validation (Pydantic)

**Decision**: Use Pydantic v2 schemas for request validation

**Todo Create Schema**:
```python
from pydantic import BaseModel, Field, EmailStr

class TodoCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)

class TodoUpdate(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
```

### Frontend Validation

**Decision**: Basic form validation before API submission

**Pattern**:
```typescript
function validateTodoForm(data: TodoFormData): string[] {
  const errors: string[] = []

  if (!data.title.trim()) {
    errors.push("Title is required")
  }

  if (data.title.length > 200) {
    errors.push("Title must be 200 characters or less")
  }

  return errors
}
```

---

## Data Ownership Model

### Decision: User-to-Todo ownership enforced at database and API levels

**Database Level**:
- Foreign key constraint: `Todo.user_id` → `User.id`
- `ON DELETE CASCADE`: Deleting user deletes all their todos

**API Level**:
- All todo endpoints require authentication
- Todos are filtered by `user_id` from authenticated session
- 403 returned if attempting to access another user's todo

**Repository Pattern**:
```python
class TodoRepository:
    async def get_by_user(self, user_id: uuid.UUID) -> list[Todo]:
        """Get all todos for a user."""
        session = get_session()
        return session.exec(
            select(Todo).where(Todo.user_id == user_id)
        ).all()

    async def get_for_user(self, todo_id: uuid.UUID, user_id: uuid.UUID) -> Todo | None:
        """Get a specific todo, verifying ownership."""
        return session.exec(
            select(Todo).where(
                Todo.id == todo_id,
                Todo.user_id == user_id
            )
        ).one_or_none()
```

---

## Local Development Setup

### Backend Setup

1. Create virtual environment: `python -m venv venv`
2. Install dependencies: `pip install -r backend/requirements.txt`
3. Set environment variables in `.env`:
   ```
   DATABASE_URL=postgresql://user:pass@host/db
   AUTH_SECRET=your-secret-key
   ```
4. Run database migrations: `alembic upgrade head`
5. Start server: `uvicorn backend.src.main:app --reload`

### Frontend Setup

1. Install dependencies: `npm install` (or `pnpm install`)
2. Set environment variables in `.env.local`:
   ```
   NEXT_PUBLIC_API_URL=http://localhost:8000
   ```
3. Start development server: `npm run dev`

### Running Both Services

```bash
# Terminal 1: Backend
cd backend && uvicorn src.main:app --reload

# Terminal 2: Frontend
cd frontend && npm run dev
```

Access application at `http://localhost:3000`

---

## Research Summary

| Technology | Version | Purpose | Justification |
|------------|---------|---------|---------------|
| FastAPI | 0.109+ | REST API framework | Constitution mandate, auto-docs, async |
| SQLModel | 0.0+ | ORM + Pydantic integration | Type-safe DB operations |
| Neon PostgreSQL | Serverless | Database | Constitution mandate, autoscaling |
| Better Auth | Latest | Authentication | Type-safe auth with React support |
| Next.js | 14+ | Frontend framework | React 18+, SSR, App Router |
| TypeScript | 5.x | Language | Strict type safety |

**Research Complete** | **Ready for Data Model Design** (`data-model.md`)
