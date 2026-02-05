---
id: 2
title: Establish Project Constitution
date: 2026-01-23
surface: agent
model: claude-sonnet-4.5-20250929
feature: none
branch: master
user: user
command: /sp.constitution
labels: ["constitution", "governance", "project-principles", "security", "development-workflow"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
- - .specify/memory/constitution.md
tests:
- - None
---

## Prompt

/sp.constitution

Project: Todo Full-Stack Web Application (Multi-User, Authenticated, Persistent)

Objective:
Transform a basic console-based todo application into a modern, secure, multi-user full-stack web application using a spec-driven, agentic development workflow with no manual coding.

Core principles:
- Spec-driven development (spec → plan → tasks → implementation)
- Deterministic and reproducible builds
- Security-first design (authentication, authorization, isolation)
- Clear API contracts and data ownership guarantees
- End-to-end consistency across frontend, backend, and database

Key standards:
- All functionality must be derived strictly from written specifications
- No manual coding; all implementation generated via Claude Code
- REST APIs must follow predictable, resource-oriented design
- All data access must enforce per-user ownership
- Authentication must be stateless and token-based (JWT)
- Backend must never trust frontend-provided user identifiers
- Environment-based configuration for all secrets and credentials

Architecture requirements:
- Frontend: Next.js 16+ using App Router
- Backend: Python FastAPI
- ORM: SQLModel
- Database: Neon Serverless PostgreSQL
- Authentication: Better Auth with JWT tokens
- Communication: JSON over HTTPS using RESTful endpoints

Security constraints:
- All API endpoints require a valid JWT after authentication is enabled
- JWT must be verified on every request using a shared secret
- Requests without valid tokens must return 401 Unauthorized
- Users must only be able to access and modify their own tasks
- Task ownership must be enforced at the database query level
- No shared database sessions between frontend and backend

Data integrity standards:
- Persistent storage for all tasks
- Each task must be linked to a single authenticated user
- CRUD operations must validate task existence and ownership
- Consistent error handling and status codes across all endpoints

Frontend standards:
- Responsive UI supporting desktop and mobile
- Auth-aware routing (protected and public routes)
- API client must automatically attach JWT to requests
- UI must accurately reflect backend state
- Unauthorized users must be redirected to authentication flows

Development workflow constraints:
- Follow Agentic Dev Stack methodology
- Each specification must be independently reviewable
- Plans and tasks must map directly back to specs
- No undocumented behavior or hidden logic
- Iterative refinement must preserve spec alignment

Testing & validation:
- Manual review of generated code against specifications
- API behavior must match documented endpoints
- Authentication and authorization flows must be verifiable
- Data isolation must be demonstrable with multiple users
- No runtime secrets committed to code

Success criteria:
- All required API endpoints implemented and functional
- Multi-user authentication works end-to-end
- Each user can only see and manage their own tasks
- Frontend, backend, and database are fully integrated
- Application demonstrates spec-driven, agentic deve

## Response snapshot

Successfully created the Todo Full-Stack Web Application Constitution with:

1. **Core Principles (6)**:
   - I. Spec-Driven Development
   - II. Security-First Design
   - III. Clear API Contracts and Data Ownership
   - IV. End-to-End Consistency
   - V. Environment-Based Configuration
   - VI. Quality and Testing Standards

2. **Technology Stack Requirements**:
   - Frontend: Next.js 16+ with App Router
   - Backend: Python FastAPI
   - ORM: SQLModel
   - Database: Neon Serverless PostgreSQL
   - Authentication: Better Auth with JWT tokens
   - Development Tools: Claude Code + Spec-Kit Plus

3. **Security Requirements**:
   - HTTPS for all communications
   - JWT token-based authentication
   - Environment variables for secrets
   - Strong password hashing
   - Per-user data isolation
   - Proper error handling

4. **Development Workflow Constraints**:
   - Agentic Dev Stack methodology
   - Spec traceability
   - No undocumented behavior
   - Agent specialization

5. **Governance**:
   - Version 1.0.0 ratified and amended on 2026-01-23
   - Amendment procedure defined
   - Complexity justification requirements

The constitution establishes a comprehensive governance framework for the project with clear principles, technology constraints, security requirements, and development workflow guidelines.

## Outcome

- ✅ Impact: Established foundational governance and principles for the Todo Full-Stack Web Application
- 🧪 Tests: No automated tests required for constitution establishment
- 📁 Files: Created .specify/memory/constitution.md with complete project constitution
- 🔁 Next prompts: Ready to create feature specifications following constitution principles
- 🧠 Reflection: Constitution provides clear guidance for spec-driven development, security-first design, and agent-based implementation

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A (governance task)
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Create first feature specification following the established constitution principles