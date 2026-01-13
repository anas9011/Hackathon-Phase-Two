"""
Custom exception handlers.
Provides consistent error responses across the API.
"""
from typing import Any, Dict, List, Optional

from fastapi import FastAPI, HTTPException, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse


class ValidationErrorDetail:
    """Single validation error detail."""

    def __init__(
        self,
        loc: List[str],
        msg: str,
        type: str,
    ):
        self.loc = loc
        self.msg = msg
        self.type = type

    def dict(self) -> Dict[str, Any]:
        return {
            "loc": self.loc,
            "msg": self.msg,
            "type": self.type,
        }


def setup_exception_handlers(app: FastAPI) -> None:
    """Register exception handlers with the FastAPI app."""

    @app.exception_handler(status.HTTP_401_UNAUTHORIZED)
    async def unauthorized_exception_handler(
        request: Request,
        exc: HTTPException
    ) -> JSONResponse:
        """Handle 401 Unauthorized errors."""
        return JSONResponse(
            status_code=status.HTTP_401_UNAUTHORIZED,
            content={"detail": exc.detail},
            headers=exc.headers,
        )

    @app.exception_handler(status.HTTP_403_FORBIDDEN)
    async def forbidden_exception_handler(
        request: Request,
        exc: HTTPException
    ) -> JSONResponse:
        """Handle 403 Forbidden errors."""
        return JSONResponse(
            status_code=status.HTTP_403_FORBIDDEN,
            content={"detail": exc.detail},
        )

    @app.exception_handler(status.HTTP_404_NOT_FOUND)
    async def not_found_exception_handler(
        request: Request,
        exc: HTTPException
    ) -> JSONResponse:
        """Handle 404 Not Found errors."""
        return JSONResponse(
            status_code=status.HTTP_404_NOT_FOUND,
            content={"detail": exc.detail},
        )

    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(
        request: Request,
        exc: RequestValidationError
    ) -> JSONResponse:
        """Handle Pydantic validation errors."""
        errors = []
        for error in exc.errors():
            errors.append(ValidationErrorDetail(
                loc=list(error.get("loc", [])),
                msg=error.get("msg", "Invalid value"),
                type=error.get("type", "value_error"),
            ))

        return JSONResponse(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            content={"detail": [e.dict() for e in errors]},
        )

    @app.exception_handler(Exception)
    async def general_exception_handler(
        request: Request,
        exc: Exception
    ) -> JSONResponse:
        """Handle unexpected exceptions."""
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content={"detail": "An unexpected error occurred"},
        )
