'use client';

import { useAuth } from '@/components/providers/auth-provider';
import { Button } from '@/components/ui/button';
import { LogoutButton } from '@/components/auth/logout-button';

export function UserProfile() {
  const { session, isAuthenticated } = useAuth();

  if (!isAuthenticated() || !session) {
    return null;
  }

  return (
    <div className="p-4 border rounded-lg bg-card">
      <h3 className="text-lg font-semibold mb-2">User Profile</h3>
      <div className="space-y-2">
        <p><span className="font-medium">User ID:</span> {session.userId}</p>
        <p><span className="font-medium">Theme:</span> {session.themePreference}</p>
        <div className="pt-2">
          <LogoutButton />
        </div>
      </div>
    </div>
  );
}