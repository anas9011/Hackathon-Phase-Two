"""
Todo repository for data access.
Handles CRUD operations for Todo entities with user ownership.
"""
from datetime import datetime, timezone
from typing import List, Optional
from sqlmodel import Session, select, and_, func
import uuid

from src.models.todo import Todo


def utcnow() -> datetime:
    """Return current UTC time with timezone info."""
    return datetime.now(timezone.utc)


class TodoRepository:
    """Data access layer for Todo entity."""

    def __init__(self, session: Session):
        self.session = session

    def get_by_user(self, user_id: uuid.UUID) -> List[Todo]:
        """Get all todos for a user, ordered by creation date (newest first)."""
        statement = (
            select(Todo)
            .where(Todo.user_id == user_id)
            .order_by(Todo.created_at.desc())
        )
        return self.session.execute(statement).scalars().all()

    def get_by_id(self, todo_id: uuid.UUID) -> Optional[Todo]:
        """Get todo by UUID."""
        return self.session.get(Todo, todo_id)

    def get_for_user(self, todo_id: uuid.UUID, user_id: uuid.UUID) -> Optional[Todo]:
        """Get todo with ownership verification."""
        statement = select(Todo).where(
            and_(
                Todo.id == todo_id,
                Todo.user_id == user_id
            )
        )
        return self.session.execute(statement).scalar_one_or_none()

    def create(self, todo: Todo) -> Todo:
        """Create new todo."""
        self.session.add(todo)
        self.session.commit()
        self.session.refresh(todo)
        return todo

    def update(self, todo: Todo) -> Todo:
        """Update existing todo."""
        todo.updated_at = utcnow()
        self.session.commit()
        self.session.refresh(todo)
        return todo

    def delete(self, todo: Todo) -> None:
        """Delete todo."""
        self.session.delete(todo)
        self.session.commit()

    def count_by_user(self, user_id: uuid.UUID) -> int:
        """Count todos for a user."""
        statement = select(func.count()).select_from(Todo).where(Todo.user_id == user_id)
        result = self.session.execute(statement).scalar_one()
        return result
