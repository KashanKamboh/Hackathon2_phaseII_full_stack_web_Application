# Data Model: Frontend Integration & User Experience for Multi-User Todo Web Application

## Key Entities

### User Session
Represents the authenticated state of a user in the frontend application.

**Fields**:
- `userId` (string): Unique identifier for the authenticated user
- `token` (string): JWT token for API authentication (held in memory)
- `expiresAt` (Date): Expiration timestamp for the token
- `themePreference` (ThemeType): Current theme setting ('light'|'dark')
- `isLoggedIn` (boolean): Current authentication status

**Validation Rules**:
- `userId` must be non-empty string
- `token` must be valid JWT format
- `expiresAt` must be in the future when session is valid
- `themePreference` must be either 'light' or 'dark'

**State Transitions**:
- `logged-out` → `logging-in` → `logged-in` → `expired` → `logged-out`

### Task
Represents a user's individual todo item, matching the backend data model.

**Fields**:
- `id` (number): Unique identifier for the task
- `title` (string): Task title (required, 1-255 characters)
- `description` (string | null): Optional task description
- `completed` (boolean): Completion status (default: false)
- `userId` (string): Owner of the task (matches session userId)
- `createdAt` (Date): Creation timestamp
- `updatedAt` (Date): Last modification timestamp

**Validation Rules**:
- `title` must be 1-255 characters
- `userId` must match the authenticated user's ID
- `completed` defaults to false
- `createdAt` is set on creation
- `updatedAt` is updated on any modification

**State Transitions**:
- `created` → `in-progress` → `completed` | `active` → `deleted`

### Theme Settings
Represents user preference for visual appearance and theme persistence.

**Fields**:
- `mode` (ThemeType): Current theme mode ('light'|'dark'|'system')
- `lastUpdated` (Date): Timestamp of last theme change
- `systemPreference` (ThemeType): OS-level theme preference
- `animationEnabled` (boolean): Whether to show theme transition animations

**Validation Rules**:
- `mode` must be one of 'light', 'dark', or 'system'
- `systemPreference` is read-only from browser
- `animationEnabled` defaults to true

**State Transitions**:
- `system-default` → `user-preference-light` | `user-preference-dark`

## Relationships

### User Session ↔ Task
- One-to-many relationship: One user session can access many tasks
- Enforced by `userId` field in Task entity
- Frontend filters tasks by session's `userId`
- Prevents cross-user data access

### User Session ↔ Theme Settings
- One-to-one relationship: One user session has one theme configuration
- Stored in React Context for global access
- Persisted in browser storage for continuity

## Frontend-Specific Models

### API Response Wrapper
Standardized format for all API responses from the backend.

**Fields**:
- `success` (boolean): Indicates operation success
- `data` (any | null): Response data payload
- `message` (string | null): Optional status message
- `error` (APIError | null): Error details if success is false

### API Error
Structured error information for failed API operations.

**Fields**:
- `code` (string): Error code identifier
- `message` (string): Human-readable error message
- `details` (object | null): Additional error context

### Loading State
Represents the loading status of async operations.

**Fields**:
- `isLoading` (boolean): Operation in progress indicator
- `isSuccess` (boolean): Operation completed successfully
- `isError` (boolean): Operation failed
- `data` (any | null): Cached result data
- `error` (string | null): Error message if failed

## Type Definitions (TypeScript)

```typescript
export type ThemeType = 'light' | 'dark' | 'system';

export interface UserSession {
  userId: string;
  token: string;
  expiresAt: Date;
  themePreference: ThemeType;
  isLoggedIn: boolean;
}

export interface Task {
  id: number;
  title: string;
  description: string | null;
  completed: boolean;
  userId: string;
  createdAt: Date;
  updatedAt: Date;
}

export interface ThemeSettings {
  mode: ThemeType;
  lastUpdated: Date;
  systemPreference: ThemeType;
  animationEnabled: boolean;
}

export interface APIResponse<T = any> {
  success: boolean;
  data?: T | null;
  message?: string | null;
  error?: APIError | null;
}

export interface APIError {
  code: string;
  message: string;
  details?: Record<string, any>;
}

export interface LoadingState<T = any> {
  isLoading: boolean;
  isSuccess: boolean;
  isError: boolean;
  data?: T | null;
  error?: string | null;
}
```

## Validation Summary

All entities must pass validation before being accepted by the frontend application:
- Format validation (string lengths, data types)
- Cross-reference validation (userId matching)
- State transition validation (proper sequence)
- Business rule validation (user ownership of tasks)