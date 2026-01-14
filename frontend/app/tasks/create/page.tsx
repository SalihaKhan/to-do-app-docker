'use client';

import { useState } from 'react';
import { useRouter } from 'next/navigation';
import Link from 'next/link';
import { taskAPI } from '@/lib/api';
import TaskForm from '@/components/ui/TaskForm';
import Header from '@/components/ui/Header';
import ProtectedRoute from '@/components/ProtectedRoute';
import { useAuth } from '@/contexts/AuthContext';

const TaskCreatePage = () => {
  const [error, setError] = useState<string | null>(null);
  const router = useRouter();

  const { user } = useAuth();

  const handleSubmit = async (data: { title: string; description?: string; completed: boolean }) => {
    try {
      await taskAPI.create(user.id, data);
      router.push('/tasks');
      router.refresh();
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to create task');
    }
  };

  return (
    <ProtectedRoute>
      <div className="min-h-screen bg-slate-50">
        <Header title="Todo App" showAuthLinks={false} />
        <main className="max-w-3xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
          <div className="mb-6">
            <Link href="/tasks" className="inline-flex items-center text-indigo-600 hover:text-indigo-800 text-sm font-medium">
              <svg className="w-4 h-4 mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M10 19l-7-7m0 0l7-7m-7 7h18"></path>
              </svg>
              Back to Tasks
            </Link>
          </div>

          <div className="bg-white rounded-2xl shadow-sm border border-gray-200 p-6 sm:p-8">
            <div className="flex items-center mb-2">
              <div className="mr-3 flex-shrink-0">
                <div className="h-10 w-10 rounded-full bg-indigo-100 flex items-center justify-center">
                  <svg xmlns="http://www.w3.org/2000/svg" className="h-5 w-5 text-indigo-600" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 6v6m0 0v6m0-6h6m-6 0H6" />
                  </svg>
                </div>
              </div>
              <h1 className="text-2xl font-bold text-indigo-600">Create New Task</h1>
            </div>

            {error && (
              <div className="rounded-lg bg-red-50 p-4 mb-6 border border-red-200">
                <div className="text-sm text-red-700">{error}</div>
              </div>
            )}

            <TaskForm
              onSubmit={handleSubmit}
              onCancel={() => router.push('/tasks')}
            />
          </div>
        </main>
      </div>
    </ProtectedRoute>
  );
};

export default TaskCreatePage;