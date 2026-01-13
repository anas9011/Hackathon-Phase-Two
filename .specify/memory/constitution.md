# Evolution of Todo Project Constitution

<!--
Sync Impact Report:
Version change: 1.0.0 → 1.1.0
Principles modified:
  - III. Phase Governance: Updated phase definitions for II and III+
  - IV. Technology Stack Constraints: Added Phase II frontend, Better Auth, updated phase alignments

Templates requiring updates:
  ✅ .specify/templates/plan-template.md - Constitution Check section aligns
  ✅ .specify/templates/spec-template.md - Aligns with functional requirements
  ✅ .specify/templates/tasks-template.md - Aligns with phase structure

Follow-up TODOs: None
-->

## Core Principles

### I. Spec-Driven Development Mandate

**Declaration**: Spec-Driven Development (SDD) is the MANDATORY workflow for all code generation throughout the Evolution of Todo project, spanning Phase I through Phase V.

**Non-Negotiable Rules**:
- NO agent (human or AI) may write, modify, or generate code without approved specifications and task breakdowns
- ALL work MUST follow this strict sequence:
  1. **Constitution** → Establish project-wide governance and principles
  2. **Specs** (spec.md) → Define user requirements and success criteria
  3. **Plan** (plan.md) → Design architecture and technical approach
  4. **Tasks** (tasks.md) → Break down implementation into atomic, testable units
  5. **Implement** → Execute approved tasks ONLY

**Rationale**: SDD ensures consistency, traceability, and prevents scope creep across the multi-phase evolution of the Todo application. It eliminates ad-hoc coding decisions that could compromise the architectural integrity of later phases. All design decisions are documented and reviewable before implementation begins.

---

### II. Agent Behavior Rules

**Declaration**: This project operates under strict agent-based development constraints to maintain specification integrity.

**Non-Negotiable Rules**:
- **No Manual Coding**: Human developers MUST NOT write code directly; all code generation is performed by AI agents following approved specifications
- **No Feature Invention**: Agents MUST NOT introduce features, abstractions, or capabilities beyond what is explicitly defined in approved specs
- **No Specification Deviation**: Agents MUST NOT deviate from approved specifications during implementation; any necessary changes require spec-level amendments
- **Spec-Level Refinement**: All refinements, clarifications, and scope adjustments MUST occur at the specification level (spec.md, plan.md, tasks.md) before implementation, NEVER during code generation

**Rationale**: Human creativity is channeled into specification and design, while AI agents execute those designs with perfect consistency. This separation prevents implementation drift and ensures that all stakeholders review and approve changes at the design level where they are most comprehensible. It maintains a clear audit trail from requirement to implementation.

---

### III. Phase Governance

**Declaration**: The Evolution of Todo project is structured into five distinct phases, each with strict scope boundaries.

**Non-Negotiable Rules**:
- **Phase Scope Boundaries**: Each phase is strictly scoped by its specification; features MUST NOT be implemented before their designated phase
- **No Future-Phase Leakage**: Agents MUST NOT introduce features, infrastructure, or abstractions from future phases into earlier phases, even if "preparing" for later work
- **Specification-Driven Evolution**: Architecture MAY evolve across phases ONLY through updated specifications and plans that are reviewed and approved
- **Phase Completion Gates**: Each phase MUST complete its acceptance criteria before the next phase begins
- **Phase Independence**: Earlier phases MUST remain functional even if later phases are never implemented

**Phase Definitions**:
- **Phase I**: Local single-user in-memory console todo application with basic CRUD operations
- **Phase II**: Full-stack web application with Python REST API, Neon PostgreSQL, Next.js frontend, and Better Auth authentication
- **Phase III+**: Advanced cloud infrastructure, agents, AI features, and orchestration

**Phase-Specific Rules**:
- **Phase I Only**: In-memory storage; no persistence, no authentication, no web frontend
- **Phase II+**: Authentication allowed; web frontend allowed; Neon PostgreSQL database allowed
- **Phase III+**: Advanced cloud infrastructure; AI and agent frameworks allowed

**Rationale**: Strict phase boundaries prevent over-engineering and maintain simplicity. Each phase delivers complete, usable functionality. This approach allows the project to stop at any phase with a working product, ensuring ROI at each milestone. It also enables focused review of phase-specific concerns without being distracted by future requirements. Phase isolation ensures Phase I remains a lightweight CLI while later phases build toward full-stack capabilities.

---

### IV. Technology Stack Constraints

**Declaration**: Technology choices are fixed to ensure consistency, maintainability, and agent familiarity across all phases.

**Mandatory Technologies**:

**Phase I (Console Only)**:
- **Language**: Python 3.11+
- **Storage**: In-memory only (no persistence)
- **Framework**: Standard library or minimal CLI framework

**Backend (Phase II+)**:
- **Language**: Python 3.11+
- **Framework**: FastAPI (Python REST API)
- **ORM**: SQLModel or equivalent
- **Database**: Neon Serverless PostgreSQL
- **Validation**: Pydantic v2
- **Authentication**: Better Auth (signup/signin)

**Frontend (Phase II+)**:
- **Framework**: Next.js (React, TypeScript)
- **Language**: TypeScript
- **UI Library**: React 18+

**Cloud-Native Infrastructure (Phase III+)**:
- **Container Orchestration**: Kubernetes
- **Message Queue**: Kafka
- **Service Mesh/Runtime**: Dapr
- **Containerization**: Docker

**AI Integration (Phase III+)**:
- **AI SDK**: OpenAI Agents SDK
- **Protocol**: Model Context Protocol (MCP)

**Technology Rules by Phase**:
- **Phase I**: No web frontend; no database; no authentication; in-memory only
- **Phase II+**: REST API allowed; PostgreSQL allowed; Next.js frontend allowed; Better Auth allowed
- **Phase III+**: Cloud infrastructure allowed; AI and agent frameworks allowed

**Rationale**: Fixed technology choices eliminate decision paralysis and ensure all agents have consistent context. These technologies are production-proven, well-documented, and compatible with the project's cloud-native and AI-integration goals. The stack is optimized for agent-generated code patterns. Phase-specific rules enforce strict boundaries to prevent premature complexity.

---

### V. Clean Architecture Principles

**Declaration**: All phases MUST adhere to clean architecture principles to ensure maintainability and testability.

**Non-Negotiable Rules**:
- **Separation of Concerns**: Business logic MUST be separated from infrastructure, presentation, and external service concerns
- **Dependency Inversion**: High-level modules MUST NOT depend on low-level modules; both depend on abstractions
- **Single Responsibility**: Each module, class, or function MUST have exactly one reason to change
- **Explicit Boundaries**: Clear boundaries MUST exist between layers (e.g., models, services, controllers, infrastructure)
- **No Framework Lock-In**: Business logic MUST be framework-agnostic; framework code lives at the edges

**Stateless Services** (Phase II+):
- Services MUST be stateless where possible to enable horizontal scaling
- State MUST be externalized to databases, caches, or message queues
- Sessions MUST be stored externally (e.g., Redis, database)

**Rationale**: Clean architecture ensures that phases can evolve without rewriting core business logic. It makes the codebase comprehensible to both humans and agents, reduces coupling, and enables independent testing of business rules. Stateless services are essential for cloud-native deployment in later phases.

---

### VI. Quality and Testing Standards

**Declaration**: Quality is non-negotiable; all code MUST meet defined standards and testing requirements.

**Non-Negotiable Rules**:

**Testing Requirements**:
- **Test Coverage**: All business logic MUST have unit tests; critical paths MUST have integration tests
- **Contract Testing**: All API endpoints MUST have contract tests verifying input/output schemas
- **Test-First When Specified**: If a specification explicitly requests tests, they MUST be written and MUST FAIL before implementation begins (red-green-refactor)
- **Independent User Story Tests**: Each user story MUST be independently testable; tests MUST validate that story's acceptance criteria in isolation

**Code Quality**:
- **Type Safety**: Python code MUST use type hints; TypeScript MUST use strict mode
- **Linting**: All code MUST pass configured linters (Ruff for Python, ESLint for TypeScript)
- **Formatting**: All code MUST pass formatters (Black for Python, Prettier for TypeScript)
- **No Security Vulnerabilities**: Code MUST NOT introduce OWASP Top 10 vulnerabilities (SQL injection, XSS, CSRF, etc.)

**Documentation Requirements**:
- **API Documentation**: All public APIs MUST have OpenAPI/Swagger documentation
- **Function Documentation**: Public functions MUST have docstrings explaining purpose, parameters, and return values
- **Architecture Decisions**: Significant decisions MUST be captured in ADRs (Architecture Decision Records)

**Performance Standards** (Phase IV+):
- **Response Time**: API endpoints MUST respond in <200ms p95
- **Throughput**: System MUST handle 1000 concurrent users minimum
- **Resource Limits**: Services MUST operate within defined memory and CPU budgets

**Rationale**: High quality standards prevent technical debt from accumulating across phases. Clear testing requirements ensure each phase remains maintainable. Contract tests protect API consumers during evolution. Documentation ensures continuity as the project and team scale.

---

## Enforcement and Compliance

### Amendment Procedure

1. **Proposal**: Any stakeholder may propose a constitutional amendment via a pull request to this file
2. **Impact Analysis**: The proposer MUST document:
   - Which principles are affected
   - Which phases require spec/plan updates
   - Which templates need synchronization
   - Migration path for existing work
3. **Review**: All stakeholders MUST review and approve the amendment
4. **Version Bump**: Follow semantic versioning:
   - **MAJOR**: Backward-incompatible changes (e.g., removing a principle, changing mandatory workflow)
   - **MINOR**: New principles or expanded guidance (e.g., adding a new technology constraint)
   - **PATCH**: Clarifications, typos, non-semantic refinements
5. **Synchronization**: ALL dependent templates and documentation MUST be updated before the amendment is merged
6. **Announcement**: Amendment MUST be announced to all stakeholders with migration guidance

### Versioning Policy

- **Current Version**: Tracked in the footer of this document
- **Semantic Versioning**: MAJOR.MINOR.PATCH format
- **Change Log**: Maintained in Sync Impact Report comment at top of file

### Compliance Review

- **Gate**: Every `/sp.plan` execution MUST include a "Constitution Check" section verifying compliance with ALL principles
- **Audit**: Each phase completion MUST include a constitution compliance audit
- **Violations**: Any constitutional violation discovered MUST be resolved at the spec level before implementation proceeds
- **Justification**: If a principle violation is unavoidable, it MUST be:
  1. Documented in the plan.md "Complexity Tracking" section
  2. Justified with clear reasoning
  3. Approved by all stakeholders
  4. Tracked for potential refactoring in a future phase

### Principle Hierarchy

1. **Spec-Driven Development Mandate** (Principle I) supersedes all others; no exceptions
2. **Agent Behavior Rules** (Principle II) enforce Principle I
3. **Phase Governance** (Principle III) protects long-term architectural integrity
4. **Technology Stack Constraints** (Principle IV) support consistency and agent effectiveness
5. **Clean Architecture Principles** (Principle V) ensure maintainability and testability
6. **Quality and Testing Standards** (Principle VI) protect against regressions and technical debt

When principles conflict, higher-ranked principles take precedence.

---

## Governance

This Constitution supersedes all other practices, preferences, and ad-hoc decisions. It is the supreme governing document for the Evolution of Todo project across all five phases.

**Authority**: This Constitution has binding authority over:
- All AI agents executing specifications
- All human stakeholders creating specifications
- All phases from Phase I through Phase V
- All code, documentation, and infrastructure

**Verification**: Every pull request and code review MUST verify constitutional compliance. Reviewers MUST check:
- Spec-Driven Development process was followed
- No agent behavior violations occurred
- Phase boundaries were respected
- Technology constraints were adhered to
- Clean architecture principles were maintained
- Quality and testing standards were met

**Complexity Justification**: Any architectural complexity not required by the current phase specification MUST be explicitly justified in the plan.md file's "Complexity Tracking" section and approved by stakeholders.

**Runtime Guidance**: Agents executing tasks should reference `CLAUDE.md` for operational details, but the Constitution takes precedence in case of any conflict.

**Immutability Across Phases**: This Constitution remains stable across all five phases. Phase-specific requirements are captured in phase-specific specifications, NOT by amending this Constitution.

---

**Version**: 1.1.0 | **Ratified**: 2025-12-29 | **Last Amended**: 2025-12-31
