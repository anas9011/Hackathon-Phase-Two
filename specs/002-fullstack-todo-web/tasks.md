# Tasks: Phase II - Full-Stack Todo Web Application

**Input**: Design documents from `/specs/002-fullstack-todo-web/`
**Prerequisites**: plan.md (✅ complete), spec.md (✅ complete), research.md, data-model.md, contracts/openapi.yaml
**Branch**: `002-fullstack-todo-web`

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2)
- Include exact file paths in descriptions

---

## Phase 1: Backend Setup (Shared Infrastructure)

**Purpose**: Initialize backend project structure and dependencies

- [ ] T001 [P] Create backend directory structure per plan.md
  - Create: `backend/src/{models,schemas,api,services,repositories,db}/`
  - Create: `backend/tests/{unit,integration,contract}/`
  - Create: `backend/pyproject.toml`
  - **Expected outcome**: Empty but properly structured backend project
  - **Artifacts**: Directory structure, `__init__.py` files

- [ ] T002 Initialize Python project with FastAPI dependencies
  - Install: fastapi, uvicorn, sqlmodel, pydantic, bcrypt, python-jose, python-multipart, better-auth
  - Configure pyproject.toml with project metadata
  - **Expected outcome**: `pyproject.toml` with all Phase II+ dependencies
  - **Artifacts**: `backend/pyproject.toml`, `backend/requirements.txt`

- [ ] T003 [P] Configure linting and formatting for backend
  - Add ruff configuration to pyproject.toml
  - Add black configuration to pyproject.toml
  - Add mypy configuration for type checking
  - **Expected outcome**: Code quality tools configured and ready
  - **Artifacts**: `pyproject.toml` sections for ruff, black, mypy

- [ ] T004 Create backend environment configuration
  - Create: `backend/.env.example` with DATABASE_URL, AUTH_SECRET variables
  - Create: `backend/src/config.py` for environment variable loading
  - **Expected outcome**: Environment variables can be loaded safely
  - **Artifacts**: `backend/.env.example`, `backend/src/config.py`

---

## Phase 2: Database Infrastructure (Foundational - CRITICAL)

**Purpose**: Database connection and entity models that ALL user stories depend on

**⚠️ CRITICAL**: No user story implementation can begin until this phase is complete

- [ ] T005 Setup Neon PostgreSQL connection with SQLModel
  - Create: `backend/src/db/connection.py` with async engine setup
  - Configure connection pooling for Neon serverless
  - **Expected outcome**: Database connection to Neon PostgreSQL works
  - **Artifacts**: `backend/src/db/connection.py`
  - **Reference**: data-model.md "Database Connection Pattern"

- [ ] T006 Create User SQLModel entity
  - Create: `backend/src/models/user.py` with User class
  - Define: id (UUID), email (unique), password_hash, created_at, updated_at
  - Add: bcrypt password hashing methods
  - **Expected outcome**: User entity ready for database operations
  - **Artifacts**: `backend/src/models/user.py`
  - **Reference**: data-model.md "User Entity", spec.md lines 198-202

- [ ] T007 Create Todo SQLModel entity
  - Create: `backend/src/models/todo.py` with Todo class
  - Define: id (UUID), user_id (FK), title (max 200), is_complete, timestamps
  - Add: relationship to User
  - **Expected outcome**: Todo entity ready for database operations
  - **Artifacts**: `backend/src/models/todo.py`
  - **Reference**: data-model.md "Todo Entity", spec.md lines 204-210

- [ ] T008 Create database initialization script
  - Create: `backend/src/db/__init__.py` with table creation
  - Implement: `create_all()` from SQLModel.metadata
  - **Expected outcome**: `python -m src.db.init` creates all tables
  - **Artifacts**: `backend/src/db/__init__.py`
  - **Reference**: data-model.md "Migration Approach"

- [ ] T009 Create UserRepository for data access
  - Create: `backend/src/repositories/user_repository.py`
  - Implement: `get_by_id()`, `get_by_email()`, `create()`
  - **Expected outcome**: User data access layer working
  - **Artifacts**: `backend/src/repositories/user_repository.py`
  - **Reference**: data-model.md "UserRepository"

- [ ] T010 Create TodoRepository for data access
  - Create: `backend/src/repositories/todo_repository.py`
  - Implement: `get_by_user()`, `get_for_user()` (with ownership check), `create()`, `update()`, `delete()`
  - **Expected outcome**: Todo data access layer with ownership enforcement
  - **Artifacts**: `backend/src/repositories/todo_repository.py`
  - **Reference**: data-model.md "TodoRepository"

**Checkpoint**: Database infrastructure ready - user story implementation can now begin

---

## Phase 3: Backend Authentication Infrastructure (Foundational)

**Purpose**: Authentication middleware and services that all protected endpoints depend on

- [ ] T011 Create authentication service
  - Create: `backend/src/services/auth_service.py`
  - Implement: `register()` with email uniqueness check and password hashing
  - Implement: `signin()` with password verification
  - Implement: JWT token generation
  - **Expected outcome**: Auth service handles registration and sign-in
  - **Artifacts**: `backend/src/services/auth_service.py`
  - **Reference**: data-model.md "AuthService", spec.md AUTH-001, AUTH-003, AUTH-004

- [ ] T012 Create JWT authentication middleware
  - Create: `backend/src/api/dependencies.py`
  - Implement: `get_current_user()` dependency
  - Extract and validate JWT from Authorization header
  - **Expected outcome**: `Depends(get_current_user)` works on protected routes
  - **Artifacts**: `backend/src/api/dependencies.py`
  - **Reference**: research.md "Backend Error Handling", spec.md AUTH-005

- [ ] T013 Create authentication API routes
  - Create: `backend/src/api/auth.py`
  - Implement: `POST /auth/signup` endpoint
  - Implement: `POST /auth/signin` endpoint
  - Implement: `GET /auth/me` endpoint
  - **Expected outcome**: Authentication endpoints work per OpenAPI spec
  - **Artifacts**: `backend/src/api/auth.py`
  - **Reference**: contracts/openapi.yaml "Authentication Endpoints", spec.md AUTH-001, AUTH-003

- [ ] T014 Create FastAPI application entry point
  - Create: `backend/src/main.py`
  - Configure: CORS for frontend
  - Include: API routers with `/api/v1` prefix
  - Add: OpenAPI documentation at `/docs`
  - **Expected outcome**: `uvicorn src.main:app --reload` starts server
  - **Artifacts**: `backend/src/main.py`
  - **Reference**: plan.md "Backend Directory Structure"

**Checkpoint**: Authentication infrastructure ready - todos endpoints can now be implemented

---

## Phase 4: Backend Todo API (Foundational - Required for All Todo Stories)

**Purpose**: Todo CRUD endpoints that all todo user stories depend on

- [ ] T015 Create todo Pydantic schemas
  - Create: `backend/src/schemas/todo.py`
  - Implement: `TodoCreate` (title validation 1-200 chars)
  - Implement: `TodoUpdate` (title validation 1-200 chars)
  - Implement: `TodoResponse` (all todo fields)
  - **Expected outcome**: Request/response validation working
  - **Artifacts**: `backend/src/schemas/todo.py`
  - **Reference**: data-model.md "Todo Schemas", spec.md FE-009

- [ ] T016 Create todo service layer
  - Create: `backend/src/services/todo_service.py`
  - Implement: `list_todos()` for user
  - Implement: `create_todo()` with user_id from auth
  - Implement: `update_todo()` with ownership check
  - Implement: `delete_todo()` with ownership check
  - Implement: `toggle_complete()` with ownership check
  - **Expected outcome**: Todo business logic with ownership enforcement
  - **Artifacts**: `backend/src/services/todo_service.py`
  - **Reference**: data-model.md "TodoService", spec.md AUTH-006, API-010

- [ ] T017 Create todo API routes
  - Create: `backend/src/api/todos.py`
  - Implement: `GET /todos` - list all todos for user
  - Implement: `POST /todos` - create new todo
  - Implement: `GET /todos/{id}` - get single todo
  - Implement: `PUT /todos/{id}` - update todo
  - Implement: `DELETE /todos/{id}` - delete todo
  - Implement: `PATCH /todos/{id}/toggle` - toggle completion
  - Add: `Depends(get_current_user)` to all endpoints
  - **Expected outcome**: All todo endpoints work per OpenAPI spec
  - **Artifacts**: `backend/src/api/todos.py`
  - **Reference**: contracts/openapi.yaml "Todo Endpoints", spec.md API-001 through API-007

- [ ] T018 Create backend error handling
  - Create: `backend/src/api/exceptions.py`
  - Implement: HTTPException handlers for 401, 403, 404, 422, 500
  - Add: Consistent error response format
  - **Expected outcome**: User-friendly error messages in API responses
  - **Artifacts**: `backend/src/api/exceptions.py`
  - **Reference**: research.md "Error Handling Strategy", spec.md FE-011

**Checkpoint**: Backend complete - all todo user stories can now be tested via API

---

## Phase 5: User Story 1 - User Registration (Priority: P1) 🎯

**Goal**: Users can create accounts with email/password

**Independent Test**: POST to `/auth/signup` creates user and returns 201

- [ ] T019 [P] Write contract test for signup endpoint
  - Create: `backend/tests/contract/test_auth_signup.py`
  - Test: 201 on valid input
  - Test: 400 on duplicate email
  - Test: 422 on invalid email format
  - Test: 422 on password < 8 characters
  - **Expected outcome**: Tests FAIL (endpoint not implemented yet)
  - **Artifacts**: `backend/tests/contract/test_auth_signup.py`

- [ ] T020 [P] Write contract test for signup response
  - Test: Response includes user id and email (not password_hash)
  - Test: Response includes created_at timestamp
  - **Expected outcome**: Tests FAIL (endpoint not implemented yet)
  - **Artifacts**: `backend/tests/contract/test_auth_signup.py`

- [ ] T021 [US1] Implement UserCreate Pydantic schema
  - Add to: `backend/src/schemas/user.py`
  - Email validation with EmailStr
  - Password validation: min_length=8
  - **Expected outcome**: Email and password validation working
  - **Artifacts**: `backend/src/schemas/user.py`
  - **Reference**: data-model.md "User Schemas", spec.md AUTH-001

- [ ] T022 [US1] Complete signup endpoint in auth.py
  - Update: `backend/src/api/auth.py`
  - Validate: UserCreate schema
  - Check: Email uniqueness
  - Hash: Password with bcrypt
  - Create: User in database
  - Return: 201 with user info (no password_hash)
  - **Expected outcome**: Signup works per acceptance criteria
  - **Artifacts**: `backend/src/api/auth.py`
  - **Reference**: spec.md "User Story 1 - User Registration", AUTH-001

**Checkpoint**: User Registration complete - sign-in can now be tested

---

## Phase 6: User Story 2 - User Sign In (Priority: P1) 🎯

**Goal**: Registered users can authenticate and receive JWT token

**Independent Test**: POST to `/auth/signin` with valid credentials returns 200 with token

- [ ] T023 [P] Write contract test for signin endpoint
  - Create: `backend/tests/contract/test_auth_signin.py`
  - Test: 200 on valid credentials with token
  - Test: 401 on wrong password
  - Test: 401 on non-existent email
  - **Expected outcome**: Tests FAIL (endpoint not implemented yet)
  - **Artifacts**: `backend/tests/contract/test_auth_signin.py`

- [ ] T024 [P] Write contract test for signin response
  - Test: Response includes JWT token
  - Test: Token can be used for authenticated requests
  - **Expected outcome**: Tests FAIL (endpoint not implemented yet)
  - **Artifacts**: `backend/tests/contract/test_auth_signin.py`

- [ ] T025 [US2] Complete signin endpoint in auth.py
  - Update: `backend/src/api/auth.py`
  - Validate: UserSignin schema
  - Lookup: User by email
  - Verify: Password against hash
  - Generate: JWT token
  - Return: 200 with user info and token
  - **Expected outcome**: Signin works per acceptance criteria
  - **Artifacts**: `backend/src/api/auth.py`
  - **Reference**: spec.md "User Story 2 - User Sign In", AUTH-003, AUTH-004

- [ ] T026 [US2] Implement signout endpoint
  - Update: `backend/src/api/auth.py`
  - Implement: `POST /auth/signout`
  - Note: Client discards token; server may invalidate if using session store
  - **Expected outcome**: Signout endpoint exists
  - **Artifacts**: `backend/src/api/auth.py`
  - **Reference**: spec.md AUTH-007

**Checkpoint**: User Sign In complete - todo operations can now be tested

---

## Phase 7: User Story 3 - View Todos (Priority: P1) 🎯

**Goal**: Authenticated users can see their todo list

**Independent Test**: GET to `/todos` with auth returns only user's todos

- [ ] T027 [P] Write contract test for list todos endpoint
  - Create: `backend/tests/contract/test_todos_list.py`
  - Test: 200 returns array of todos
  - Test: Empty array when no todos
  - Test: 401 without authentication
  - Test: User only sees their own todos (isolation test)
  - **Expected outcome**: Tests FAIL (endpoint not implemented yet)
  - **Artifacts**: `backend/tests/contract/test_todos_list.py`

- [ ] T028 [US3] Complete GET /todos endpoint
  - Update: `backend/src/api/todos.py`
  - Extract: user_id from auth dependency
  - Call: todo_service.list_todos(user_id)
  - Return: 200 with array of todos
  - **Expected outcome**: List todos works per acceptance criteria
  - **Artifacts**: `backend/src/api/todos.py`
  - **Reference**: spec.md "User Story 3 - View Todos", API-003

- [ ] T029 [US3] Complete GET /todos/{id} endpoint
  - Update: `backend/src/api/todos.py`
  - Extract: user_id from auth dependency
  - Call: todo_service.get_todo(todo_id, user_id)
  - Return: 200 with todo
  - Return: 404 if not found or not owned
  - **Expected outcome**: Get single todo works per acceptance criteria
  - **Artifacts**: `backend/src/api/todos.py`
  - **Reference**: spec.md API-004, AUTH-006

**Checkpoint**: View Todos complete - create todo can now be tested

---

## Phase 8: User Story 4 - Create Todo (Priority: P1) 🎯

**Goal**: Authenticated users can add new todos

**Independent Test**: POST to `/todos` creates todo and returns 201

- [ ] T030 [P] Write contract test for create todo endpoint
  - Create: `backend/tests/contract/test_todos_create.py`
  - Test: 201 on valid title (1-200 chars)
  - Test: 422 on empty title
  - Test: 422 on title > 200 chars
  - Test: 401 without authentication
  - Test: Created todo has is_complete=false
  - **Expected outcome**: Tests FAIL (endpoint not implemented yet)
  - **Artifacts**: `backend/tests/contract/test_todos_create.py`

- [ ] T031 [US4] Complete POST /todos endpoint
  - Update: `backend/src/api/todos.py`
  - Validate: TodoCreate schema (title 1-200 chars)
  - Extract: user_id from auth dependency
  - Call: todo_service.create_todo(title, user_id)
  - Return: 201 with created todo
  - **Expected outcome**: Create todo works per acceptance criteria
  - **Artifacts**: `backend/src/api/todos.py`
  - **Reference**: spec.md "User Story 4 - Create Todo", API-002, FE-005

**Checkpoint**: Create Todo complete - toggle and edit can now be tested

---

## Phase 9: User Story 7 - Toggle Todo Completion (Priority: P1) 🎯

**Goal**: Authenticated users can mark todos complete/incomplete

**Independent Test**: PATCH to `/todos/{id}/toggle` flips completion status

- [ ] T032 [P] Write contract test for toggle endpoint
  - Create: `backend/tests/contract/test_todos_toggle.py`
  - Test: 200 returns updated todo with flipped is_complete
  - Test: 404 on non-existent todo
  - Test: 403 on another user's todo
  - Test: Toggles from false to true, then true to false
  - **Expected outcome**: Tests FAIL (endpoint not implemented yet)
  - **Artifacts**: `backend/tests/contract/test_todos_toggle.py`

- [ ] T033 [US7] Complete PATCH /todos/{id}/toggle endpoint
  - Update: `backend/src/api/todos.py`
  - Extract: user_id from auth dependency
  - Call: todo_service.toggle_complete(todo_id, user_id)
  - Return: 200 with updated todo
  - **Expected outcome**: Toggle works per acceptance criteria
  - **Artifacts**: `backend/src/api/todos.py`
  - **Reference**: spec.md "User Story 7 - Toggle Todo Completion", API-007, FE-008

**Checkpoint**: Toggle Complete complete - edit and delete can now be tested

---

## Phase 10: User Story 5 - Edit Todo (Priority: P2)

**Goal**: Authenticated users can update todo titles

**Independent Test**: PUT to `/todos/{id}` updates title and returns 200

- [ ] T034 [P] Write contract test for update todo endpoint
  - Create: `backend/tests/contract/test_todos_update.py`
  - Test: 200 returns updated todo
  - Test: 422 on empty title
  - Test: 422 on title > 200 chars
  - Test: 404 on non-existent todo
  - Test: 403 on another user's todo
  - **Expected outcome**: Tests FAIL (endpoint not implemented yet)
  - **Artifacts**: `backend/tests/contract/test_todos_update.py`

- [ ] T035 [US5] Complete PUT /todos/{id} endpoint
  - Update: `backend/src/api/todos.py`
  - Validate: TodoUpdate schema
  - Extract: user_id from auth dependency
  - Call: todo_service.update_todo(todo_id, title, user_id)
  - Return: 200 with updated todo
  - **Expected outcome**: Edit todo works per acceptance criteria
  - **Artifacts**: `backend/src/api/todos.py`
  - **Reference**: spec.md "User Story 5 - Edit Todo", API-005, FE-006

**Checkpoint**: Edit Todo complete

---

## Phase 11: User Story 6 - Delete Todo (Priority: P2)

**Goal**: Authenticated users can remove todos

**Independent Test**: DELETE to `/todos/{id}` returns 204 and todo is gone

- [ ] T036 [P] Write contract test for delete todo endpoint
  - Create: `backend/tests/contract/test_todos_delete.py`
  - Test: 204 on successful delete (no content)
  - Test: 404 on non-existent todo
  - Test: 403 on another user's todo
  - Test: Todo is actually removed from database
  - **Expected outcome**: Tests FAIL (endpoint not implemented yet)
  - **Artifacts**: `backend/tests/contract/test_todos_delete.py`

- [ ] T037 [US6] Complete DELETE /todos/{id} endpoint
  - Update: `backend/src/api/todos.py`
  - Extract: user_id from auth dependency
  - Call: todo_service.delete_todo(todo_id, user_id)
  - Return: 204 No Content
  - **Expected outcome**: Delete todo works per acceptance criteria
  - **Artifacts**: `backend/src/api/todos.py`
  - **Reference**: spec.md "User Story 6 - Delete Todo", API-006, FE-007

**Checkpoint**: Delete Todo complete

---

## Phase 12: User Story 8 - User Sign Out (Priority: P2)

**Goal**: Authenticated users can end their session

**Independent Test**: POST to `/auth/signout` returns 200 and token is invalidated

- [ ] T038 [P] Write contract test for signout endpoint
  - Create: `backend/tests/contract/test_auth_signout.py`
  - Test: 200 on successful signout
  - Test: 401 without authentication
  - **Expected outcome**: Tests FAIL (endpoint not implemented yet)
  - **Artifacts**: `backend/tests/contract/test_auth_signout.py`

- [ ] T039 [US8] Verify signout endpoint
  - Already implemented in T026
  - Add any additional token invalidation logic if needed
  - **Expected outcome**: Signout works per acceptance criteria
  - **Artifacts**: `backend/src/api/auth.py`
  - **Reference**: spec.md "User Story 8 - User Sign Out", AUTH-007

**Checkpoint**: All backend user stories complete

---

## Phase 13: Frontend Setup (Shared Infrastructure)

**Purpose**: Initialize Next.js frontend project

- [ ] T040 Create Next.js project with TypeScript
  - Run: `npx create-next-app@latest frontend --typescript --eslint --app --no-tailwind`
  - Or: Initialize manually with package.json
  - **Expected outcome**: Next.js 14+ project with TypeScript
  - **Artifacts**: `frontend/package.json`, `frontend/tsconfig.json`, `frontend/next.config.js`

- [ ] T041 [P] Install frontend dependencies
  - Install: better-auth, react
  - Install: types for better-auth
  - **Expected outcome**: All frontend dependencies installed
  - **Artifacts**: `frontend/package.json`

- [ ] T042 [P] Configure frontend TypeScript
  - Update: `frontend/tsconfig.json` with strict mode
  - Add: Path aliases for `@/` imports
  - **Expected outcome**: TypeScript strict mode enabled
  - **Artifacts**: `frontend/tsconfig.json`

- [ ] T043 [P] Create frontend environment configuration
  - Create: `frontend/.env.local` with NEXT_PUBLIC_API_URL
  - Create: `frontend/.env.example`
  - **Expected outcome**: Environment variables configured
  - **Artifacts**: `frontend/.env.local`, `frontend/.env.example`

- [ ] T044 Create frontend directory structure
  - Create: `frontend/src/app/(auth)/{signin,signup}/`
  - Create: `frontend/src/app/(dashboard)/todos/`
  - Create: `frontend/src/components/{auth,todos,ui}/`
  - Create: `frontend/src/lib/`
  - Create: `frontend/src/types/`
  - **Expected outcome**: Frontend directory structure matches plan
  - **Artifacts**: Directory structure per plan.md

**Checkpoint**: Frontend setup complete - auth pages can now be implemented

---

## Phase 14: Frontend Authentication Pages

**Purpose**: Sign up and Sign in pages with Better Auth integration

- [ ] T045 Configure Better Auth client
  - Create: `frontend/src/lib/auth.ts`
  - Configure: createAuthClient with backend URL
  - **Expected outcome**: Better Auth client configured
  - **Artifacts**: `frontend/src/lib/auth.ts`
  - **Reference**: research.md "Better Auth Frontend Integration"

- [ ] T046 Create signup page
  - Create: `frontend/src/app/(auth)/signup/page.tsx`
  - Add: Email input with validation
  - Add: Password input (min 8 chars)
  - Add: Confirm password field
  - Add: Submit handler calling authClient.signup
  - Handle: Error display for duplicate email, invalid input
  - Redirect: To `/todos` on success
  - **Expected outcome**: Signup page works per acceptance criteria
  - **Artifacts**: `frontend/src/app/(auth)/signup/page.tsx`
  - **Reference**: spec.md FE-002, "User Story 1" scenarios

- [ ] T047 Create signin page
  - Create: `frontend/src/app/(auth)/signin/page.tsx`
  - Add: Email input with validation
  - Add: Password input
  - Add: Submit handler calling authClient.signin
  - Handle: Error display for invalid credentials
  - Redirect: To `/todos` on success
  - Add: Auto-redirect if already authenticated (check session)
  - **Expected outcome**: Signin page works per acceptance criteria
  - **Artifacts**: `frontend/src/app/(auth)/signin/page.tsx`
  - **Reference**: spec.md FE-003, "User Story 2" scenarios

- [ ] T048 Create auth layout
  - Create: `frontend/src/app/(auth)/layout.tsx`
  - Add: Centered layout for auth pages
  - Add: Link to signin from signup page and vice versa
  - **Expected outcome**: Consistent auth page layout
  - **Artifacts**: `frontend/src/app/(auth)/layout.tsx`

**Checkpoint**: Auth pages complete - todo pages can now be implemented

---

## Phase 15: Frontend API Client

**Purpose**: Typed API client for backend communication

- [ ] T049 Create API client utility
  - Create: `frontend/src/lib/api.ts`
  - Implement: Fetch wrapper with auth token injection
  - Handle: Error parsing from JSON responses
  - **Expected outcome**: Typed API client ready for use
  - **Artifacts**: `frontend/src/lib/api.ts`
  - **Reference**: research.md "API Communication"

- [ ] T050 Create TypeScript type definitions
  - Create: `frontend/src/types/api.ts`
  - Define: Todo, User types matching backend schemas
  - Define: API function signatures
  - **Expected outcome**: TypeScript types for API responses
  - **Artifacts**: `frontend/src/types/api.ts`
  - **Reference**: data-model.md "Pydantic Schemas"

**Checkpoint**: API client ready - todo pages can now be implemented

---

## Phase 16: User Story 3 - Frontend View Todos

**Purpose**: Display todo list for authenticated user

**Independent Test**: Navigate to `/todos` shows todos or empty state

- [ ] T051 Create todo list component
  - Create: `frontend/src/components/todos/TodoList.tsx`
  - Display: List of todos with title, completion checkbox, created date
  - Handle: Empty state with "Add your first todo" message
  - **Expected outcome**: Todo list displays correctly
  - **Artifacts**: `frontend/src/components/todos/TodoList.tsx`
  - **Reference**: spec.md FE-004, "User Story 3" scenarios

- [ ] T052 Create todo list page
  - Create: `frontend/src/app/(dashboard)/todos/page.tsx`
  - Fetch: Todos from API on mount (with auth token)
  - Handle: Loading state
  - Handle: Error state (show message, allow retry)
  - Handle: Unauthenticated (redirect to /signin)
  - Render: TodoList component
  - **Expected outcome**: Todo list page works per acceptance criteria
  - **Artifacts**: `frontend/src/app/(dashboard)/todos/page.tsx`
  - **Reference**: spec.md "User Story 3 - View Todos", FE-004

- [ ] T053 Create dashboard layout
  - Create: `frontend/src/app/(dashboard)/layout.tsx`
  - Add: Header with app title
  - Add: Sign out button
  - Add: Todo list page as child
  - **Expected outcome**: Consistent dashboard layout
  - **Artifacts**: `frontend/src/app/(dashboard)/layout.tsx`

- [ ] T054 Create root page redirect
  - Update: `frontend/src/app/page.tsx`
  - Check: Auth state on load
  - Redirect: To `/todos` if authenticated, `/signin` if not
  - **Expected outcome**: Root page redirects correctly
  - **Artifacts**: `frontend/src/app/page.tsx`
  - **Reference**: spec.md FE-001 (responsive), "User Story 3" scenario 4

**Checkpoint**: View Todos complete - create todo UI can now be added

---

## Phase 17: User Story 4 - Frontend Create Todo

**Purpose**: UI to add new todos

**Independent Test**: Add todo form creates todo and shows in list

- [ ] T055 Create add todo component
  - Create: `frontend/src/components/todos/AddTodo.tsx`
  - Add: Text input for title
  - Add: Submit button
  - Validate: Title not empty, max 200 chars
  - Call: API to create todo
  - Clear: Input on success
  - **Expected outcome**: Add todo form works per acceptance criteria
  - **Artifacts**: `frontend/src/components/todos/AddTodo.tsx`
  - **Reference**: spec.md FE-005, "User Story 4" scenarios

- [ ] T056 Integrate add todo into list page
  - Update: `frontend/src/app/(dashboard)/todos/page.tsx`
  - Add: AddTodo component above list
  - Refresh: Todo list after adding
  - **Expected outcome**: Create todo flow works
  - **Artifacts**: `frontend/src/app/(dashboard)/todos/page.tsx`

**Checkpoint**: Create Todo complete - edit UI can now be added

---

## Phase 18: User Story 7 - Frontend Toggle Completion

**Purpose**: UI to mark todos complete/incomplete

**Independent Test**: Clicking checkbox toggles completion status

- [ ] T057 Update todo item component with toggle
  - Update: `frontend/src/components/todos/TodoList.tsx`
  - Add: Checkbox for each todo
  - Call: API toggle endpoint on change
  - Update: Local state optimistically
  - Handle: Error (revert on failure)
  - **Expected outcome**: Toggle checkbox works per acceptance criteria
  - **Artifacts**: `frontend/src/components/todos/TodoList.tsx`
  - **Reference**: spec.md FE-008, "User Story 7" scenarios

**Checkpoint**: Toggle Complete complete - edit UI can now be added

---

## Phase 19: User Story 5 - Frontend Edit Todo

**Purpose**: UI to edit todo titles

**Independent Test**: Edit button opens form, save updates title

- [ ] T058 Create edit todo component
  - Create: `frontend/src/components/todos/EditTodo.tsx`
  - Add: Edit button/icon on each todo
  - On click: Show inline edit form (or modal)
  - Validate: Title not empty, max 200 chars
  - Call: API update endpoint on save
  - **Expected outcome**: Edit todo form works per acceptance criteria
  - **Artifacts**: `frontend/src/components/todos/EditTodo.tsx`
  - **Reference**: spec.md FE-006, "User Story 5" scenarios

- [ ] T059 Integrate edit into todo item
  - Update: `frontend/src/components/todos/TodoList.tsx`
  - Add: Edit button to each todo item
  - Show: EditTodo component when editing
  - **Expected outcome**: Edit functionality integrated
  - **Artifacts**: `frontend/src/components/todos/TodoList.tsx`

**Checkpoint**: Edit Todo complete - delete UI can now be added

---

## Phase 20: User Story 6 - Frontend Delete Todo

**Purpose**: UI to delete todos with confirmation

**Independent Test**: Delete button removes todo after confirmation

- [ ] T060 Create delete confirmation component
  - Create: `frontend/src/components/todos/DeleteTodo.tsx`
  - Add: Delete button/icon on each todo
  - On click: Show confirmation dialog
  - On confirm: Call API delete endpoint
  - Remove: Todo from list on success
  - **Expected outcome**: Delete with confirmation works per acceptance criteria
  - **Artifacts**: `frontend/src/components/todos/DeleteTodo.tsx`
  - **Reference**: spec.md FE-007, "User Story 6" scenarios

- [ ] T061 Integrate delete into todo item
  - Update: `frontend/src/components/todos/TodoList.tsx`
  - Add: Delete button to each todo item
  - Show: DeleteTodo confirmation when deleting
  - **Expected outcome**: Delete functionality integrated
  - **Artifacts**: `frontend/src/components/todos/TodoList.tsx`

**Checkpoint**: Delete Todo complete

---

## Phase 21: User Story 8 - Frontend Sign Out

**Purpose**: Sign out functionality in frontend

**Independent Test**: Sign out button ends session and redirects

- [ ] T062 Implement sign out button
  - Update: `frontend/src/app/(dashboard)/layout.tsx`
  - Add: Sign out button in header
  - On click: Call authClient.signout()
  - Redirect: To /signin after signout
  - **Expected outcome**: Sign out works per acceptance criteria
  - **Artifacts**: `frontend/src/app/(dashboard)/layout.tsx`
  - **Reference**: spec.md "User Story 8 - User Sign Out"

**Checkpoint**: All frontend user stories complete

---

## Phase 22: Frontend Polish & Edge Cases

**Purpose**: Handle edge cases and improve UX

- [ ] T063 Implement loading states
  - Add: Loading spinners during API calls
  - Add: Disabled state on buttons during submit
  - **Expected outcome**: Users see feedback during operations
  - **Artifacts**: UI components updates

- [ ] T064 Implement error handling UI
  - Update: API client to throw typed errors
  - Add: Toast notifications or inline error messages
  - Handle: Network disconnection with retry option
  - **Expected outcome**: Clear error messages per FE-011
  - **Artifacts**: `frontend/src/lib/api.ts`, component updates
  - **Reference**: spec.md FE-011, "Edge Cases"

- [ ] T065 Implement responsive layout
  - Update: Layouts and components for mobile
  - Test: Works on desktop and mobile browsers
  - **Expected outcome**: Responsive UI per FE-001
  - **Artifacts**: Layout and component CSS updates
  - **Reference**: spec.md FE-001

- [ ] T066 Handle session expiration
  - Update: API client to detect 401 errors
  - On 401: Redirect to /signin with message
  - **Expected outcome**: Graceful handling of expired sessions
  - **Artifacts**: `frontend/src/lib/api.ts`
  - **Reference**: spec.md "Edge Cases" - Session expiration

**Checkpoint**: Frontend polish complete - ready for integration testing

---

## Phase 23: Integration Testing

**Purpose**: Verify full-stack integration works correctly

- [ ] T067 Run backend contract tests
  - Execute: `pytest backend/tests/contract/`
  - Fix: Any failing tests
  - **Expected outcome**: All backend contract tests pass
  - **Artifacts**: Test results

- [ ] T068 Run backend integration tests
  - Execute: `pytest backend/tests/integration/`
  - Test: Full user registration → signin → CRUD flow
  - **Expected outcome**: All integration tests pass
  - **Artifacts**: Test results

- [ ] T069 Test user data isolation
  - Create: Two users
  - Verify: User A cannot see User B's todos
  - Verify: User A cannot edit User B's todos
  - Verify: User A cannot delete User B's todos
  - **Expected outcome**: AUTH-006 verified (users only access own todos)
  - **Artifacts**: Test results, documentation

- [ ] T070 Run frontend E2E tests (if implemented)
  - Execute: Playwright tests
  - Test: Full user journey (signup → create → edit → toggle → delete → signout)
  - **Expected outcome**: All E2E tests pass
  - **Artifacts**: Test results

**Checkpoint**: Integration testing complete - ready for validation

---

## Phase 24: Validation & Polish

**Purpose**: Final validation against success criteria

- [ ] T071 Validate quickstart.md
  - Follow: quickstart.md steps
  - Verify: Can set up and run application
  - Update: Any outdated steps
  - **Expected outcome**: quickstart.md is accurate
  - **Artifacts**: Updated quickstart.md (if needed)

- [ ] T072 Verify all acceptance criteria
  - Check: SC-001 (registration < 2 min)
  - Check: SC-002 (signin + todos < 3 sec)
  - Check: SC-003 (CRUD + toggle works)
  - Check: SC-004 (data isolation verified)
  - Check: SC-005 (responsive UI)
  - Check: SC-006 (usable without assistance)
  - Check: SC-007 (clear error messages)
  - **Expected outcome**: All success criteria met
  - **Artifacts**: Validation notes

- [ ] T073 Verify constitution compliance
  - Re-check: All 6 principles
  - Document: Any deviations or notes
  - **Expected outcome**: Full constitutional compliance
  - **Artifacts**: Compliance notes

- [ ] T074 Final code cleanup
  - Run: ruff format, black on all files
  - Run: mypy for type errors
  - Run: ESLint on frontend
  - **Expected outcome**: All code quality checks pass
  - **Artifacts**: Clean, formatted code

**Checkpoint**: Phase II complete - ready for deployment

---

## Dependencies & Execution Order

### Phase Dependencies

| Phase | Depends On | Blocks |
|-------|-----------|--------|
| Phase 1: Backend Setup | None | Phase 2 |
| Phase 2: Database | Phase 1 | Phases 3-12 |
| Phase 3: Auth Infrastructure | Phase 2 | Phases 4-12 |
| Phase 4: Todo API | Phase 3 | Phases 5-11 |
| Phases 5-11: User Stories | Phase 4 | Phase 12+ |
| Phase 12: Frontend Setup | None | Phase 13 |
| Phases 13-21: Frontend Stories | Phase 12 | Phase 22+ |
| Phase 22: Polish | Phases 5-21 | Phase 23+ |
| Phase 23: Integration | Phases 5-22 | Phase 24 |
| Phase 24: Validation | Phase 23 | Done |

### User Story Order (Per Priority)

1. **User Registration** (P1) - Foundation for all other stories
2. **User Sign In** (P1) - Required before todos
3. **View Todos** (P1) - Core read functionality
4. **Create Todo** (P1) - Core write functionality
5. **Toggle Completion** (P1) - Core interaction
6. **Edit Todo** (P2) - Enhancement
7. **Delete Todo** (P2) - Enhancement
8. **Sign Out** (P2) - Security

### Parallel Opportunities

- T001, T002, T003, T004 can run in parallel
- T006, T007, T009, T010 can run in parallel (different models/repos)
- T011, T012, T013 can run in parallel (auth infrastructure)
- All user story tests (T019-T039) can run in parallel with each other
- Frontend phases can run after backend Phase 4 is complete

---

## Implementation Strategy

### Recommended: Sequential by Priority

1. Complete Phases 1-4 (Backend Foundation)
2. Complete Phases 5-11 (Backend User Stories - P1 first, then P2)
3. Complete Phases 12-21 (Frontend - can overlap with backend testing)
4. Complete Phases 22-24 (Integration & Validation)

### Alternative: Parallel Teams

With multiple developers:
1. Developer A: Completes Phases 1-4 (Backend Foundation)
2. Developer B: Starts Phases 12-13 (Frontend Setup + Auth Pages)
3. Once backend is ready, both work on user stories in priority order

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing (test-first where tests requested)
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence

---

**Tasks Complete** | **Ready for Implementation**
