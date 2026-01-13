# Implementation Plan: Phase II - Full-Stack Todo Web Application

**Branch**: `002-fullstack-todo-web` | **Date**: 2025-12-31 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `/specs/002-fullstack-todo-web/spec.md`

## Summary

Phase II transforms the Phase I CLI todo application into a full-stack web application with user authentication and persistent storage. The architecture consists of a Python FastAPI REST API backend using SQLModel for ORM and Neon Serverless PostgreSQL for persistence, paired with a Next.js TypeScript frontend using Better Auth for authentication. Users can register, sign in, and manage their personal todo lists with full CRUD operations. All todos are strictly associated with the authenticated user, ensuring data isolation.

## Technical Context

**Language/Version (Backend)**: Python 3.11+
**Language/Version (Frontend)**: TypeScript 5.x
**Primary Dependencies (Backend)**: FastAPI, SQLModel, Pydantic v2, Better Auth
**Primary Dependencies (Frontend)**: Next.js 14+, React 18+, Better Auth client
**Storage**: Neon Serverless PostgreSQL (cloud-hosted)
**Testing (Backend)**: pytest for unit and integration tests
**Testing (Frontend)**: Jest/Vitest for unit tests, Playwright for E2E
**Target Platform**: Web browser (desktop and mobile)
**Project Type**: Full-stack web application with separate frontend and backend
**Performance Goals**: API response <200ms p95, page load <3 seconds
**Constraints**: No AI, no agents, no background workers, Phase I functionality preserved
**Scale/Scope**: 100 concurrent users (scalable in future phases)

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### Principle I: Spec-Driven Development Mandate
- ✅ **PASS**: Planning phase follows approved specification from `specs/002-fullstack-todo-web/spec.md`
- ✅ **PASS**: No implementation begun; design-only phase
- ✅ **PASS**: All design decisions traceable to spec requirements (AUTH-001 through FE-011)

### Principle II: Agent Behavior Rules
- ✅ **PASS**: No features beyond spec requirements (8 user stories: Register, Sign In, View Todos, Create Todo, Edit Todo, Delete Todo, Toggle Completion, Sign Out)
- ✅ **PASS**: No deviation from approved specification
- ✅ **PASS**: Architecture choices serve spec requirements only (REST API per API-001, PostgreSQL per API-009, Better Auth per AUTH dependencies)

### Principle III: Phase Governance
- ✅ **PASS**: Phase II scope maintained (Full-stack web, REST API, authentication, PostgreSQL)
- ✅ **PASS**: No Phase I features removed; CLI remains accessible (spec line 237)
- ✅ **PASS**: No Phase III+ features (no AI, no agents, no Kafka, no Kubernetes)
- ✅ **PASS**: Architecture is Phase II-appropriate; will evolve through updated specs in future phases

### Principle IV: Technology Stack Constraints
- ✅ **PASS**: Python 3.11+ per constitutional mandate
- ✅ **PASS**: FastAPI for REST API per Phase II+ mandate
- ✅ **PASS**: SQLModel for ORM per Phase II+ mandate
- ✅ **PASS**: Neon Serverless PostgreSQL per Phase II+ mandate
- ✅ **PASS**: Pydantic v2 for validation per Phase II+ mandate
- ✅ **PASS**: Better Auth for authentication per Phase II+ mandate
- ✅ **PASS**: Next.js with TypeScript and React 18+ per Phase II+ mandate

### Principle V: Clean Architecture Principles
- ✅ **PASS**: Separation of concerns: API layer separate from service layer, models, and data access
- ✅ **PASS**: Business logic (todo CRUD, authentication) separated from presentation (Next.js frontend)
- ✅ **PASS**: Single responsibility: Each module handles one concern
- ✅ **PASS**: Explicit boundaries: Clear layers between API routes, services, models, and repositories
- ✅ **PASS**: Dependency inversion: High-level modules depend on abstractions (protocols/interfaces)

### Principle VI: Quality and Testing Standards
- ✅ **PASS**: Type hints required for all Python functions
- ✅ **PASS**: TypeScript strict mode for frontend
- ✅ **PASS**: Testing strategy defined: pytest for backend, Jest/Vitest for frontend unit tests
- ✅ **PASS**: Contract tests for API endpoints verifying input/output schemas
- ✅ **PASS**: OpenAPI/Swagger documentation for all public APIs

**Constitution Compliance: ✅ APPROVED - All principles satisfied, no violations**

## Project Structure

### Documentation (this feature)

```text
specs/002-fullstack-todo-web/
├── plan.md              # This file (/sp.plan command output)
├── spec.md              # Feature specification (already exists)
├── research.md          # Phase 0 output (generated next)
├── data-model.md        # Phase 1 output (generated next)
├── quickstart.md        # Phase 1 output (user guide)
├── contracts/           # Phase 1 output (/sp.plan command)
│   └── openapi.yaml     # OpenAPI 3.0 specification for REST API
└── checklists/
    └── requirements.md  # Spec quality validation (already exists)
```

### Source Code (repository root)

```text
src/                          # Phase I CLI application (preserved)
├── models/
│   └── task.py               # Phase I Task dataclass
├── services/
│   └── task_manager.py       # Phase I TaskManager (in-memory)
├── cli/
│   └── interface.py          # Phase I CLI interface
└── main.py                   # Phase I entry point

backend/                      # Phase II new component
├── src/
│   ├── models/               # SQLModel entities (User, Todo)
│   │   ├── user.py
│   │   └── todo.py
│   ├── schemas/              # Pydantic schemas (request/response)
│   │   ├── user.py
│   │   └── todo.py
│   ├── api/                  # FastAPI routes
│   │   ├── auth.py           # Authentication endpoints
│   │   └── todos.py          # Todo CRUD endpoints
│   ├── services/             # Business logic
│   │   ├── auth_service.py
│   │   └── todo_service.py
│   ├── repositories/         # Data access layer
│   │   ├── user_repository.py
│   │   └── todo_repository.py
│   ├── db/                   # Database connection
│   │   └── connection.py
│   └── main.py               # FastAPI application entry point
├── tests/
│   ├── unit/
│   ├── integration/
│   └── contract/             # API contract tests
└── pyproject.toml            # Python dependencies

frontend/                     # Phase II new component
├── src/
│   ├── app/                  # Next.js App Router pages
│   │   ├── (auth)/           # Auth route group
│   │   │   ├── signin/
│   │   │   └── signup/
│   │   ├── (dashboard)/      # Protected route group
│   │   │   └── todos/
│   │   ├── layout.tsx
│   │   └── page.tsx          # Redirects based on auth state
│   ├── components/           # React components
│   │   ├── auth/
│   │   ├── todos/
│   │   └── ui/               # Reusable UI components
│   ├── lib/                  # Utilities and configurations
│   │   ├── api.ts            # API client
│   │   └── auth.ts           # Better Auth configuration
│   └── types/                # TypeScript type definitions
├── tests/
│   ├── unit/
│   └── e2e/                  # Playwright E2E tests
├── next.config.js
├── tsconfig.json
└── package.json
```

**Structure Decision**: Separate backend and frontend directories with clear module separation. The backend follows layered architecture (models → schemas → repositories → services → api) ensuring clean separation of concerns. The frontend uses Next.js App Router with route groups to separate authenticated and unauthenticated areas. Phase I CLI code is preserved in `src/` as required by spec line 237.

---

## Phase 0: Research & Design Decisions

### Research Findings Summary

**Decision**: Use FastAPI + SQLModel + Better Auth + Next.js for Phase II implementation

**Backend Technology Decisions**:
- **Framework**: FastAPI provides automatic OpenAPI documentation, type validation via Pydantic, and async support
- **ORM**: SQLModel combines Pydantic and SQLAlchemy, enabling type-safe database operations
- **Database**: Neon Serverless PostgreSQL provides serverless PostgreSQL with autoscaling
- **Authentication**: Better Auth provides a type-safe authentication library with email/password support

**Frontend Technology Decisions**:
- **Framework**: Next.js 14+ with App Router for server-side rendering and routing
- **Language**: TypeScript for type safety across frontend codebase
- **Auth**: Better Auth React client for authentication state management
- **Styling**: CSS Modules or Tailwind CSS (implementation detail, not specified in constraints)

**API Design Principles**:
- RESTful endpoints with JSON request/response bodies
- JWT-based authentication via Better Auth
- Proper HTTP status codes for errors (401, 403, 404, 422, 500)
- Input validation via Pydantic schemas with descriptive error messages

---

## Phase 1: Design Artifacts

### Data Model (see data-model.md)

**User Entity**:
- `id`: UUID primary key
- `email`: Unique email address
- `password_hash`: bcrypt hashed password
- `created_at`: Account creation timestamp
- `updated_at`: Last update timestamp

**Todo Entity**:
- `id`: UUID primary key
- `user_id`: Foreign key to User (ownership)
- `title`: Todo title (max 200 characters)
- `is_complete`: Boolean completion status
- `created_at`: Todo creation timestamp
- `updated_at`: Last update timestamp

**Relationships**:
- User has many Todos (one-to-many)
- Todo belongs to exactly one User

### API Contracts (see contracts/openapi.yaml)

**Authentication Endpoints**:
- `POST /auth/signup` - Register new user
- `POST /auth/signin` - Sign in existing user
- `POST /auth/signout` - Sign out current user
- `GET /auth/me` - Get current user info

**Todo Endpoints**:
- `GET /todos` - List all todos for authenticated user
- `POST /todos` - Create new todo
- `GET /todos/{id}` - Get single todo
- `PUT /todos/{id}` - Update todo
- `DELETE /todos/{id}` - Delete todo
- `PATCH /todos/{id}/toggle` - Toggle completion status

### Quickstart Guide (see quickstart.md)

**Purpose**: Developer guide explaining how to set up and run the full-stack application locally

**Sections**:
1. Prerequisites (Node.js, Python 3.11+, Neon account)
2. Backend setup (environment variables, dependencies, database migration)
3. Frontend setup (environment variables, dependencies)
4. Running both services (development mode)
5. Testing the full workflow

---

## Constitution Re-Check (Post-Design)

Re-evaluating constitutional compliance after detailed design:

### Principle I: Spec-Driven Development Mandate
- ✅ **PASS**: All design decisions traceable to spec requirements
- ✅ **PASS**: No implementation yet; ready for task breakdown phase

### Principle II: Agent Behavior Rules
- ✅ **PASS**: No features beyond spec (8 user stories as defined)
- ✅ **PASS**: No abstractions beyond what spec requires (no plugin system, no webhooks)

### Principle III: Phase Governance
- ✅ **PASS**: No Phase III+ features in design (no AI, no agents, no cloud infrastructure)
- ✅ **PASS**: Phase I CLI preserved in `src/` directory
- ✅ **PASS**: Architecture appropriate for Phase II

### Principle IV: Technology Stack Constraints
- ✅ **PASS**: All technologies match constitutional Phase II+ mandates
- ✅ **PASS**: No unapproved technologies introduced

### Principle V: Clean Architecture Principles
- ✅ **PASS**: Four-layer backend architecture (models → schemas → repositories → services → api)
- ✅ **PASS**: Frontend separates pages, components, and lib utilities
- ✅ **PASS**: Clear boundaries between frontend and backend

### Principle VI: Quality and Testing Standards
- ✅ **PASS**: Type hints specified for all Python functions
- ✅ **PASS**: TypeScript strict mode for frontend
- ✅ **PASS**: API contract tests defined in OpenAPI format
- ✅ **PASS**: Testing strategy covers unit, integration, and E2E

**Final Constitution Compliance: ✅ APPROVED**

---

## Next Steps

1. **Generate detailed design documents**:
   - `data-model.md`: Complete User and Todo entities with SQLModel definitions
   - `quickstart.md`: Developer setup guide for local development
   - `contracts/openapi.yaml`: Complete OpenAPI 3.0 specification

2. **Execute `/sp.tasks` command**: Generate task breakdown (tasks.md) with:
   - Phase 1: Project setup (backend structure, frontend structure, dependencies)
   - Phase 2: Database (PostgreSQL schema, SQLModel entities, database connection)
   - Phase 3: Authentication (Better Auth backend, React client, auth pages)
   - Phase 4: Todo API (REST endpoints, services, repositories)
   - Phase 5: Frontend (todo pages, components, API integration)
   - Phase 6: Integration (auth flow, error handling, testing)

3. **Implementation order** (per user story priorities):
   - P1: User Registration → Sign In → View Todos (foundation)
   - P2: Create Todo (with View Todos)
   - P3: Toggle Todo Completion
   - P4: Edit Todo → Delete Todo
   - P5: User Sign Out

4. **Validation gates**:
   - All tests pass (unit + integration + E2E)
   - Constitution compliance verified
   - API contracts validated against OpenAPI spec
   - quickstart.md walkthrough successfully executed

---

**Planning Phase Complete** | **Ready for Task Breakdown** (`/sp.tasks`)
