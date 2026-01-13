"""
Todo SQLModel entity.
Represents a single todo item owned by a specific user.
"""
from datetime import datetime, timezone
from typing import Optional
import uuid

from sqlmodel import Field, Relationship, SQLModel


def utcnow() -> datetime:
    """Return current UTC time with timezone info."""
    return datetime.now(timezone.utc)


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
        description="Reference to the owning user",
        ondelete="CASCADE",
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
        default_factory=utcnow,
        description="Todo creation timestamp"
    )
    updated_at: datetime = Field(
        default_factory=utcnow,
        description="Last update timestamp"
    )

    # Relationship to User (many-to-one)
    user: "User" = Relationship(back_populates="todos")

    def __repr__(self) -> str:
        return f"<Todo id={self.id} title={self.title[:20]}...>"
