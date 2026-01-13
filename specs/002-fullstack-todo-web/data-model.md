# Data Model: Phase II - Full-Stack Todo Web Application

**Date**: 2025-12-31
**Feature**: Phase II - Full-Stack Todo Web Application
**Branch**: `002-fullstack-todo-web`

## Overview

This document defines the complete data model for Phase II, including the User and Todo entities, their relationships, and the Pydantic schemas for API request/response validation. All definitions are derived from the feature specification's Key Entities section (spec.md lines 197-211) and functional requirements (AUTH-001 through API-010).

---

## User Entity

### Purpose

Represents an authenticated user account with email and password-based authentication. The User entity is new in Phase II and serves as the owner of all Todo items.

### SQLModel Definition

```python
from sqlmodel import SQLModel, Field, Relationship
from datetime import datetime
from typing import List
import uuid
import bcrypt

class User(SQLModel, table=True):
    """
    Represents an authenticated user account.

    Attributes:
        id: Unique UUID identifier for the user
        email: User's email address (unique, used for authentication)
        password_hash: bcrypt hashed password (never stores plaintext)
        created_at: Account creation timestamp
        updated_at: Last update timestamp
    """
    id: uuid.UUID = Field(
        default_factory=uuid.uuid4,
        primary_key=True,
        description="Unique UUID identifier for the user"
    )
    email: str = Field(
        unique=True,
        index=True,
        description="User's email address (unique, used for authentication)"
    )
    password_hash: str = Field(
        description="bcrypt hashed password (never stores plaintext)"
    )
    created_at: datetime = Field(
        default_factory=datetime.utcnow,
        description="Account creation timestamp"
    )
    updated_at: datetime = Field(
        default_factory=datetime.utcnow,
        description="Last update timestamp"
    )

    # Relationship to Todo items (one-to-many)
    todos: List["Todo"] = Relationship(
        back_populates="user",
        sa_relationship_kwargs={"cascade": "all, delete-orphan"}
    )

    def set_password(self, password: str) -> None:
        """Hash and set the user's password."""
        salt = bcrypt.gensalt()
        self.password_hash = bcrypt.hashpw(password.encode('utf-8'), salt).decode('utf-8')

    def verify_password(self, password: str) -> bool:
        """Verify a plaintext password against the stored hash."""
        return bcrypt.checkpw(
            password.encode('utf-8'),
            self.password_hash.encode('utf-8')
        )

    def __repr__(self) -> str:
        return f"<User id={self.id} email={self.email}>"
```

### Constraints & Validation

| Attribute | Type | Required | Unique | Mutable | Validation |
|-----------|------|----------|--------|---------|------------|
| `id` | `UUID` | Yes | Yes | No | Auto-generated via `uuid.uuid4()` |
| `email` | `str` | Yes | Yes | No | Valid email format, max 255 chars |
| `password_hash` | `str` | Yes | No | Yes | bcrypt hash (60 chars when encoded) |
| `created_at` | `datetime` | Yes | No | No | Auto-generated on creation |
| `updated_at` | `datetime` | Yes | No | Yes | Auto-updated on modification |

**Email Validation Rules**:
- Must be valid email format (e.g., `user@example.com`)
- Maximum 255 characters
- Unique within the system (enforced at database level)

**Password Rules** (from spec edge cases):
- Minimum 8 characters (validated at API level per AUTH-004)
- Stored as bcrypt hash (not plaintext)
- Never exposed in API responses

---

## Todo Entity

### Purpose

Represents a single todo item owned by a specific user. Evolved from Phase I with additional persistence requirements and user ownership.

### SQLModel Definition

```python
from sqlmodel import SQLModel, Field, Relationship
from datetime import datetime
from typing import Optional
import uuid

class Todo(SQLModel, table=True):
    """
    Represents a single todo item owned by a user.

    Attributes:
        id: Unique UUID identifier for the todo
        user_id: Reference to the owning user (foreign key)
        title: Todo title/description (max 200 characters)
        is_complete: Boolean completion status
        created_at: Todo creation timestamp
        updated_at: Last update timestamp
    """
    id: uuid.UUID = Field(
        default_factory=uuid.uuid4,
        primary_key=True,
        description="Unique UUID identifier for the todo"
    )
    user_id: uuid.UUID = Field(
        foreign_key="user.id",
        description="Reference to the owning user"
    )
    title: str = Field(
        max_length=200,
        description="Todo title/description (max 200 characters)"
    )
    is_complete: bool = Field(
        default=False,
        description="Boolean completion status"
    )
    created_at: datetime = Field(
        default_factory=datetime.utcnow,
        description="Todo creation timestamp"
    )
    updated_at: datetime = Field(
        default_factory=datetime.utcnow,
        description="Last update timestamp"
    )

    # Relationship to User (many-to-one)
    user: User = Relationship(back_populates="todos")

    def __repr__(self) -> str:
        return f"<Todo id={self.id} title={self.title[:20]}...>"
```

### Constraints & Validation

| Attribute | Type | Required | Default | Mutable | Validation |
|-----------|------|----------|---------|---------|------------|
| `id` | `UUID` | Yes | Auto-generated | No | UUID format |
| `user_id` | `UUID` | Yes | N/A | No | Foreign key to User |
| `title` | `str` | Yes | N/A | Yes | 1-200 characters, non-empty after strip |
| `is_complete` | `bool` | Yes | `False` | Yes | Boolean |
| `created_at` | `datetime` | Yes | Auto-generated | No | Timestamp |
| `updated_at` | `datetime` | Yes | Auto-generated | Yes | Timestamp |

**Title Validation Rules** (per spec):
- Must be non-empty string after trimming whitespace
- Maximum 200 characters (enforced at database and API levels)
- Mutable via edit operation

**Completion Rules**:
- Defaults to `False` (incomplete) when created
- Toggleable via dedicated endpoint
- Reflects task completion status

---

## Entity Relationships

### User-Todo Relationship (One-to-Many)

```
User (1) ────────> (N) Todo

Each User has zero or more Todos
Each Todo belongs to exactly one User
```

**Database-Level Enforcement**:
- Foreign key constraint: `Todo.user_id` → `User.id`
- `ON DELETE CASCADE`: Deleting a User automatically deletes all their Todos
- Indexed `user_id` for efficient queries (e.g., "get all todos for user")

**ER Diagram**:
```mermaid
erDiagram
    USER {
        uuid id PK "Primary Key"
        string email UK "Unique"
        string password_hash
        timestamp created_at
        timestamp updated_at
    }

    TODO {
        uuid id PK "Primary Key"
        uuid user_id FK "Foreign Key"
        string title "max 200 chars"
        boolean is_complete
        timestamp created_at
        timestamp updated_at
    }

    USER ||--o{ TODO : "owns"
```

---

## Pydantic Schemas (API Request/Response)

### User Schemas

```python
from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Optional
import uuid

class UserCreate(BaseModel):
    """Schema for user registration request."""
    email: EmailStr = Field(..., description="User's email address")
    password: str = Field(..., min_length=8, max_length=128, description="Password (8+ chars)")

class UserSignin(BaseModel):
    """Schema for user sign-in request."""
    email: EmailStr = Field(..., description="User's email address")
    password: str = Field(..., description="User's password")

class UserResponse(BaseModel):
    """Schema for user info in API responses (no sensitive data)."""
    id: uuid.UUID
    email: EmailStr
    created_at: datetime

    class Config:
        from_attributes = True

class UserWithToken(UserResponse):
    """Schema for sign-in response including auth token."""
    token: str
```

### Todo Schemas

```python
from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional
import uuid

class TodoCreate(BaseModel):
    """Schema for creating a new todo."""
    title: str = Field(..., min_length=1, max_length=200, description="Todo title (1-200 chars)")

class TodoUpdate(BaseModel):
    """Schema for updating an existing todo."""
    title: str = Field(..., min_length=1, max_length=200, description="Updated title (1-200 chars)")

class TodoResponse(BaseModel):
    """Schema for todo in API responses."""
    id: uuid.UUID
    user_id: uuid.UUID
    title: str
    is_complete: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class TodoListResponse(BaseModel):
    """Schema for list of todos response."""
    todos: list[TodoResponse]
    total: int

class ToggleCompleteResponse(BaseModel):
    """Schema for toggle completion response."""
    id: uuid.UUID
    is_complete: bool
    updated_at: datetime
```

### Error Schemas

```python
from pydantic import BaseModel
from typing import List, Optional

class ValidationErrorDetail(BaseModel):
    """Single validation error detail."""
    loc: List[str]
    msg: str
    type: str

class ErrorResponse(BaseModel):
    """Standard error response."""
    detail: str | List[ValidationErrorDetail]

class ValidationErrorResponse(ErrorResponse):
    """Validation error response with field-level details."""
    detail: List[ValidationErrorDetail]
```

---

## Database Schema (PostgreSQL)

### SQL Definition

```sql
-- User table
CREATE TABLE "user" (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    email VARCHAR(255) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMP NOT NULL DEFAULT NOW()
);

-- Index on email for faster lookups during sign-in
CREATE INDEX idx_user_email ON "user"(email);

-- Todo table
CREATE TABLE todo (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL REFERENCES "user"(id) ON DELETE CASCADE,
    title VARCHAR(200) NOT NULL,
    is_complete BOOLEAN NOT NULL DEFAULT FALSE,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMP NOT NULL DEFAULT NOW()
);

-- Index on user_id for efficient "get all todos for user" queries
CREATE INDEX idx_todo_user_id ON todo(user_id);

-- Composite index for user_id + is_complete (for filtering completed/incomplete)
CREATE INDEX idx_todo_user_complete ON todo(user_id, is_complete);
```

### Migration Approach

**Decision**: Use SQLModel's `create_all()` for development, Alembic for production

**Development Mode**:
```python
from sqlmodel import create_engine, SQLModel

engine = create_engine(DATABASE_URL)
SQLModel.metadata.create_all(engine)
```

**Production Mode** (recommended):
- Generate Alembic migration from SQLModel models
- Version control migrations
- Apply migrations during deployment

---

## Repository Pattern

### UserRepository

```python
from typing import Optional
import uuid
from sqlmodel import Session, select

class UserRepository:
    """Data access layer for User entity."""

    def __init__(self, session: Session):
        self.session = session

    async def get_by_id(self, user_id: uuid.UUID) -> Optional[User]:
        """Get user by UUID."""
        return self.session.get(User, user_id)

    async def get_by_email(self, email: str) -> Optional[User]:
        """Get user by email (for sign-in)."""
        return self.session.exec(
            select(User).where(User.email == email)
        ).one_or_none()

    async def create(self, user: User) -> User:
        """Create new user."""
        self.session.add(user)
        self.session.commit()
        self.session.refresh(user)
        return user

    async def delete(self, user: User) -> None:
        """Delete user and cascade to todos."""
        self.session.delete(user)
        self.session.commit()
```

### TodoRepository

```python
from typing import List, Optional
import uuid
from sqlmodel import Session, select

class TodoRepository:
    """Data access layer for Todo entity."""

    def __init__(self, session: Session):
        self.session = session

    async def get_by_user(self, user_id: uuid.UUID) -> List[Todo]:
        """Get all todos for a user."""
        return self.session.exec(
            select(Todo)
            .where(Todo.user_id == user_id)
            .order_by(Todo.created_at.desc())
        ).all()

    async def get_by_id(self, todo_id: uuid.UUID) -> Optional[Todo]:
        """Get todo by UUID."""
        return self.session.get(Todo, todo_id)

    async def get_for_user(
        self,
        todo_id: uuid.UUID,
        user_id: uuid.UUID
    ) -> Optional[Todo]:
        """Get todo with ownership verification."""
        return self.session.exec(
            select(Todo).where(
                Todo.id == todo_id,
                Todo.user_id == user_id
            )
        ).one_or_none()

    async def create(self, todo: Todo) -> Todo:
        """Create new todo."""
        self.session.add(todo)
        self.session.commit()
        self.session.refresh(todo)
        return todo

    async def update(self, todo: Todo) -> Todo:
        """Update existing todo."""
        self.session.commit()
        self.session.refresh(todo)
        return todo

    async def delete(self, todo: Todo) -> None:
        """Delete todo."""
        self.session.delete(todo)
        self.session.commit()
```

---

## Service Layer

### AuthService

```python
from datetime import datetime, timedelta
from typing import Tuple
import uuid
import jwt
from fastapi import HTTPException, status

class AuthService:
    """Authentication business logic."""

    def __init__(self, user_repo: UserRepository):
        self.user_repo = user_repo

    async def register(self, email: str, password: str) -> User:
        """Register new user."""
        # Check if email exists
        existing = await self.user_repo.get_by_email(email)
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered"
            )

        # Create user with hashed password
        user = User(email=email)
        user.set_password(password)

        return await self.user_repo.create(user)

    async def signin(self, email: str, password: str) -> Tuple[User, str]:
        """Sign in user and return token."""
        user = await self.user_repo.get_by_email(email)
        if not user or not user.verify_password(password):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password"
            )

        token = self._generate_token(user.id)
        return user, token

    def _generate_token(self, user_id: uuid.UUID) -> str:
        """Generate JWT token."""
        expires = datetime.utcnow() + timedelta(days=7)
        payload = {"sub": str(user_id), "exp": expires}
        return jwt.encode(payload, SECRET_KEY, algorithm="HS256")
```

### TodoService

```python
from typing import List, Optional
import uuid
from fastapi import HTTPException, status
from sqlmodel import Session

class TodoService:
    """Todo business logic."""

    def __init__(self, todo_repo: TodoRepository):
        self.todo_repo = todo_repo

    async def list_todos(self, user_id: uuid.UUID) -> List[Todo]:
        """Get all todos for user."""
        return await self.todo_repo.get_by_user(user_id)

    async def get_todo(
        self,
        todo_id: uuid.UUID,
        user_id: uuid.UUID
    ) -> Todo:
        """Get single todo with ownership check."""
        todo = await self.todo_repo.get_for_user(todo_id, user_id)
        if not todo:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Todo not found"
            )
        return todo

    async def create_todo(
        self,
        title: str,
        user_id: uuid.UUID
    ) -> Todo:
        """Create new todo for user."""
        todo = Todo(user_id=user_id, title=title.strip())
        return await self.todo_repo.create(todo)

    async def update_todo(
        self,
        todo_id: uuid.UUID,
        title: str,
        user_id: uuid.UUID
    ) -> Todo:
        """Update todo with ownership check."""
        todo = await self.get_todo(todo_id, user_id)
        todo.title = title.strip()
        todo.updated_at = datetime.utcnow()
        return await self.todo_repo.update(todo)

    async def delete_todo(
        self,
        todo_id: uuid.UUID,
        user_id: uuid.UUID
    ) -> None:
        """Delete todo with ownership check."""
        todo = await self.get_todo(todo_id, user_id)
        await self.todo_repo.delete(todo)

    async def toggle_complete(
        self,
        todo_id: uuid.UUID,
        user_id: uuid.UUID
    ) -> Todo:
        """Toggle todo completion status."""
        todo = await self.get_todo(todo_id, user_id)
        todo.is_complete = not todo.is_complete
        todo.updated_at = datetime.utcnow()
        return await self.todo_repo.update(todo)
```

---

## Data Flow Diagrams

### User Registration Flow
```
POST /auth/signup
    ↓
Validate: email format, password length ≥ 8
    ↓
Check: email uniqueness
    ↓
Hash password with bcrypt
    ↓
Create User with email and password_hash
    ↓
Persist to PostgreSQL
    ↓
Return 201 Created with user info
```

### User Sign-In Flow
```
POST /auth/signin
    ↓
Validate: email format
    ↓
Look up User by email
    ↓
Verify password against hash
    ↓
Generate JWT token
    ↓
Return 200 OK with token
```

### Create Todo Flow
```
POST /todos (with Authorization: Bearer <token>)
    ↓
Extract user_id from token
    ↓
Validate: title length 1-200
    ↓
Create Todo with user_id and title
    ↓
Persist to PostgreSQL (with foreign key)
    ↓
Return 201 Created with Todo
```

### View Todos Flow
```
GET /todos (with Authorization: Bearer <token>)
    ↓
Extract user_id from token
    ↓
Query: SELECT * FROM todo WHERE user_id = ?
    ↓
Return 200 OK with list of Todos
```

### Ownership Enforcement Flow
```
GET /todos/{id} (with Authorization: Bearer <token>)
    ↓
Extract user_id from token
    ↓
Query: SELECT * FROM todo WHERE id = ? AND user_id = ?
    ↓
If no results → 404 Not Found
    ↓
Return 200 OK with Todo
```

---

## Validation Summary

All data model definitions are traceable to specification requirements:

| Entity/Schema | Spec Requirement | Validation |
|---------------|------------------|------------|
| User.id | Key Entities (line 198) | UUID, auto-generated |
| User.email | AUTH-001, Key Entities | Unique, email format |
| User.password_hash | AUTH-001, line 200 | bcrypt hash, never plaintext |
| Todo.id | Key Entities (line 205) | UUID, auto-generated |
| Todo.user_id | AUTH-006, line 206 | FK to User, ownership enforced |
| Todo.title | Line 207, FR-009 | 1-200 chars, non-empty |
| Todo.is_complete | Line 208 | Boolean, defaults to False |
| Todo.created_at | Line 209 | Auto-generated timestamp |
| Todo.updated_at | Line 210 | Auto-updated timestamp |

**Data Model Complete** | **Ready for API Contracts** (`contracts/openapi.yaml`)
