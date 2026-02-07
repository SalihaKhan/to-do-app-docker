'use client';

import React from 'react';
import Link from 'next/link';
import { useRouter } from 'next/navigation';
import { useAuth } from '@/contexts/AuthContext';
import { useTheme } from '@/contexts/ThemeContext';
import Button from '@/components/shared/Button';

interface HeaderProps {
  title?: string;
  showAuthLinks?: boolean;
}

const Header: React.FC<HeaderProps> = ({ title = 'My-Todos', showAuthLinks = true }) => {
  const { user, logout } = useAuth();
  const router = useRouter();
  const { theme, toggleTheme } = useTheme();

  const handleLogout = () => {
    logout();
    router.push('/auth/login');
    router.refresh();
  };

  return (
    <header className="sticky top-0 bg-[hsl(var(--background)/0.8)] backdrop-blur border-b border-[hsl(var(--border))] z-10 h-16 flex items-center theme-transition">
      {/* Skip navigation link for keyboard users */}
      <a
        href="#main-content"
        className="sr-only focus:not-sr-only focus:absolute focus:top-4 focus:left-4 focus:z-50 focus:bg-slate-900 focus:text-violet-400 focus:px-4 focus:py-2 focus:rounded-lg focus:shadow-lg"
      >
        Skip to main content
      </a>

      <div className="max-w-7xl mx-auto px-6 w-full">
        <div className="flex justify-between items-center gap-4">
          <div className="flex items-center">
            <Link href="/" className="flex-shrink-0 flex items-center">
              <span className="text-lg font-bold text-[hsl(var(--foreground))] theme-transition">{title}</span>
            </Link>
          </div>

          <nav className="hidden md:flex items-center gap-3" aria-label="Main navigation">
            {user ? (
              <>
                <Link href="/tasks" className="text-[hsl(var(--foreground))] hover:text-[hsl(var(--primary))] theme-transition px-3 py-2 rounded-md">
                  Tasks
                </Link>
                <Link href="/tasks/create" className="text-[hsl(var(--foreground))] hover:text-[hsl(var(--primary))] theme-transition px-3 py-2 rounded-md">
                  Create Task
                </Link>
                <Button
                  variant="outline"
                  size="sm"
                  onClick={handleLogout}
                  className="theme-transition"
                >
                  Logout
                </Button>
              </>
            ) : showAuthLinks && (
              <>
                <Link href="/auth/login" className="text-[hsl(var(--foreground))] hover:text-[hsl(var(--primary))] px-3 py-2 rounded-md text-sm font-medium theme-transition">
                  Login
                </Link>
                <Link href="/auth/signup" className="bg-[hsl(var(--primary))] text-[hsl(var(--primary-foreground))] font-medium px-4 py-2 rounded-md text-sm theme-transition hover:bg-[hsl(var(--primary-accent))] shadow-sm hover:shadow-md">
                  Sign Up
                </Link>
              </>
            )}

            {/* Theme toggle button */}
            <Button
              onClick={toggleTheme}
              variant="ghost"
              size="sm"
              className="p-2 rounded-lg text-[hsl(var(--foreground))] hover:text-[hsl(var(--foreground))] hover:bg-[hsl(var(--background-muted))] theme-transition"
              aria-label={theme === 'dark' ? "Switch to light mode" : "Switch to dark mode"}
            >
              <div className="relative w-5 h-5">
                <svg
                  xmlns="http://www.w3.org/2000/svg"
                  className={`absolute inset-0 w-5 h-5 theme-transition ${theme === 'dark' ? 'opacity-100 scale-100' : 'opacity-0 scale-75'}`}
                  viewBox="0 0 20 20"
                  fill="currentColor"
                >
                  <path fillRule="evenodd" d="M10 2a1 1 0 011 1v1a1 1 0 11-2 0V3a1 1 0 011-1zm4 8a4 4 0 11-8 0 4 4 0 018 0zm-.464 4.95l.707.707a1 1 0 001.414-1.414l-.707-.707a1 1 0 00-1.414 1.414zm2.12-10.607a1 1 0 010 1.414l-.706.707a1 1 0 11-1.414-1.414l.707-.707a1 1 0 011.414 0zM17 11a1 1 0 100-2h-1a1 1 0 100 2h1zm-7 4a1 1 0 011 1v1a1 1 0 11-2 0v-1a1 1 0 011-1zM5.05 6.464A1 1 0 106.465 5.05l-.708-.707a1 1 0 00-1.414 1.414l.707.707zm1.414 8.486l-.707.707a1 1 0 01-1.414-1.414l.707-.707a1 1 0 011.414 1.414zM4 11a1 1 0 100-2H3a1 1 0 000 2h1z" clipRule="evenodd" />
                </svg>
                <svg
                  xmlns="http://www.w3.org/2000/svg"
                  className={`absolute inset-0 w-5 h-5 theme-transition ${theme === 'dark' ? 'opacity-0 scale-75' : 'opacity-100 scale-100'}`}
                  viewBox="0 0 20 20"
                  fill="currentColor"
                >
                  <path d="M17.293 13.293A8 8 0 016.707 2.707a8.001 8.001 0 1010.586 10.586z" />
                </svg>
              </div>
            </Button>
          </nav>

          {/* Mobile menu button - simplified for now */}
          <div className="md:hidden">
            <Button
              variant="ghost"
              size="sm"
              className="text-[hsl(var(--foreground))] hover:text-[hsl(var(--primary))] p-2 rounded-lg hover:bg-[hsl(var(--background-muted))] theme-transition"
              aria-label="Open navigation menu"
            >
              <svg xmlns="http://www.w3.org/2000/svg" className="h-6 w-6" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 6h16M4 12h16M4 18h16" />
              </svg>
            </Button>
          </div>
        </div>
      </div>
    </header>
  );
};

export default Header;