# Data Model: Authentication & Secure API Integration for Todo App

## Entity: JWT Token

### Fields
- **sub** (Subject - String, Required)
  - Unique identifier for the authenticated user
  - Extracted from Better Auth user data

- **exp** (Expiration Time - Integer, Required)
  - Unix timestamp indicating when the token expires
  - Used to determine token validity

- **iat** (Issued At - Integer, Required)
  - Unix timestamp indicating when the token was issued
  - Used for audit and replay attack prevention

- **jti** (JWT ID - String, Optional)
  - Unique identifier for the token
  - Used for token revocation tracking (if implemented)

- **aud** (Audience - String/List, Optional)
  - Intended recipient(s) of the token
  - Validates that token is meant for this API

- **iss** (Issuer - String, Optional)
  - Identifies the principal that issued the token
  - Validates token origin

### Validation Rules
- Token must be signed with valid secret
- Token must not be expired (exp > current time)
- Token must have been issued in the past (iat < current time)
- Subject (sub) must correspond to a valid user

## Entity: Authenticated User (Conceptual)

### Fields
- **user_id** (String/UUID, Primary Identifier)
  - Unique identifier for the authenticated user
  - Extracted from JWT token subject (sub)

- **roles** (List of Strings, Optional)
  - User roles for permission checking
  - Currently unused but reserved for future expansion

- **permissions** (List of Strings, Optional)
  - Specific permissions granted to the user
  - Currently unused but reserved for future expansion

### Validation Rules
- User must have valid JWT token
- User must not be suspended or deactivated
- User must have appropriate permissions for requested action

## API Contract Models

### AuthResponse (Response Model)
- **access_token** (str): JWT token string
- **token_type** (str): Token type (typically "bearer")
- **expires_in** (int): Seconds until token expiration

### TokenPayload (Internal Model)
- **sub** (str): User identifier
- **exp** (int): Expiration timestamp
- **iat** (int): Issuance timestamp
- **scope** (str, optional): Token scope/permissions

### AuthVerification (Request Model)
- **token** (str): JWT token to verify
- **required_scopes** (List[str], optional): Required scopes for the request

### AuthVerificationResponse (Response Model)
- **valid** (bool): Whether the token is valid
- **user_id** (str): Extracted user identifier
- **expires_at** (datetime): Token expiration time
- **scopes** (List[str]): Granted scopes

## Integration Models (between Better Auth and FastAPI)

### BetterAuthUser (Incoming from Frontend)
- **id** (str): User identifier from Better Auth
- **email** (str): User email address
- **name** (str, optional): User display name
- **createdAt** (datetime): Account creation time

### JWTClaims (Outgoing to Frontend)
- **sub** (str): User identifier (mapped from BetterAuthUser.id)
- **exp** (int): Expiration timestamp
- **iat** (int): Issuance timestamp
- **email** (str): User email (optional claim)

## Security Considerations

### Token Storage
- JWT tokens should be stored securely on frontend (preferably in HTTP-only cookies)
- Tokens should never be stored in localStorage for sensitive applications
- Implement proper CSRF protection when using cookies

### Token Transmission
- All API requests must use HTTPS
- JWT tokens transmitted via Authorization: Bearer <token> header
- Implement proper CORS configuration to prevent unauthorized access

### Token Validation
- Validate token signature using shared secret
- Check token expiration (exp claim)
- Validate issuer (iss claim) if used
- Validate audience (aud claim) if used
- Implement clock skew tolerance for time synchronization issues