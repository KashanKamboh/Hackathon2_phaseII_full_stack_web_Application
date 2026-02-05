---
name: backend-skill
description: Generate backend routes, handle requests and responses, and connect to databases using best practices.
---

# Backend Skill – API Routes & Data Handling

## Instructions

1. **Route Generation**
   - Create RESTful API routes
   - Use clear and consistent endpoint naming
   - Separate concerns by feature or resource
   - Support CRUD operations

2. **Request & Response Handling**
   - Validate incoming requests
   - Parse request bodies and query parameters
   - Return structured JSON responses
   - Handle errors with proper status codes

3. **Database Connectivity**
   - Connect backend logic to the database
   - Perform secure queries and mutations
   - Handle async database operations safely
   - Manage database connections efficiently

## Best Practices

- Keep controllers thin and focused
- Validate input before processing
- Use proper HTTP status codes
- Centralize error handling
- Avoid business logic in routes
- Use environment variables for secrets

## Example Structure

```js
// Route
app.post("/api/users", async (req, res) => {
  const { email } = req.body;

  if (!email) {
    return res.status(400).json({ error: "Email is required" });
  }

  const user = await db.user.create({ data: { email } });

  res.status(201).json({ user });
});
