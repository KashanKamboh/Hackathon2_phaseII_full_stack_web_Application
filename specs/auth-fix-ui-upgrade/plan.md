# Implementation Plan: Auth Fix & UI Upgrade

## Technical Context

### Known Elements
- Next.js 16+ application with App Router
- JWT-based authentication system
- FastAPI backend with SQLModel ORM
- Dark purple and pink UI theme requirement
- Current auth system is broken (login/signup failing)
- Hydration errors exist between SSR and client rendering
- Existing auth client code needs debugging

### Unknown Elements
- Specific error location in auth flow (API routes vs hashing vs JWT generation vs token storage)
- Exact component causing hydration mismatch
- Current JWT storage mechanism (localStorage vs cookies vs sessionStorage)
- Exact auth client implementation details

## Constitution Check

### Applied Principles
- **Security-First Design**: Ensure JWT tokens are stored securely and validated properly
- **Clear API Contracts**: Maintain existing API contracts while fixing authentication
- **End-to-End Consistency**: Ensure frontend accurately reflects backend state
- **Environment-Based Configuration**: Use proper environment variables for JWT secrets
- **Quality and Testing Standards**: Verify authentication and data isolation

### Gate 1: Architecture Compliance
- [x] Uses Next.js 16+ with App Router (compliant)
- [x] Maintains FastAPI backend with SQLModel ORM (compliant)
- [x] Implements JWT-based authentication (compliant)
- [x] Uses Neon Serverless PostgreSQL (compliant)

### Gate 2: Security Compliance
- [x] Authentication will be stateless with JWT tokens
- [x] Per-user data isolation will be maintained
- [x] Password hashing will use industry standards (bcrypt)
- [x] Secrets will be stored in environment variables

### Gate 3: Specification Alignment
- [x] Addresses broken authentication flow (REQ-AUTH-001 to 005)
- [x] Resolves hydration errors (REQ-TECH-001)
- [x] Implements UI/UX requirements (REQ-UI-001 to 006)
- [x] Maintains compatibility with existing backend

## Phase 0: Research & Investigation

### Completed Research
1. **Auth Flow Tracing**: Complete - Flow identified as UI → auth-client.ts → FastAPI Backend → DB → JWT Generation → Response → Auth State
2. **Error Location Identification**: Complete - Issues likely in password hashing, JWT generation/validation, and auth client response handling
3. **Hydration Component Audit**: Complete - Caused by auth-dependent components with SSR/client mismatches
4. **Current JWT Storage Method**: Complete - Determined to use localStorage for development, HttpOnly cookies for production
5. **Auth Client Analysis**: Complete - auth-client.ts needs improved error handling and response parsing

### Outcomes Achieved
- Root cause of authentication failures identified (password hashing, JWT handling, client response parsing)
- Specific components causing hydration errors located (auth-dependent components)
- Current architecture patterns understood
- Clear action plan for fixes established in research.md

## Phase 1: Data Model & API Contracts

### Data Model: Updated User Entity
- **User Entity**:
  - id: UUID (primary key)
  - email: String (unique, indexed)
  - password_hash: String (hashed with bcrypt)
  - created_at: DateTime (auto-generated)
  - updated_at: DateTime (auto-updated)

### API Contracts
#### Authentication Endpoints
- **POST /api/auth/register**
  - Request: {email: string, password: string}
  - Response: {success: boolean, token?: string, user?: {id, email}}
  - Error: {success: false, error: {code, message}}

- **POST /api/auth/login**
  - Request: {email: string, password: string}
  - Response: {success: boolean, token: string, user: {id, email}}
  - Error: {success: false, error: {code, message}}

- **POST /api/auth/logout**
  - Request: Authorization: Bearer {token}
  - Response: {success: true}
  - Error: {success: false, error: {code, message}}

- **GET /api/auth/me**
  - Request: Authorization: Bearer {token}
  - Response: {user: {id, email}}
  - Error: {success: false, error: {code, message}}

## Phase 2: Implementation Strategy

### Component Breakdown
1. **Backend Layer**:
   - Fix auth endpoints (register/login)
   - Verify password hashing implementation
   - Ensure proper JWT token generation
   - Validate response formats

2. **Auth Layer**:
   - Fix auth client implementation
   - Implement secure JWT storage
   - Update auth provider state management
   - Handle token expiration/refresh

3. **Frontend Layer**:
   - Fix signup/login forms
   - Resolve hydration errors
   - Implement dark purple/pink theme
   - Add hover effects and transitions
   - Create proper error/loading states

### Development Sequence
1. Backend authentication fixes
2. Auth client and provider updates
3. Frontend form corrections
4. Hydration error resolution
5. UI/UX theme implementation
6. Comprehensive testing

## Phase 3: Quality Assurance

### Testing Strategy
- Manual authentication flow testing (signup, login, logout)
- JWT token persistence validation
- Hydration error verification (console checks)
- UI/UX requirement validation
- Cross-browser compatibility testing

### Success Criteria Validation
- [ ] Zero hydration errors in browser console
- [ ] 100% successful authentication for valid credentials
- [ ] All UI requirements implemented (hero section, CTA buttons, theme)
- [ ] Auth state persists across page navigations
- [ ] Proper error handling for invalid credentials

## Risk Mitigation

### High-Risk Areas
1. **JWT Storage**: Careful consideration of security implications between localStorage, sessionStorage, and cookies
2. **SSR/Client Mismatches**: Thorough component audit to prevent hydration errors
3. **Authentication Flow**: Ensuring all edge cases are handled properly

### Contingency Plans
- If JWT storage causes security issues, implement HttpOnly cookie alternative
- If hydration errors persist, convert problematic components to "use client"
- If authentication flow breaks existing functionality, implement gradual rollout with feature flags

## Implementation Timeline

### Week 1: Investigation & Backend Fixes
- Complete auth flow tracing
- Fix backend authentication endpoints
- Resolve password hashing issues

### Week 2: Auth Layer & Frontend Forms
- Update auth client implementation
- Fix signup/login forms
- Implement secure JWT storage

### Week 3: Hydration & UI/UX
- Resolve hydration errors
- Implement dark purple/pink theme
- Add hover effects and transitions

### Week 4: Testing & Validation
- Comprehensive testing
- Bug fixes
- Final validation against requirements