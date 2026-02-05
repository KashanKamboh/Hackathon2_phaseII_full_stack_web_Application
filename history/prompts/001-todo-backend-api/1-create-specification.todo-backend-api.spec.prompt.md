---
id: 1
title: Create Specification for Todo App Backend API
stage: spec
date: 2026-01-30
surface: agent
model: Claude Sonnet 4.5
feature: todo-backend-api
branch: 001-todo-backend-api
user: user
command: /sp.specify
labels: [specification, backend, api, jwt, authentication]
links:
  spec: ../specs/001-todo-backend-api/spec.md
  ticket: null
  adr: null
  pr: null
files:
 - specs/001-todo-backend-api/spec.md
 - specs/001-todo-backend-api/checklists/requirements.md
tests:
 - specs/001-todo-backend-api/checklists/requirements.md
---

## Prompt

/sp.specify Todo App – Backend API & Data Layer

Target audience:
- Claude Code (agentic code generator)
- Hackathon reviewers

Focus:
- Secure REST API for user-scoped task management
- FastAPI + SQLModel + Neon PostgreSQL
- JWT-based request authentication

Success criteria:
- All task CRUD + completion endpoints implemented
- Every request requires valid JWT
- User identity derived from JWT, not client input
- Users can only access their own tasks
- Correct HTTP status codes returned

Constraints:
- Backend: Python FastAPI
- ORM: SQLModel
- Database: Neon Serverless PostgreSQL
- Auth: JWT verification via shared secret
- Stateless backend
- No manual coding

Required endpoints:
- GET    /api/{user_id}/tasks
- POST   /api/{user_id}/tasks
- GET    /api/{user_id}/tasks/{id}
- PUT    /api/{user_id}/tasks/{id}
- DELETE /api/{user_id}/tasks/{id}
- PATCH  /api/{user_id}/tasks/{id}/complete

Behavior:
- JWT read from Authorization: Bearer <token>
- Token verified on every request
- Queries filtered by authentica

## Response snapshot

Created comprehensive specification for the Todo App Backend API & Data Layer feature, including user scenarios, functional requirements, success criteria, and validation checklist.

## Outcome

- ✅ Impact: Complete specification created with all required sections
- 🧪 Tests: Created validation checklist to ensure spec quality
- 📁 Files: Created spec.md and requirements checklist
- 🔁 Next prompts: Ready for planning phase (/sp.plan)
- 🧠 Reflection: Specification follows template structure and addresses all key aspects of the feature

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): PASS - all specification sections completed properly
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Proceed to planning phase