# Todo Full-Stack Web Application Constitution

<!-- Sync Impact Report
Version change: 1.0.0 (initial constitution)
- Added 6 core principles based on project requirements
- Added Technology Stack section
- Added Security Requirements section
- Added Development Workflow section
- Templates requiring updates: ✅ plan-template.md, ✅ spec-template.md
- Follow-up TODOs: None
-->

## Core Principles

### I. Spec-Driven Development
All functionality must be derived strictly from written specifications following the Agentic Dev Stack workflow: Write spec → Generate plan → Break into tasks → Implement via Claude Code. No manual coding is allowed. This ensures deterministic and reproducible builds with clear traceability from requirements to implementation.

### II. Security-First Design
Authentication must be stateless and token-based using JWT. All API endpoints require valid JWT authentication after authentication is enabled. Users must only be able to access and modify their own tasks, with task ownership enforced at the database query level. Backend must never trust frontend-provided user identifiers.

### III. Clear API Contracts and Data Ownership
REST APIs must follow predictable, resource-oriented design with clear contracts. All data access must enforce per-user ownership guarantees. API behavior must match documented endpoints with consistent error handling and status codes across all endpoints.

### IV. End-to-End Consistency
Maintain consistency across frontend, backend, and database layers. Frontend must accurately reflect backend state, and unauthorized users must be properly redirected to authentication flows. Communication must use JSON over HTTPS following RESTful principles.

### V. Environment-Based Configuration
All secrets and credentials must be stored in environment variables. Use environment-based configuration for different deployment scenarios (development, staging, production). No runtime secrets should be committed to code.

### VI. Quality and Testing Standards
Follow rigorous testing practices including manual review of generated code against specifications. Authentication and authorization flows must be verifiable. Data isolation must be demonstrable with multiple users. All changes must be small, testable, and reference existing code precisely.

## Technology Stack Requirements

**Frontend**: Next.js 16+ using App Router for responsive UI supporting desktop and mobile devices.

**Backend**: Python FastAPI for RESTful API endpoints with proper request validation and error handling.

**ORM**: SQLModel for database operations and query optimization.

**Database**: Neon Serverless PostgreSQL for persistent storage with proper schema design and transaction management.

**Authentication**: Better Auth with JWT tokens for user signup/signin, session management, and bearer token authentication.

**Development Tools**: Claude Code + Spec-Kit Plus for spec-driven development workflow.

## Security Requirements

- Use HTTPS for all communications with proper CORS configuration
- Implement JWT token-based authentication with signature verification on every request
- Store secrets in environment variables, never in code
- Use strong password hashing (bcrypt/Argon2) for user credentials
- Implement token expiration and refresh mechanisms
- Validate all user inputs and use rate limiting on authentication endpoints
- Enforce per-user data isolation at the database query level
- Return 401 Unauthorized for requests without valid tokens

## Development Workflow Constraints

- Follow Agentic Dev Stack methodology strictly
- Each specification must be independently reviewable and traceable
- Plans and tasks must map directly back to specs without gaps
- No undocumented behavior or hidden logic allowed
- Iterative refinement must preserve spec alignment
- Use specialized agents for different layers (Auth Agent, Frontend Agent, Database Agent, Backend Agent)

## Governance

This constitution supersedes all other development practices and guidelines. All PRs, code reviews, and implementation work must verify compliance with these principles.

**Amendment Procedure**: Changes require documentation of rationale, approval from project architect, and migration plan for existing implementations.

**Complexity Justification**: Any violations of simplicity principles must be explicitly documented with justification showing why simpler alternatives were insufficient.

**Version**: 1.0.0 | **Ratified**: 2026-01-23 | **Last Amended**: 2026-01-23