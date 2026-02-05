# Alembic Migrations

This directory contains database migration files for the Todo App API.

## Setup Instructions

1. Initialize alembic (if not already done):
```bash
alembic init alembic
```

2. Configure `alembic.ini` to point to your database URL

3. Generate a new migration:
```bash
alembic revision --autogenerate -m "Description of changes"
```

4. Apply migrations:
```bash
alembic upgrade head
```

For more information about Alembic, visit: https://alembic.sqlalchemy.org/