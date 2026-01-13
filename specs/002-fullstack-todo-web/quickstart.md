# Quickstart Guide: Phase II - Full-Stack Todo Web Application

**Date**: 2025-12-31
**Feature**: Phase II - Full-Stack Todo Web Application
**Branch**: `002-fullstack-todo-web`

## Overview

This guide provides step-by-step instructions for setting up and running the Phase II full-stack todo application locally. Phase II adds web authentication and persistent storage to the existing CLI application.

## Prerequisites

### General Requirements

| Requirement | Version | Description |
|-------------|---------|-------------|
| Python | 3.11+ | Backend runtime |
| Node.js | 18+ | Frontend runtime |
| PostgreSQL | 14+ | Database (via Neon or local) |
| Git | Latest | Version control |

### Development Tools

- **Backend**: pip, uvicorn (ASGI server)
- **Frontend**: npm, pnpm, or yarn (package manager)
- **Database**: psql (optional, for direct DB access) or Neon dashboard

### Accounts

- **Neon Account**: Sign up at [neon.tech](https://neon.tech) for free PostgreSQL database
- **Git**: Clone the repository locally

---

## Step 1: Clone Repository

```bash
git clone <repository-url>
cd todo-app
```

## Step 2: Backend Setup

### 2.1 Navigate to Backend Directory

```bash
cd backend
```

### 2.2 Create Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate

# On macOS/Linux:
source venv/bin/activate
```

### 2.3 Install Dependencies

```bash
pip install -r requirements.txt
```

**Expected dependencies**:
```
fastapi>=0.109.0
sqlmodel>=0.0.0
pydantic>=2.0.0
uvicorn>=0.25.0
bcrypt>=4.0.0
python-jose>=3.3.0
python-multipart>=0.0.0
better-auth>=0.1.0
```

### 2.4 Configure Environment Variables

Create a `.env` file in the `backend` directory:

```bash
# Database connection (Neon Serverless PostgreSQL)
DATABASE_URL=postgresql://username:password@ep-xxx.region.neon.tech/dbname?sslmode=require

# Authentication secret (generate with: openssl rand -hex 32)
AUTH_SECRET=your-secret-key-here-at-least-32-characters

# JWT settings (optional, defaults shown)
JWT_ALGORITHM=HS256
JWT_EXPIRATION_DAYS=7
```

**Getting Neon Connection String**:
1. Log in to [Neon Console](https://console.neon.tech)
2. Create a new project
3. Go to Connection Details
4. Copy the connection string
5. Replace `dbname` with your database name

### 2.5 Initialize Database

```bash
# Create tables from SQLModel definitions
python -m src.db.init

# Or run migrations if using Alembic
alembic upgrade head
```

### 2.6 Start Backend Server

```bash
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

**Expected output**:
```
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
INFO:     Application startup complete
```

**Verify backend is running**:
- Open http://localhost:8000 in browser
- Should see FastAPI automatic docs at http://localhost:8000/docs

---

## Step 3: Frontend Setup

### 3.1 Navigate to Frontend Directory

```bash
# From repository root
cd frontend
```

### 3.2 Install Dependencies

```bash
# Using npm
npm install

# Or using pnpm
pnpm install

# Or using yarn
yarn install
```

**Expected dependencies**:
```
next>=14.0.0
react>=18.0.0
react-dom>=18.0.0
better-auth>=0.1.0
typescript>=5.0.0
```

### 3.3 Configure Environment Variables

Create `.env.local` in the `frontend` directory:

```bash
# Backend API URL
NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1

# Auth secret (should match backend)
NEXT_PUBLIC_AUTH_SECRET=your-secret-key-here
```

### 3.4 Start Frontend Server

```bash
npm run dev
```

**Expected output**:
```
ready - started server on 0.0.0.0:3000, url: http://localhost:3000
```

**Verify frontend is running**:
- Open http://localhost:3000 in browser
- Should see redirect to sign-in page

---

## Step 4: Verify Full Stack

### 4.1 Running Services

You should have two terminal windows open:

**Terminal 1 (Backend)**:
```bash
cd backend
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

**Terminal 2 (Frontend)**:
```bash
cd frontend
npm run dev
```

### 4.2 Test User Registration

1. Navigate to http://localhost:3000/signup
2. Enter a valid email (e.g., `test@example.com`)
3. Enter a password (minimum 8 characters)
4. Click "Sign Up"
5. Should redirect to todos page

**Expected behavior**:
- Account created in PostgreSQL
- JWT token stored in frontend session
- Redirected to `/todos`

### 4.3 Test Todo Operations

1. **View todos**: Should show empty state ("Add your first todo")
2. **Create todo**: Enter "Buy groceries" and click Add
3. **Toggle todo**: Click checkbox to mark complete/incomplete
4. **Edit todo**: Click edit, change title, save
5. **Delete todo**: Click delete, confirm removal

### 4.4 Test Authentication

1. Click "Sign Out" in header
2. Should redirect to sign-in page
3. Enter credentials to sign back in
4. Should redirect to todos page with your data

---

## Project Structure Reference

### Backend Directory

```
backend/
├── src/
│   ├── api/              # FastAPI routes
│   │   ├── auth.py       # Authentication endpoints
│   │   └── todos.py      # Todo CRUD endpoints
│   ├── models/           # SQLModel entities
│   │   ├── user.py
│   │   └── todo.py
│   ├── schemas/          # Pydantic schemas
│   │   ├── user.py
│   │   └── todo.py
│   ├── services/         # Business logic
│   │   ├── auth_service.py
│   │   └── todo_service.py
│   ├── repositories/     # Data access layer
│   │   ├── user_repository.py
│   │   └── todo_repository.py
│   ├── db/               # Database utilities
│   │   └── connection.py
│   └── main.py           # FastAPI app entry point
├── tests/                # Backend tests
├── requirements.txt      # Python dependencies
└── .env                  # Environment variables
```

### Frontend Directory

```
frontend/
├── src/
│   ├── app/              # Next.js App Router pages
│   │   ├── (auth)/       # Unauthenticated routes
│   │   │   ├── signin/
│   │   │   └── signup/
│   │   ├── (dashboard)/  # Protected routes
│   │   │   └── todos/
│   │   ├── layout.tsx
│   │   └── page.tsx
│   ├── components/       # React components
│   │   ├── auth/
│   │   ├── todos/
│   │   └── ui/
│   ├── lib/              # Utilities
│   │   ├── api.ts
│   │   └── auth.ts
│   └── types/            # TypeScript types
├── tests/                # Frontend tests
├── package.json
└── .env.local
```

---

## Troubleshooting

### Backend Issues

**Port 8000 already in use**:
```bash
# Find process using port
netstat -ano | findstr :8000

# Kill the process (Windows)
taskkill /PID <PID> /F

# Or use a different port
uvicorn src.main:app --reload --port 8001
```

**Database connection failed**:
- Verify `DATABASE_URL` in `.env` is correct
- Ensure Neon project is active
- Check SSL mode is `require`
- Test connection: `psql <DATABASE_URL>`

**Import errors**:
- Ensure virtual environment is activated
- Reinstall dependencies: `pip install -r requirements.txt`
- Check Python version: `python --version`

### Frontend Issues

**Port 3000 already in use**:
```bash
# Kill process on port 3000 (Windows)
netstat -ano | findstr :3000
taskkill /PID <PID> /F

# Or use different port
npm run dev -- -p 3001
```

**Module not found errors**:
- Delete `node_modules` and `package-lock.json`
- Reinstall: `npm install`

**API connection refused**:
- Verify backend is running on port 8000
- Check `NEXT_PUBLIC_API_URL` in `.env.local`
- CORS should be configured in backend

### Common Errors

| Error | Solution |
|-------|----------|
| `connection refused` | Ensure backend is running |
| `database does not exist` | Create Neon database |
| `authentication failed` | Check DATABASE_URL credentials |
| `module not found` | Reinstall npm/pip dependencies |
| `port already in use` | Kill existing process or use different port |

---

## Testing the Application

### Backend Tests

```bash
cd backend

# Run all tests
pytest

# Run with coverage
pytest --cov=src

# Run specific test file
pytest tests/unit/test_todo_service.py
```

### Frontend Tests

```bash
cd frontend

# Run unit tests
npm test

# Run E2E tests
npm run test:e2e
```

### API Contract Validation

```bash
# Validate OpenAPI spec
npm run validate:api

# Or using a CLI tool
npx @apidevtools/swagger-cli validate contracts/openapi.yaml
```

---

## Development Workflow

### Making Changes

1. **Backend changes**: Automatically reloaded with `--reload` flag
2. **Frontend changes**: Automatically reloaded with `npm run dev`
3. **Database schema**: Recreate tables or run migrations

### Code Quality

```bash
# Backend linting
cd backend
ruff check src/
black src/
mypy src/

# Frontend linting
cd frontend
npm run lint
npm run format
```

---

## Next Steps

After successfully running the application locally:

1. **Review architecture**: Read `plan.md` for technical decisions
2. **Understand data model**: Read `data-model.md` for entity definitions
3. **Review API contracts**: Read `contracts/openapi.yaml` for endpoint specs
4. **Generate tasks**: Run `/sp.tasks` to create implementation tasks
5. **Begin implementation**: Start with backend setup, then frontend

---

**Quickstart Complete** | **Ready for Implementation** (`/sp.tasks`)
