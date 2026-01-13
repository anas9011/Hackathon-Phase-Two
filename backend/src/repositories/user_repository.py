"""
User repository for data access.
Handles CRUD operations for User entities.
"""
from typing import Optional
from sqlmodel import Session, select
import uuid

from src.models.user import User


class UserRepository:
    """Data access layer for User entity."""

    def __init__(self, session: Session):
        self.session = session

    def get_by_id(self, user_id: uuid.UUID) -> Optional[User]:
        """Get user by UUID."""
        return self.session.get(User, user_id)

    def get_by_email(self, email: str) -> Optional[User]:
        """Get user by email (for sign-in)."""
        statement = select(User).where(User.email == email)
        return self.session.execute(statement).scalar_one_or_none()

    def create(self, user: User) -> User:
        """Create new user."""
        self.session.add(user)
        self.session.commit()
        self.session.refresh(user)
        return user

    def delete(self, user: User) -> None:
        """Delete user and cascade to todos."""
        self.session.delete(user)
        self.session.commit()

    def email_exists(self, email: str) -> bool:
        """Check if email already exists."""
        user = self.get_by_email(email)
        return user is not None
