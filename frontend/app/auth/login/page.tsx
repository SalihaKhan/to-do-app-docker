'use client';

import LoginForm from '@/components/auth/LoginForm';
import ProtectedRoute from '@/components/ProtectedRoute';

const LoginPage = () => {
  return (
    <ProtectedRoute requireAuth={false}>
      <div className="min-h-[calc(100vh-128px)] flex items-center justify-center py-12 px-4 sm:px-6 lg:px-8">
        <div className="max-w-md w-full">
          <LoginForm />
        </div>
      </div>
    </ProtectedRoute>
  );
};

export default LoginPage;