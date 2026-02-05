---
name: database-skill
description: Design database schemas, create tables, and manage migrations with best practices.
---

# Database Skill – Schema Design & Migrations

## Instructions

1. **Schema Design**
   - Identify entities and relationships
   - Define primary and foreign keys
   - Normalize tables where appropriate
   - Choose correct data types

2. **Table Creation**
   - Create scalable and consistent tables
   - Use indexes for frequently queried columns
   - Enforce constraints (NOT NULL, UNIQUE, FOREIGN KEY)
   - Follow clear naming conventions

3. **Migrations**
   - Create versioned migrations
   - Handle schema changes safely
   - Support rollback and reapply
   - Keep migrations small and focused

## Best Practices

- Design schemas before writing queries
- Avoid over-normalization
- Use indexes thoughtfully
- Keep migrations backward-compatible
- Never edit existing migrations in production
- Use environment-specific databases

## Example Structure

```sql
-- Users table
CREATE TABLE users (
  id UUID PRIMARY KEY,
  email VARCHAR(255) UNIQUE NOT NULL,
  password_hash TEXT NOT NULL,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Migration example
ALTER TABLE users
ADD COLUMN role VARCHAR(50) DEFAULT 'user';
