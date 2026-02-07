// components/ProtectedRoute.tsx
'use client';

import { useEffect } from 'react';
import { useRouter } from 'next/navigation';
import { useAuth } from '@/contexts/AuthContext';
import { isTokenExpired } from '@/lib/auth';

interface ProtectedRouteProps {
  children: React.ReactNode;
  requireAuth?: boolean; // If true, requires auth; if false, redirects away if auth'd (e.g., for login page)
}

const ProtectedRoute: React.FC<ProtectedRouteProps> = ({
  children,
  requireAuth = true
}) => {
  const { user, loading } = useAuth();
  const router = useRouter();

  useEffect(() => {
    // Check for expired token on initial load and on every render when not loading
    if (!loading) {
      const token = localStorage.getItem('token');
      if (token && isTokenExpired(token)) {
        // Token is expired, clear all auth data and redirect to login
        localStorage.removeItem('token');
        localStorage.removeItem('email');
        localStorage.removeItem('name');
        router.push('/auth/login');
        router.refresh(); // Refresh to ensure the UI updates
        return;
      }

      if (requireAuth && !user) {
        // Redirect to login if authentication is required and user is not logged in
        router.push('/auth/login');
      } else if (!requireAuth && user) {
        // Redirect away if user is already logged in (e.g., from login/signup pages)
        router.push('/tasks');
      }
    }
  }, [user, loading, requireAuth, router]);

  // Show loading state while checking auth status
  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-gradient-to-br from-slate-50 to-slate-100">
        <div className="text-xl text-slate-600">Loading...</div>
      </div>
    );
  }

  // If auth is required but user is not authenticated, don't render children
  if (requireAuth && !user) {
    return null;
  }

  // If auth is not required but user is authenticated, don't render children
  if (!requireAuth && user) {
    return null;
  }

  return <>{children}</>;
};

export default ProtectedRoute;