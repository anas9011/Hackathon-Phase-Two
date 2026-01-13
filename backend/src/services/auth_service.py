"""
Authentication service.
Handles user registration, sign-in, and JWT token generation.
"""
from datetime import datetime, timedelta, timezone
from typing import Tuple

from fastapi import HTTPException, status
from jose import JWTError, jwt
import uuid

from src.config import settings
from src.models.user import User
from src.repositories.user_repository import UserRepository


def utcnow() -> datetime:
    """Return current UTC time with timezone info."""
    return datetime.now(timezone.utc)


class AuthService:
    """Authentication business logic."""

    def __init__(self, user_repo: UserRepository):
        self.user_repo = user_repo

    def register(self, email: str, password: str) -> User:
        """
        Register a new user.

        Args:
            email: User's email address
            password: Plaintext password (will be hashed)

        Returns:
            Created User object

        Raises:
            HTTPException: If email already exists
        """
        # Check if email already exists
        if self.user_repo.email_exists(email):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered"
            )

        # Create user with hashed password
        user = User(email=email)
        user.set_password(password)

        return self.user_repo.create(user)

    def signin(self, email: str, password: str) -> Tuple[User, str]:
        """
        Sign in an existing user.

        Args:
            email: User's email address
            password: Plaintext password

        Returns:
            Tuple of (User, JWT token)

        Raises:
            HTTPException: If credentials are invalid
        """
        # Look up user by email
        user = self.user_repo.get_by_email(email)

        if user is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password"
            )

        # Verify password
        if not user.verify_password(password):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password"
            )

        # Generate JWT token
        token = self._generate_token(user.id)

        return user, token

    def _generate_token(self, user_id: uuid.UUID) -> str:
        """Generate JWT token for user."""
        expires = utcnow() + timedelta(days=settings.jwt_expiration_days)
        payload = {
            "sub": str(user_id),
            "exp": expires,
            "iat": utcnow(),
        }
        return jwt.encode(
            payload,
            settings.auth_secret,
            algorithm=settings.jwt_algorithm
        )

    def verify_token(self, token: str) -> uuid.UUID:
        """
        Verify JWT token and return user ID.

        Args:
            token: JWT token

        Returns:
            User ID from token

        Raises:
            HTTPException: If token is invalid or expired
        """
        try:
            payload = jwt.decode(
                token,
                settings.auth_secret,
                algorithms=[settings.jwt_algorithm]
            )
            user_id = payload.get("sub")
            if user_id is None:
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Invalid token"
                )
            return uuid.UUID(user_id)
        except JWTError as e:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail=f"Invalid token: {str(e)}"
            )

    def get_user_by_token(self, token: str) -> User:
        """
        Get user from JWT token.

        Args:
            token: JWT token

        Returns:
            User object

        Raises:
            HTTPException: If token is invalid or user not found
        """
        user_id = self.verify_token(token)
        user = self.user_repo.get_by_id(user_id)

        if user is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="User not found"
            )

        return user
