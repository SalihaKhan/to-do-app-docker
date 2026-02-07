'use client';

import { useState } from 'react';
import { useRouter } from 'next/navigation';
import Link from 'next/link';
import { taskAPI } from '@/lib/api';
import TaskForm from '@/components/tasks/TaskForm';
import ProtectedRoute from '@/components/ProtectedRoute';
import { useAuth } from '@/contexts/AuthContext';

const TaskCreatePage = () => {
  const [error, setError] = useState<string | null>(null);
  const router = useRouter();

  const { user } = useAuth();

  const handleSubmit = async (data: { title: string; description?: string; completed: boolean }) => {
    try {
      // Convert completed boolean to status string for the API
      const taskData = {
        title: data.title,
        description: data.description,
        status: data.completed ? 'completed' : 'pending'
      };

      await taskAPI.create(taskData);
      router.push('/tasks');
      router.refresh();
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to create task');
    }
  };

  return (
    <ProtectedRoute>
      <div className="min-h-[calc(100vh-128px)] flex items-center justify-center py-12 px-4 sm:px-6 lg:px-8">
        <div className="w-full max-w-lg">
          <div className="bg-slate-800 rounded-xl shadow-lg border border-slate-700 p-6 sm:p-8 transition-all duration-300 ease-in-out">
            <div className="mb-6">
              <Link href="/tasks" className="inline-flex items-center text-slate-400 hover:text-indigo-400 text-sm font-medium transition-colors duration-300">
                <svg className="w-4 h-4 mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M10 19l-7-7m0 0l7-7m-7 7h18"></path>
                </svg>
                Back to Tasks
              </Link>
            </div>

            <div className="text-center mb-6">
              <h1 className="text-2xl font-semibold text-slate-100 mb-1">Create New Task</h1>
              <p className="text-slate-400 text-sm">Fill in the details to add a new task to your list</p>
            </div>

            {error && (
              <div className="rounded-lg bg-rose-500/10 p-4 mb-6 border border-rose-500/30 transition-all duration-300">
                <div className="text-sm text-rose-500">{error}</div>
              </div>
            )}

            <TaskForm
              onSubmit={handleSubmit}
              onCancel={() => router.push('/tasks')}
            />
          </div>
        </div>
      </div>
    </ProtectedRoute>
  );
};

export default TaskCreatePage;