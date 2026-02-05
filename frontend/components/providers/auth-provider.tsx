'use client';

import { createContext, useContext, useEffect, useState, ReactNode } from 'react';
import { usePathname, useRouter } from 'next/navigation';
import { authClient } from '@/lib/auth-client';
import { apiClient } from '@/lib/api-client';
import { CurrentUserResponse } from '@/types/auth';

interface UserSession {
  userId: string;
  token: string;
  expiresAt: Date;
  themePreference: 'light' | 'dark';
  isLoggedIn: boolean;
}

interface AuthContextType {
  session: UserSession | null;
  loading: boolean;
  error: string | null;
  login: (credentials: { username: string; password: string }) => Promise<boolean>;
  register: (userData: { email: string; password: string }) => Promise<boolean>;
  logout: () => void;
  isAuthenticated: () => boolean;
  clearError: () => void;
}

const AuthContext = createContext<AuthContextType | undefined>(undefined);

export function AuthProvider({ children }: { children: ReactNode }) {
  const [session, setSession] = useState<UserSession | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const router = useRouter();
  const pathname = usePathname();

  // Check for existing session on mount
  useEffect(() => {
    const storedSession = sessionStorage.getItem('userSession');
    if (storedSession) {
      try {
        const parsedSession = JSON.parse(storedSession);
        // Check if session is still valid
        const expiresAt = new Date(parsedSession.expiresAt);
        if (expiresAt > new Date()) {
          setSession(parsedSession);
        } else {
          // Session expired, remove it
          sessionStorage.removeItem('userSession');
        }
      } catch (error) {
        console.error('Error parsing session:', error);
        sessionStorage.removeItem('userSession');
      }
    }
  }, []);

  // Redirect unauthenticated users from protected routes
  useEffect(() => {
    const protectedRoutes = ['/dashboard'];
    const isProtectedRoute = protectedRoutes.some(route => pathname?.startsWith(route));

    if (isProtectedRoute && !session?.isLoggedIn) {
      router.push('/login');
    }
  }, [pathname, session, router]);

  const login = async (credentials: { username: string; password: string }): Promise<boolean> => {
    setLoading(true);
    setError(null);

    try {
      // Call the backend API to authenticate the user
      const response = await authClient.login(credentials.username, credentials.password);

      if (response.success && response.token) {
        // Store the JWT token in localStorage
        localStorage.setItem('auth_token', response.token);

        // Get user information from the response or make a follow-up call
        const userResponse: CurrentUserResponse = await authClient.getCurrentUser();

        if (userResponse.user_id) {
          // Create a session object with basic information
          const expiresAt = new Date(Date.now() + 30 * 60 * 1000); // 30 minutes from now (based on backend config)

          const newSession: UserSession = {
            userId: userResponse.user_id,
            token: response.token, // Actual JWT token
            expiresAt,
            themePreference: userResponse.theme_preference || 'light', // Use theme from backend if available
            isLoggedIn: true,
          };

          setSession(newSession);
          sessionStorage.setItem('userSession', JSON.stringify(newSession));

          return true;
        }
      }
      setError('Login failed. Please check your credentials.');
      return false;
    } catch (error: any) {
      console.error('Login error:', error);
      setError(error.message || 'An error occurred during login. Please try again.');
      return false;
    } finally {
      setLoading(false);
    }
  };

  const register = async (userData: { email: string; password: string }): Promise<boolean> => {
    setLoading(true);
    setError(null);

    try {
      const response = await authClient.register(userData.email, userData.password);

      if (response.success) {
        // Automatically login after successful registration
        const loginSuccess = await login({ username: userData.email, password: userData.password });
        if (loginSuccess) {
          return true;
        }
      }
      setError('Registration failed. Please try again.');
      return false;
    } catch (error: any) {
      console.error('Registration error:', error);
      setError(error.message || 'An error occurred during registration. Please try again.');
      return false;
    } finally {
      setLoading(false);
    }
  };

  const logout = () => {
    setLoading(true);
    authClient.logout()
      .catch(error => {
        console.error('Logout error:', error);
        // Continue with local cleanup even if server logout fails
      })
      .finally(() => {
        setSession(null);
        sessionStorage.removeItem('userSession');
        // Also remove the JWT token from localStorage
        if (typeof window !== 'undefined') {
          localStorage.removeItem('auth_token');
        }
        setLoading(false);
        router.push('/login');
      });
  };

  const isAuthenticated = () => {
    if (!session) return false;
    if (!session.isLoggedIn) return false;

    // Check if token is expired
    const now = new Date();
    const expiresAt = new Date(session.expiresAt);
    return now < expiresAt;
  };

  const clearError = () => {
    setError(null);
  };

  const value = {
    session,
    loading,
    error,
    login,
    register,
    logout,
    isAuthenticated,
    clearError,
  };

  return (
    <AuthContext.Provider value={value}>
      {children}
    </AuthContext.Provider>
  );
}

export function useAuth() {
  const context = useContext(AuthContext);
  if (context === undefined) {
    throw new Error('useAuth must be used within an AuthProvider');
  }
  return context;
}