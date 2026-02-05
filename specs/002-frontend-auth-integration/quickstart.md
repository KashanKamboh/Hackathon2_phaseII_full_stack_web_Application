# Quickstart Guide: Frontend Integration & User Experience for Multi-User Todo Web Application

## Overview
This guide provides instructions for setting up, developing, and running the Next.js frontend application that integrates with the FastAPI backend using JWT-based authentication.

## Prerequisites
- Node.js 18.x or higher
- npm or yarn package manager
- Git version control
- Access to the backend API (FastAPI server running)
- Better Auth compatible environment

## Setup Instructions

### 1. Clone and Navigate to Project
```bash
git clone <repository-url>
cd frontend
```

### 2. Install Dependencies
```bash
npm install
# or
yarn install
```

### 3. Environment Configuration
Create a `.env.local` file in the frontend root directory with the following variables:

```env
# Backend API Configuration
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000/api
NEXT_PUBLIC_BACKEND_URL=http://localhost:8000

# Better Auth Configuration
NEXT_PUBLIC_BETTER_AUTH_URL=http://localhost:3000
BETTER_AUTH_SECRET=your-super-secret-jwt-key-change-in-production
BETTER_AUTH_TRUST_HOST=true

# Database (if using Better Auth's database features)
DATABASE_URL=postgresql://username:password@localhost:5432/todo_frontend_db
```

### 4. Run Development Server
```bash
npm run dev
# or
yarn dev
```

The application will be available at `http://localhost:3000`

## Key Features and Usage

### Authentication Flow
1. Users access the application at the root URL
2. If not authenticated, they are redirected to the login page
3. Better Auth handles the authentication process
4. JWT token is securely managed by Better Auth
5. All API requests automatically include the authorization header

### Theme Switching
1. Access the theme toggle button (usually in the header/navigation)
2. Click to switch between light and dark modes
3. Preference is saved automatically and persists across sessions

### Task Management
1. After authentication, users see their task dashboard
2. Create new tasks using the "Add Task" button/form
3. Update tasks by clicking on them or using inline controls
4. Mark tasks as complete/incomplete with the checkbox
5. Delete tasks using the delete button

## API Integration

### Making Authenticated Requests
All API calls to the backend are automatically authenticated using the JWT token from Better Auth:

```javascript
// Example API call (handled by the api-client utility)
const response = await apiClient.get('/user_id/tasks');
```

### Error Handling
The application handles various error scenarios:
- 401 Unauthorized: Redirects to login
- 403 Forbidden: Shows access denied message
- 404 Not Found: Shows appropriate empty states
- 5xx Server Errors: Displays generic error with retry option

## Development Commands

### Running in Development
```bash
npm run dev
```

### Building for Production
```bash
npm run build
```

### Running Tests
```bash
npm run test
npm run test:e2e  # For end-to-end tests
```

### Linting and Formatting
```bash
npm run lint
npm run format
```

## Key Directories and Files

```
frontend/
├── app/                    # Next.js App Router pages
│   ├── layout.tsx          # Root layout with providers
│   ├── page.tsx            # Home page
│   ├── login/page.tsx      # Login page
│   ├── dashboard/page.tsx  # Main dashboard
│   └── providers/          # Context providers
├── components/            # Reusable UI components
│   ├── auth/              # Authentication components
│   ├── tasks/             # Task management components
│   └── ui/                # Base UI components
├── lib/                   # Utility functions
│   ├── auth-client.ts     # Better Auth client utilities
│   └── api-client.ts      # API communication utilities
├── types/                 # TypeScript type definitions
└── styles/                # Global styles and theme
```

## Common Tasks

### Adding a New Page
1. Create a new directory in `app/` with the route name
2. Add a `page.tsx` file in that directory
3. Import and use the auth provider to protect the route if needed

### Creating a New Component
1. Add the component file in the appropriate subdirectory of `components/`
2. Export the component with proper TypeScript interfaces
3. Add tests for the component in the corresponding `__tests__` directory

### Adding API Endpoints
1. Update the API client in `lib/api-client.ts` with the new endpoint
2. Add proper TypeScript types for request/response
3. Implement error handling for the new endpoint

## Troubleshooting

### Common Issues

#### Authentication Problems
- Ensure the backend API is running and accessible
- Check that JWT configuration matches between frontend and backend
- Verify environment variables are correctly set

#### API Connection Issues
- Confirm the `NEXT_PUBLIC_API_BASE_URL` is correct
- Check that the backend CORS settings allow frontend origin
- Verify network connectivity to the backend

#### Theme Not Persisting
- Check browser storage permissions
- Verify that theme context is properly wrapped around the application
- Ensure no JavaScript errors prevent theme saving

### Development Tips
- Use the browser's developer tools to inspect network requests and authentication headers
- Enable React Developer Tools for component inspection
- Use the Next.js build-in error overlay for debugging
- Check the console for any warnings or errors during development

## Production Deployment

### Build Process
The application uses standard Next.js build process:
```bash
npm run build
npm start  # To run the production server
```

### Environment Variables for Production
Ensure these variables are configured for production:
- `NEXT_PUBLIC_API_BASE_URL`: Production backend API URL
- `BETTER_AUTH_URL`: Production authentication URL
- `BETTER_AUTH_SECRET`: Strong secret key for JWT signing
- Database connection string for Better Auth

### Security Considerations
- Never expose JWT secrets in client-side code
- Use HTTPS in production environments
- Implement proper rate limiting on authentication endpoints
- Regularly rotate authentication secrets