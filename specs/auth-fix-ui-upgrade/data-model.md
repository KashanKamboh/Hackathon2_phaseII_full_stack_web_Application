# Data Model: Auth Fix & UI Upgrade

## Entities

### User Entity
- **Entity Name**: User
- **Fields**:
  - id: UUID (Primary Key, Auto-generated)
  - email: String (Unique, Indexed, Required)
  - password_hash: String (Required, Encrypted with bcrypt)
  - created_at: DateTime (Auto-generated on creation)
  - updated_at: DateTime (Auto-generated on update)
  - is_active: Boolean (Default: true)

### Authentication Session
- **Entity Name**: Session (Conceptual - represented by JWT)
- **Fields**:
  - user_id: UUID (Foreign Key to User.id)
  - token: String (JWT token string)
  - expires_at: DateTime (Token expiration timestamp)
  - created_at: DateTime (Session creation timestamp)

## Relationships
- User (1) → (Many) Task (via user_id foreign key)
- User (1) → (1) Active Session (via JWT token)

## Validation Rules
- **User Email**: Must be valid email format, unique across all users
- **Password**: Minimum 8 characters with complexity requirements
- **Password Hash**: Stored using bcrypt with salt rounds ≥ 12
- **Token Expiration**: JWT tokens expire after 30 minutes (configurable)

## State Transitions
- **User Registration**: Anonymous → Registered (inactive) → Verified (active)
- **User Authentication**: Unauthenticated → Authenticated (with JWT)
- **Session Lifecycle**: Created → Active → Expired/Revoked

## Access Control
- **User Isolation**: Users can only access their own resources
- **Authentication Required**: All protected endpoints require valid JWT
- **Authorization**: Resource ownership verified via user_id in JWT claims