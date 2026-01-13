"""
FastAPI application entry point.
Main module that creates and configures the FastAPI app.
"""
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text

from src.config import settings
from src.db.connection import init_db, engine
from src.api.exceptions import setup_exception_handlers
from src.api.auth import router as auth_router
from src.api.todos import router as todos_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan context manager."""
    # Startup: Initialize database tables
    init_db()
    yield
    # Shutdown: Cleanup if needed


# Create FastAPI application
app = FastAPI(
    title="Evolution of Todo API",
    description="REST API for Phase II Full-Stack Todo Web Application",
    version="1.0.0",
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc",
)

# Setup exception handlers
setup_exception_handlers(app)

# Configure CORS for frontend using settings
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001", "http://127.0.0.1:3000", "http://127.0.0.1:3001"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routers with versioned prefix
app.include_router(auth_router, prefix="/api/v1")
app.include_router(todos_router, prefix="/api/v1")


@app.get("/", tags=["Health"])
async def root() -> dict:
    """Root endpoint - API health check."""
    return {
        "name": "Evolution of Todo API",
        "version": "1.0.0",
        "status": "running",
    }


@app.get("/health", tags=["Health"])
async def health_check() -> dict:
    """Health check endpoint with database connectivity test."""
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        return {"status": "healthy", "database": "connected"}
    except Exception as e:
        return {"status": "healthy", "database": "disconnected", "error": str(e)}


@app.get("/api/v1/health", tags=["Health"])
async def api_health_check() -> dict:
    """API v1 health check endpoint."""
    return {"status": "healthy", "api_version": "v1"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "src.main:app",
        host=settings.api_host,
        port=settings.api_port,
        reload=True,
    )
