"""
Todo Pydantic schemas.
Request and response schemas for todo CRUD operations.
"""
from datetime import datetime
from typing import List, Optional
import uuid

from pydantic import BaseModel, Field


class TodoCreate(BaseModel):
    """Schema for creating a new todo."""
    title: str = Field(
        ...,
        min_length=1,
        max_length=200,
        description="Todo title (1-200 characters)"
    )


class TodoUpdate(BaseModel):
    """Schema for updating an existing todo."""
    title: str = Field(
        ...,
        min_length=1,
        max_length=200,
        description="Updated title (1-200 characters)"
    )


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
    todos: List[TodoResponse]
    total: int


class ToggleCompleteResponse(BaseModel):
    """Schema for toggle completion response."""
    id: uuid.UUID
    is_complete: bool
    updated_at: datetime
