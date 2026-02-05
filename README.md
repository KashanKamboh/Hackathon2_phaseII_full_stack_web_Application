# Todo App - Full Stack Application

## Overview
A modern multi-user todo application with authentication, built using:
- **Frontend**: Next.js 16+ with TypeScript
- **Backend**: Python FastAPI with SQLModel
- **Database**: PostgreSQL (Neon Serverless)
- **Authentication**: JWT-based with secure user validation

## Features
- ✅ User authentication (signup/login)
- ✅ JWT token-based security
- ✅ User-isolated task management
- ✅ Dark-purple background with pink accents theme
- ✅ Responsive UI design
- ✅ Secure password hashing (bcrypt)

## API Endpoints
- `POST /api/auth/register` - User registration
- `POST /api/auth/token` - User login
- `GET /api/auth/verify` - Token verification
- `GET/POST/PUT/DELETE /api/{user_id}/tasks` - Task management (user-isolated)

## Setup Instructions

### Backend
1. Navigate to the backend directory: `cd backend`
2. Install dependencies: `pip install -r requirements.txt`
3. Set up environment variables in `.env`
4. Start the server: `python -m uvicorn main:app --host 0.0.0.0 --port 8000`

### Frontend
1. Navigate to the frontend directory: `cd frontend`
2. Install dependencies: `npm install`
3. Set up environment variables in `.env.local`
4. Start the development server: `npm run dev`

## Authentication Flow
1. User registers via signup form → calls `/api/auth/register`
2. User logs in via login form → calls `/api/auth/token`
3. JWT token is stored in sessionStorage
4. All API requests include `Authorization: Bearer <token>` header
5. Backend validates user ID in token against requested user ID in API calls

## Security Measures
- Passwords are hashed using bcrypt
- JWT tokens with expiration times
- User isolation (users can only access their own tasks)
- CORS configured for frontend-backend communication
- Input validation and sanitization

## Environment Variables

### Backend (.env)
```
DATABASE_URL=postgresql://...
JWT_SECRET_KEY=your-super-secret-jwt-key-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

### Frontend (.env.local)
```
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000/api
NEXT_PUBLIC_BACKEND_URL=http://localhost:8000
```