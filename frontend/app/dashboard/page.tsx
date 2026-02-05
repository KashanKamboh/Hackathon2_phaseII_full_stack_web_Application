'use client';

import { useAuth } from '@/components/providers/auth-provider';
import { TaskList } from '@/components/tasks/task-list';
import { Button } from '@/components/ui/button';
import { ThemeToggle } from '@/components/theme-toggle';
import { useEffect, useState } from 'react';

export default function DashboardPage() {
  const { session, logout } = useAuth();
  const [userId, setUserId] = useState('');

  useEffect(() => {
    if (session?.userId) {
      setUserId(session.userId);
    }
  }, [session]);

  if (!session?.isLoggedIn) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-center">
          <p>Please log in to access the dashboard.</p>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-background">
      <header className="border-b border-border">
        <div className="container flex h-16 items-center justify-between px-4">
          <div className="flex items-center gap-2">
            <h1 className="text-xl font-bold">Todo App</h1>
          </div>
          <div className="flex items-center gap-4">
            <ThemeToggle />
            <Button variant="outline" onClick={logout}>
              Logout
            </Button>
          </div>
        </div>
      </header>

      <main className="container py-6">
        {userId && <TaskList userId={userId} />}
      </main>
    </div>
  );
}