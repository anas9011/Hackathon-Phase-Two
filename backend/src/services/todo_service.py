"""
Todo service.
Handles todo business logic with user ownership enforcement.
"""
from typing import List, Optional
from sqlmodel import Session
import uuid

from fastapi import HTTPException, status

from src.models.todo import Todo
from src.models.user import User
from src.repositories.todo_repository import TodoRepository


class TodoService:
    """Todo business logic."""

    def __init__(self, session: Session):
        self.session = session
        self.repo = TodoRepository(session)

    def list_todos(self, user: User) -> List[Todo]:
        """Get all todos for user."""
        return self.repo.get_by_user(user.id)

    def get_todo(self, todo_id: uuid.UUID, user: User) -> Todo:
        """Get single todo with ownership check."""
        todo = self.repo.get_for_user(todo_id, user.id)
        if todo is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Todo not found"
            )
        return todo

    def create_todo(self, title: str, user: User) -> Todo:
        """Create new todo for user."""
        todo = Todo(
            user_id=user.id,
            title=title.strip(),
            is_complete=False,
        )
        return self.repo.create(todo)

    def update_todo(
        self,
        todo_id: uuid.UUID,
        title: str,
        user: User
    ) -> Todo:
        """Update todo with ownership check."""
        todo = self.get_todo(todo_id, user)
        todo.title = title.strip()
        return self.repo.update(todo)

    def delete_todo(self, todo_id: uuid.UUID, user: User) -> None:
        """Delete todo with ownership check."""
        todo = self.get_todo(todo_id, user)
        self.repo.delete(todo)

    def toggle_complete(self, todo_id: uuid.UUID, user: User) -> Todo:
        """Toggle todo completion status."""
        todo = self.get_todo(todo_id, user)
        todo.is_complete = not todo.is_complete
        return self.repo.update(todo)
