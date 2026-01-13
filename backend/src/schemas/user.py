"""
User Pydantic schemas.
Request and response schemas for user authentication.
"""
from datetime import datetime
from typing import Optional
import uuid

from pydantic import BaseModel, EmailStr, Field


class UserCreate(BaseModel):
    """Schema for user registration request."""
    email: EmailStr = Field(..., description="User's email address")
    password: str = Field(
        ...,
        min_length=8,
        max_length=128,
        description="Password (8+ characters)"
    )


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


class UserSigninResponse(BaseModel):
    """Schema for sign-in response including auth token."""
    user: UserResponse
    token: str


class UserSignupResponse(BaseModel):
    """Schema for signup response."""
    id: uuid.UUID
    email: EmailStr
    created_at: datetime

    class Config:
        from_attributes = True
