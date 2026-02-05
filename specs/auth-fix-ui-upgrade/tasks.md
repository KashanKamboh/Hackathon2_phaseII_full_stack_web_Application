# Tasks: Auth Fix & UI Upgrade

## Feature Overview
This feature addresses critical authentication issues in the Next.js Todo application while simultaneously upgrading the UI/UX with a modern dark purple and pink theme. The primary goals are to fix broken login/signup functionality, resolve hydration errors, and enhance the overall user experience.

## Implementation Strategy
- **MVP First**: Complete authentication fixes before UI enhancements
- **Incremental Delivery**: Each user story delivers a complete, testable increment
- **Parallel Execution**: Independent tasks can be executed in parallel (marked [P])
- **Independent Testing**: Each user story has its own test criteria

## Phase 1: Setup & Environment
- [ ] T001 Set up project environment with Next.js 16+ and FastAPI
- [ ] T002 Configure environment variables for JWT and database (backend/.env, frontend/.env.local)
- [ ] T003 Install required dependencies for auth and UI components

## Phase 2: Foundational Components
- [x] T004 [P] Create User entity model with proper fields and validation (backend/src/models/user_model.py)
- [x] T005 [P] Implement password hashing service using bcrypt (backend/src/services/auth_service.py)
- [x] T006 [P] Create JWT authentication utilities (backend/src/auth/jwt_auth.py)
- [x] T007 [P] Set up database connection and initialization (backend/src/database/database.py)
- [x] T008 [P] Create authentication API routes (backend/src/api/auth_endpoints.py)
- [x] T009 [P] Create auth client for frontend (frontend/lib/auth-client.ts)
- [x] T010 [P] Set up authentication context/provider (frontend/providers/AuthProvider.tsx)

## Phase 3: [US1] New User Registration
**Goal**: Enable new users to register and create accounts

**Independent Test Criteria**:
- New users can visit sign up page and create accounts
- Registration form accepts email and password
- Successful registration returns JWT token
- User data is properly hashed and stored in database

**Tasks**:
- [ ] T011 [P] [US1] Create signup page with form fields (frontend/app/signup/page.tsx)
- [ ] T012 [P] [US1] Implement signup form UI with dark purple/pink theme (frontend/components/auth/SignupForm.tsx)
- [ ] T013 [US1] Fix backend register endpoint with proper validation (backend/src/api/auth_endpoints.py)
- [ ] T014 [US1] Verify password hashing in registration flow (backend/src/services/auth_service.py)
- [ ] T015 [US1] Update auth client to handle signup responses properly (frontend/lib/auth-client.ts)
- [ ] T016 [US1] Handle signup errors and success states in UI (frontend/components/auth/SignupForm.tsx)
- [ ] T017 [US1] Test complete registration flow with valid credentials

## Phase 4: [US2] Existing User Login
**Goal**: Enable existing users to authenticate and access their accounts

**Independent Test Criteria**:
- Existing users can visit login page and authenticate
- Login form validates credentials against database
- Successful login returns JWT token
- Auth state is properly initialized in the application

**Tasks**:
- [ ] T018 [P] [US2] Create login page with form fields (frontend/app/login/page.tsx)
- [ ] T019 [P] [US2] Implement login form UI with dark purple/pink theme (frontend/components/auth/LoginForm.tsx)
- [ ] T020 [US2] Fix backend login endpoint with proper credential validation (backend/src/api/auth_endpoints.py)
- [ ] T021 [US2] Verify JWT token generation in login flow (backend/src/auth/jwt_auth.py)
- [ ] T022 [US2] Update auth client to handle login responses properly (frontend/lib/auth-client.ts)
- [ ] T023 [US2] Implement token storage and auth state initialization (frontend/providers/AuthProvider.tsx)
- [ ] T024 [US2] Handle login errors and success states in UI (frontend/components/auth/LoginForm.tsx)
- [ ] T025 [US2] Test complete login flow with valid credentials

## Phase 5: [US3] Hydration Error Resolution
**Goal**: Eliminate SSR/client rendering mismatches that cause hydration errors

**Independent Test Criteria**:
- No hydration errors appear in browser console
- Auth-dependent components render consistently between server and client
- User authentication state is properly synchronized

**Tasks**:
- [ ] T026 [P] [US3] Identify components causing hydration errors via console inspection
- [ ] T027 [US3] Implement conditional rendering for auth-dependent components (frontend/components/auth/ProtectedRoute.tsx)
- [ ] T028 [US3] Add "use client" directive to auth-sensitive components (frontend/app/dashboard/page.tsx)
- [ ] T029 [US3] Update AuthProvider to handle SSR/client state differences (frontend/providers/AuthProvider.tsx)
- [ ] T030 [US3] Test hydration error resolution across all pages
- [ ] T031 [US3] Verify no hydration errors appear in browser console

## Phase 6: [US4] Homepage Experience Enhancement
**Goal**: Create engaging homepage with hero section and navigation

**Independent Test Criteria**:
- Homepage displays large hero heading with hover effects
- Prominent CTA buttons: "Get Started" and "Sign In"
- Navigation bar includes "Sign In" and "Sign Up" links
- Dark purple and pink theme applied consistently

**Tasks**:
- [x] T032 [P] [US4] Create homepage layout with hero section (frontend/app/page.tsx)
- [x] T033 [P] [US4] Implement large hero heading with hover effects (frontend/app/page.tsx)
- [x] T034 [P] [US4] Add CTA buttons: "Get Started" and "Sign In" (frontend/app/page.tsx)
- [x] T035 [P] [US4] Create navigation bar with Sign In/Sign Up links (frontend/app/page.tsx)
- [x] T036 [US4] Apply dark purple and pink theme consistently (frontend/app/page.tsx)
- [x] T037 [US4] Add hover effects and transitions to all buttons (frontend/app/page.tsx)
- [x] T038 [US4] Test homepage experience across different screen sizes

## Phase 7: [US5] Auth Pages UI Consistency
**Goal**: Ensure all authentication pages follow consistent dark purple and pink theme

**Independent Test Criteria**:
- All auth pages (login, signup) follow consistent design
- Loading and error states are properly implemented
- Hover effects and transitions work consistently

**Tasks**:
- [ ] T039 [P] [US5] Apply dark purple and pink theme to login page (frontend/app/login/page.tsx)
- [ ] T040 [P] [US5] Apply dark purple and pink theme to signup page (frontend/app/signup/page.tsx)
- [ ] T041 [US5] Implement loading states for auth forms (frontend/components/auth/LoadingSpinner.tsx)
- [ ] T042 [US5] Implement error states for auth forms (frontend/components/auth/ErrorDisplay.tsx)
- [ ] T043 [US5] Add hover effects and transitions to auth page elements (frontend/components/auth/*)
- [ ] T044 [US5] Test auth page consistency across different browsers

## Phase 8: [US6] Auth State Persistence
**Goal**: Ensure authentication state persists across page navigations and browser refreshes

**Independent Test Criteria**:
- Auth state remains after page refresh
- User stays logged in during navigation
- JWT tokens are properly stored and validated

**Tasks**:
- [ ] T045 [P] [US6] Implement secure JWT token storage in localStorage (frontend/hooks/useAuth.ts)
- [ ] T046 [US6] Add token validation on page load (frontend/providers/AuthProvider.tsx)
- [ ] T047 [US6] Handle token expiration and refresh (frontend/lib/auth-client.ts)
- [ ] T048 [US6] Test auth persistence across page refreshes
- [ ] T049 [US6] Test auth persistence across navigation
- [ ] T050 [US6] Verify token security and cleanup on logout

## Phase 9: Polish & Cross-Cutting Concerns
- [ ] T051 [P] Update API error handling to follow consistent patterns (backend/src/api/auth_endpoints.py)
- [ ] T052 [P] Add proper loading states throughout the application (frontend/components/ui/LoadingSpinner.tsx)
- [ ] T053 [P] Implement error boundary for graceful error handling (frontend/components/ErrorBoundary.tsx)
- [ ] T054 [P] Add proper meta tags and SEO for auth pages (frontend/app/login/layout.tsx)
- [ ] T055 [P] Optimize performance of auth components
- [ ] T056 [P] Conduct final testing of all authentication flows
- [ ] T057 [P] Verify all success criteria from specification are met

## Dependencies
- **US2 (Login)** depends on US1 (Registration) - Need registered users to log in
- **US3 (Hydration)** should be completed early as it affects all auth-dependent components
- **US6 (Auth Persistence)** depends on US1 and US2 (basic auth functionality)

## Parallel Execution Opportunities
- UI components can be developed in parallel with backend APIs ([P] marked tasks)
- Different user stories can be worked on independently after foundational components are complete
- Styling tasks can be parallelized across different pages

## MVP Scope
- US1: New User Registration (T011-T017)
- US2: Existing User Login (T018-T025)
- US3: Hydration Error Resolution (T026-T031)
- These deliver a complete authentication system that can be tested independently