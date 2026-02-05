'use client';

import { useAuth } from '@/components/providers/auth-provider';
import { Spinner } from '@/components/ui/spinner';

export function AuthStatus() {
  const { session, loading, isAuthenticated } = useAuth();

  if (loading) {
    return (
      <div className="flex items-center space-x-2">
        <Spinner size="sm" />
        <span>Checking authentication...</span>
      </div>
    );
  }

  if (isAuthenticated() && session) {
    return (
      <div className="flex items-center space-x-2 text-green-600">
        <span className="h-2 w-2 bg-green-600 rounded-full"></span>
        <span>Logged in as {session.userId}</span>
      </div>
    );
  }

  return (
    <div className="flex items-center space-x-2 text-gray-500">
      <span className="h-2 w-2 bg-gray-500 rounded-full"></span>
      <span>Not authenticated</span>
    </div>
  );
}