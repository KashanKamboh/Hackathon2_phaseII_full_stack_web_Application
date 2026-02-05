---
name: auth-skill
description: Implement secure authentication flows including signup, signin, password hashing, JWT tokens, and Better Auth integration.
---

# Auth Skill – Secure Authentication System

## Instructions

1. **User Authentication Flows**
   - Signup with email and password
   - Signin with credential validation
   - Secure logout handling
   - Token-based session management

2. **Password Security**
   - Hash passwords before storage
   - Use industry-standard hashing algorithms (bcrypt or equivalent)
   - Never store plain-text passwords
   - Implement password comparison securely

3. **JWT Token Handling**
   - Generate access tokens on successful authentication
   - Include user identifiers and roles in token payload
   - Set appropriate token expiration
   - Verify tokens on protected routes

4. **Better Auth Integration**
   - Integrate Better Auth for streamlined authentication
   - Configure providers and credentials correctly
   - Handle callbacks and session states
   - Ensure compatibility with modern frameworks (e.g. Next.js)

## Best Practices

- Validate user input on both client and server
- Use environment variables for secrets and keys
- Rotate and expire tokens regularly
- Protect sensitive routes with middleware
- Return clear but secure error messages
- Follow OWASP authentication guidelines

## Example Structure

```js
// Signup
const hashedPassword = await bcrypt.hash(password, 10);
await createUser({ email, password: hashedPassword });

// Signin
const isValid = await bcrypt.compare(password, user.password);
if (!isValid) throw new Error("Invalid credentials");

// JWT
const token = jwt.sign(
  { userId: user.id },
  process.env.JWT_SECRET,
  { expiresIn: "7d" }
);
