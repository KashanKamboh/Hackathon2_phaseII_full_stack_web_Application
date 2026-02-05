'use client';

import Link from 'next/link';
import { useAuth } from '@/components/providers/auth-provider';

export default function HomePage() {
  const { isAuthenticated, session } = useAuth();

  return (
    <div className="min-h-screen bg-gradient-to-br from-purple-900 via-[#2d002d] to-indigo-900">
      <div className="container mx-auto px-4 py-8">
        <nav className="flex justify-between items-center mb-12">
          <h1 className="text-2xl font-bold text-pink-400">Todo App</h1>
          <div className="flex gap-4">
            <Link href="/login" className="text-pink-300 hover:text-pink-100 transition-colors duration-200 px-3 py-2 rounded-md hover:bg-purple-700">
              Sign In
            </Link>
            <Link href="/signup" className="text-pink-300 hover:text-pink-100 transition-colors duration-200 px-3 py-2 rounded-md hover:bg-purple-700">
              Sign Up
            </Link>
          </div>
        </nav>

        <div className="max-w-3xl mx-auto text-center">
          <h1 className="text-5xl md:text-6xl font-bold text-white mb-6 tracking-tight hover:text-pink-300 transition-colors duration-300 cursor-default">
            Welcome to Todo App
          </h1>
          <p className="text-xl text-purple-200 mb-10 max-w-2xl mx-auto">
            A secure, multi-user todo application with authentication and task management
          </p>

          <div className="flex flex-col sm:flex-row justify-center gap-4 mb-16">
            <Link
              href={session?.isLoggedIn ? "/dashboard" : "/login"}
              className="bg-pink-500 hover:bg-pink-600 text-white font-semibold py-3 px-8 rounded-lg transition-all duration-300 transform hover:scale-105 shadow-lg hover:shadow-pink-500/30"
            >
              Get Started
            </Link>
            <Link
              href="/login"
              className="bg-purple-900 hover:bg-purple-600 text-white font-semibold py-3 px-8 rounded-lg transition-all duration-300 transform hover:scale-105 border-2 border-pink-500"
            >
              Sign In
            </Link>
          </div>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-8 max-w-5xl mx-auto">
          <div className="bg-purple-900/50 backdrop-blur-sm rounded-xl p-6 border border-purple-600/30 hover:border-pink-500/50 transition-all duration-300">
            <h3 className="text-xl font-bold text-pink-400 mb-3">Secure Authentication</h3>
            <p className="text-purple-200">
              JWT-based authentication with secure token storage and user isolation
            </p>
          </div>
          <div className="bg-purple-900/50 backdrop-blur-sm rounded-xl p-6 border border-purple-600/30 hover:border-pink-500/50 transition-all duration-300">
            <h3 className="text-xl font-bold text-pink-400 mb-3">Task Management</h3>
            <p className="text-purple-200">
              Create, update, and manage your personal tasks with real-time updates
            </p>
          </div>
          <div className="bg-purple-900/50 backdrop-blur-sm rounded-xl p-6 border border-purple-600/30 hover:border-pink-500/50 transition-all duration-300">
            <h3 className="text-xl font-bold text-pink-400 mb-3">Modern UI</h3>
            <p className="text-purple-200">
              Beautiful dark theme with smooth animations and responsive design
            </p>
          </div>
        </div>
      </div>
    </div>
  );
}