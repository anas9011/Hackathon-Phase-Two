---
id: 002
title: Phase I Technical Plan Creation
stage: plan
date: 2025-12-29
surface: agent
model: claude-sonnet-4-5
feature: 001-phase1-cli-todo
branch: 001-phase1-cli-todo
user: exact
command: /sp.plan
labels: ["phase1", "planning", "architecture", "clean-architecture", "in-memory", "python"]
links:
  spec: specs/001-phase1-cli-todo/spec.md
  ticket: null
  adr: null
  pr: null
files:
  - specs/001-phase1-cli-todo/plan.md
  - specs/001-phase1-cli-todo/research.md
  - specs/001-phase1-cli-todo/data-model.md
  - specs/001-phase1-cli-todo/quickstart.md
tests:
  - N/A (Planning phase - no tests executed)
---

## Prompt

Create the Phase I technical plan for the Todo in-memory Python console application.

The plan must be derived strictly from the Phase I specification and global constitution.

Include:

- High-level application structure (single Python program)
- In-memory data structures to store tasks
- Task identification strategy (ID generation)
- CLI control flow (menu loop, user input handling)
- Separation of responsibilities (data handling vs CLI)
- Error handling strategy for invalid input and missing tasks

Constraints:

- No databases
- No file storage
- No web frameworks
- No external services
- No future phase concepts

The plan must not introduce new features. It must only describe HOW the approved Phase I requirements will be implemented.

## Response snapshot

Created comprehensive Phase I technical plan with constitutional compliance verification and detailed design decisions:

**Technical Context**:
- Python 3.11+ stdlib only (no external dependencies)
- In-memory dict[int, Task] storage for O(1) access
- Three-layer architecture: models / services / cli
- pytest for testing, Black/Ruff for code quality
- Cross-platform console application

**Constitution Check (6 Principles)**: All PASS
- ✅ Spec-Driven Development: All decisions traceable to spec FR-001 through FR-015
- ✅ Agent Behavior: No features beyond spec (CRUD + mark complete only)
- ✅ Phase Governance: No Phase II+ features (no FastAPI, SQLModel, Neon DB, persistence)
- ✅ Technology Stack: Python 3.11+ per mandate; stdlib only
- ✅ Clean Architecture: Three-layer separation (models/services/cli); business logic independent of presentation
- ✅ Quality Standards: Type hints, error handling, testing strategy all defined

**Phase 0 Research** (5 key decisions documented in research.md):
1. **Data Structure**: dict[int, Task] for O(1) ID-based access (rejected list, OrderedDict, SQLite in-memory)
2. **ID Generation**: Simple integer counter (1, 2, 3...) never reusing deleted IDs (rejected UUID, ID reuse)
3. **Error Handling**: Custom exceptions (TaskNotFoundError, EmptyDescriptionError, InvalidInputError) raised from business logic, caught in CLI (rejected error codes, direct printing)
4. **CLI Pattern**: Menu-driven loop (display → choice → execute → repeat) per FR-001/FR-015 (rejected CLI args, REPL)
5. **Validation**: Two-layer (CLI format validation + TaskManager business rules) for clean separation

**Phase 1 Design**:
- **data-model.md**: Complete Task entity (id, description, completed) and TaskManager service (6 methods: add_task, get_task, get_all_tasks, update_task, delete_task, toggle_complete) with full signatures, validation rules, and exception definitions
- **quickstart.md**: User guide with feature walkthrough, complete workflow example, error messages reference, troubleshooting tips, Phase I limitations explained
- **Project Structure**: src/{models,services,cli,main.py} and tests/{unit,integration}

**Architecture Highlights**:
- Dictionary storage: O(1) operations meet SC-006 (100 tasks, sub-second)
- Sequential ID generation (never reused) meets FR-003 and FR-013
- Exception-based error handling enables clean architecture (business logic doesn't know about presentation)
- Menu-driven loop meets FR-001 (menu interface) and FR-015 (continuous loop)
- Two-layer validation separates format (CLI) from business rules (TaskManager)

**No API Contracts**: Phase I is standalone CLI; no REST/GraphQL. Function signatures in TaskManager serve as "contract" for task breakdown phase.

## Outcome

- ✅ Impact: Complete technical plan ready for task breakdown (/sp.tasks). All design decisions justified with alternatives considered. Constitutional compliance verified at two gates (pre-research, post-design).
- 🧪 Tests: Test strategy defined (pytest, unit tests for TaskManager, integration tests for workflows); actual tests deferred to implementation
- 📁 Files: Created plan.md, research.md, data-model.md, quickstart.md in specs/001-phase1-cli-todo/
- 🔁 Next prompts: Ready for /sp.tasks to generate atomic task breakdown organized by user story priorities (P1-P5)
- 🧠 Reflection: Planning successfully balances Phase I simplicity with clean architecture principles. Three-layer structure enables Phase II evolution (TaskManager storage backend will change from dict to database) without rewriting business logic.

## Evaluation notes (flywheel)

- Failure modes observed: None - all Phase I constraints respected; no Phase II+ feature leakage detected
- Graders run and results (PASS/FAIL): PASS - Constitutional compliance verified against all 6 principles at 2 gates; all design decisions traceable to spec requirements; alternatives documented for each decision
- Prompt variant (if applicable): N/A - Standard planning workflow from approved specification
- Next experiment (smallest change to try): Validate plan effectiveness during /sp.tasks by checking if task generation requires clarifications or if plan provides sufficient detail for atomic task breakdown
