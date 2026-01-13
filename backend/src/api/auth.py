"""
Authentication API routes.
Handles user registration, sign-in, and session management.
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session

from src.config import settings
from src.models.user import User
from src.repositories.user_repository import UserRepository
from src.services.auth_service import AuthService
from src.db.connection import get_db
from src.schemas.user import (
    UserCreate,
    UserSignin,
    UserResponse,
    UserSigninResponse,
    UserSignupResponse,
)
from src.api.dependencies import get_current_user


router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post(
    "/signup",
    response_model=UserSignupResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Register a new user",
    description="Creates a new user account with email and password"
)
async def signup(
    user_data: UserCreate,
    session: Session = Depends(get_db),
) -> UserSignupResponse:
    """
    Register a new user.

    - **email**: Valid email address (must be unique)
    - **password**: Minimum 8 characters
    """
    user_repo = UserRepository(session)
    auth_service = AuthService(user_repo)

    try:
        user = auth_service.register(user_data.email, user_data.password)
    except HTTPException:
        raise

    return UserSignupResponse(
        id=user.id,
        email=user.email,
        created_at=user.created_at,
    )


@router.post(
    "/signin",
    response_model=UserSigninResponse,
    summary="Sign in an existing user",
    description="Authenticates user and returns a JWT token"
)
async def signin(
    credentials: UserSignin,
    session: Session = Depends(get_db),
) -> UserSigninResponse:
    """
    Sign in with email and password.

    Returns user info and JWT token for subsequent authenticated requests.
    """
    user_repo = UserRepository(session)
    auth_service = AuthService(user_repo)

    try:
        user, token = auth_service.signin(credentials.email, credentials.password)
    except HTTPException:
        raise

    return UserSigninResponse(
        user=UserResponse(
            id=user.id,
            email=user.email,
            created_at=user.created_at,
        ),
        token=token,
    )


@router.post(
    "/signout",
    status_code=status.HTTP_200_OK,
    summary="Sign out the current user",
    description="Ends the user's session (client should discard token)"
)
async def signout() -> dict:
    """
    Sign out the current user.

    Note: The client should discard the JWT token. For this implementation,
    we don't maintain a server-side token blacklist.
    """
    return {"message": "Successfully signed out"}


@router.get(
    "/me",
    response_model=UserResponse,
    summary="Get current user info",
    description="Returns the currently authenticated user's information"
)
async def get_me(
    current_user: User = Depends(get_current_user),
) -> UserResponse:
    """
    Get the current authenticated user's information.

    Requires valid JWT token in Authorization header.
    """
    return UserResponse(
        id=current_user.id,
        email=current_user.email,
        created_at=current_user.created_at,
    )
