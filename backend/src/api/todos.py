"""
Todo API routes.
Handles todo CRUD operations for authenticated users.
"""
from typing import List
import uuid

from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session

from src.models.user import User
from src.services.todo_service import TodoService
from src.db.connection import get_db
from src.schemas.todo import (
    TodoCreate,
    TodoUpdate,
    TodoResponse,
    TodoListResponse,
    ToggleCompleteResponse,
)
from src.api.dependencies import get_current_user


router = APIRouter(prefix="/todos", tags=["Todos"])


@router.get(
    "",
    response_model=TodoListResponse,
    summary="List all todos for current user",
    description="Returns all todos belonging to the authenticated user"
)
async def list_todos(
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_db),
) -> TodoListResponse:
    """Get all todos for the authenticated user."""
    service = TodoService(session)
    todos = service.list_todos(current_user)
    return TodoListResponse(
        todos=[TodoResponse.model_validate(todo) for todo in todos],
        total=len(todos),
    )


@router.get(
    "/{todo_id}",
    response_model=TodoResponse,
    summary="Get a specific todo",
    description="Returns a single todo by ID (must belong to authenticated user)"
)
async def get_todo(
    todo_id: str,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_db),
) -> TodoResponse:
    """Get a single todo by ID."""
    try:
        todo_uuid = uuid.UUID(todo_id)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid todo ID format"
        )

    service = TodoService(session)
    todo = service.get_todo(todo_uuid, current_user)
    return TodoResponse.model_validate(todo)


@router.post(
    "",
    response_model=TodoResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new todo",
    description="Creates a new todo item for the authenticated user"
)
async def create_todo(
    todo_data: TodoCreate,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_db),
) -> TodoResponse:
    """Create a new todo."""
    service = TodoService(session)
    todo = service.create_todo(todo_data.title, current_user)
    return TodoResponse.model_validate(todo)


@router.put(
    "/{todo_id}",
    response_model=TodoResponse,
    summary="Update a todo",
    description="Updates an existing todo's title (must belong to authenticated user)"
)
async def update_todo(
    todo_id: str,
    todo_data: TodoUpdate,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_db),
) -> TodoResponse:
    """Update an existing todo."""
    try:
        todo_uuid = uuid.UUID(todo_id)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid todo ID format"
        )

    service = TodoService(session)
    todo = service.update_todo(todo_uuid, todo_data.title, current_user)
    return TodoResponse.model_validate(todo)


@router.delete(
    "/{todo_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete a todo",
    description="Deletes a todo (must belong to authenticated user)"
)
async def delete_todo(
    todo_id: str,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_db),
) -> None:
    """Delete a todo."""
    try:
        todo_uuid = uuid.UUID(todo_id)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid todo ID format"
        )

    service = TodoService(session)
    service.delete_todo(todo_uuid, current_user)


@router.patch(
    "/{todo_id}/toggle",
    response_model=ToggleCompleteResponse,
    summary="Toggle todo completion status",
    description="Toggles a todo's is_complete status (must belong to authenticated user)"
)
async def toggle_complete(
    todo_id: str,
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_db),
) -> ToggleCompleteResponse:
    """Toggle todo completion status."""
    try:
        todo_uuid = uuid.UUID(todo_id)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid todo ID format"
        )

    service = TodoService(session)
    todo = service.toggle_complete(todo_uuid, current_user)
    return ToggleCompleteResponse(
        id=todo.id,
        is_complete=todo.is_complete,
        updated_at=todo.updated_at,
    )
