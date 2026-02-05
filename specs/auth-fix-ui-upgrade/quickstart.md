# Quickstart Guide: Auth Fix & UI Upgrade

## Prerequisites
- Node.js 18+ and npm/yarn
- Python 3.9+ and pip
- PostgreSQL (or Neon Serverless PostgreSQL)
- Git

## Setup Instructions

### 1. Clone and Navigate
```bash
git clone <repository-url>
cd <project-directory>
```

### 2. Backend Setup
```bash
cd backend
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
# Update DATABASE_URL, JWT_SECRET_KEY in .env

# Initialize database
python -c "from src.database.database import create_db_and_tables; create_db_and_tables()"

# Start backend server
python -m uvicorn main:app --reload
```

### 3. Frontend Setup
```bash
cd frontend
npm install

# Set up environment variables
cp .env.example .env.local
# Update NEXT_PUBLIC_API_BASE_URL in .env.local

# Start frontend development server
npm run dev
```

## Key Files to Modify

### Backend Files
- `backend/src/api/auth_endpoints.py` - Authentication routes
- `backend/src/services/auth_service.py` - Authentication business logic
- `backend/src/auth/jwt_auth.py` - JWT token handling
- `backend/src/models/user_model.py` - User data model

### Frontend Files
- `frontend/lib/auth-client.ts` - Authentication API client
- `frontend/providers/AuthProvider.tsx` - Authentication context/provider
- `frontend/app/(auth)/login/page.tsx` - Login page
- `frontend/app/(auth)/signup/page.tsx` - Signup page
- `frontend/components/ui/*` - UI components

## Development Workflow

### For Authentication Fixes
1. Start with backend authentication endpoints
2. Verify JWT token generation and validation
3. Update auth client to handle responses properly
4. Test auth provider state management
5. Verify token storage and retrieval

### For Hydration Errors
1. Identify components causing SSR/client mismatch
2. Add "use client" directive where needed
3. Use conditional rendering for dynamic content
4. Test with JavaScript disabled initially

### For UI/UX Upgrades
1. Create reusable UI components with dark purple/pink theme
2. Implement hover effects and transitions
3. Update layout with hero section and CTA buttons
4. Ensure responsive design across devices

## Testing Commands

### Backend Testing
```bash
cd backend
pytest tests/ -v
```

### Frontend Testing
```bash
cd frontend
npm run test
npm run lint
npm run build
```

## Common Issues & Solutions

### Authentication Issues
- Check JWT_SECRET_KEY in environment variables
- Verify password hashing algorithm (should use bcrypt)
- Confirm token expiration settings
- Validate CORS configuration

### Hydration Errors
- Look for useState/useEffect timing issues
- Check for window/document usage in SSR
- Verify dynamic imports are handled correctly
- Use dynamic(..., {ssr: false}) for client-only components

### UI/UX Issues
- Confirm Tailwind CSS is properly configured
- Check for missing dependencies in package.json
- Verify theme colors are applied consistently
- Test on multiple screen sizes

## Environment Variables

### Backend (.env)
```env
DATABASE_URL=postgresql://user:password@localhost:5432/todo_app
JWT_SECRET_KEY=your-super-secret-jwt-key-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

### Frontend (.env.local)
```env
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000/api
NEXT_PUBLIC_BACKEND_URL=http://localhost:8000
```

## Helpful Commands

### Database Migrations
```bash
cd backend
alembic revision --autogenerate -m "migration message"
alembic upgrade head
```

### Frontend Development
```bash
cd frontend
npm run dev --turbo  # Faster hot reloading
```

### Production Build
```bash
cd frontend
npm run build
```