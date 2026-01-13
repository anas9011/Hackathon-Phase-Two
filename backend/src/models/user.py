"""
User SQLModel entity.
Represents an authenticated user account with email and password.
"""
from datetime import datetime, timezone
from typing import List, Optional
import uuid

import bcrypt
from sqlmodel import Field, Relationship, SQLModel


def utcnow() -> datetime:
    """Return current UTC time with timezone info."""
    return datetime.now(timezone.utc)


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
        description="User's email address (unique, used for authentication)",
        max_length=255,
    )
    password_hash: str = Field(
        description="bcrypt hashed password (never stores plaintext)",
        max_length=255,
    )
    created_at: datetime = Field(
        default_factory=utcnow,
        description="Account creation timestamp"
    )
    updated_at: datetime = Field(
        default_factory=utcnow,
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
        self.password_hash = bcrypt.hashpw(
            password.encode('utf-8'),
            salt
        ).decode('utf-8')

    def verify_password(self, password: str) -> bool:
        """Verify a plaintext password against the stored hash."""
        return bcrypt.checkpw(
            password.encode('utf-8'),
            self.password_hash.encode('utf-8')
        )

    def __repr__(self) -> str:
        return f"<User id={self.id} email={self.email}>"
