'use client';

import { useState, useEffect } from 'react';
import { useParams, useRouter } from 'next/navigation';
import Link from 'next/link';
import { taskAPI } from '@/lib/api';
import Button from '@/components/shared/Button';
import ProtectedRoute from '@/components/ProtectedRoute';
import { useAuth } from '@/contexts/AuthContext';

interface Task {
  id: string;
  title: string;
  description?: string;
  status: string;
  createdAt: string;
  updatedAt: string;
}

const TaskDetailsPage = () => {
  const { id } = useParams();
  const router = useRouter();
  const [task, setTask] = useState<Task | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    if (id) {
      fetchTask();
    }
  }, [id]);

  const fetchTask = async () => {
    try {
      setLoading(true);
      if (typeof id === 'string') {
        const data = await taskAPI.getById(id);
        setTask(data);
        setError(null);
      }
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to fetch task');
    } finally {
      setLoading(false);
    }
  };

  const { user } = useAuth();

  const handleDelete = async () => {
    // Optimistic UI: immediately navigate away
    router.push('/tasks');

    try {
      if (typeof id === 'string') {
        await taskAPI.delete(id);
        router.refresh();
      }
    } catch (err) {
      // If API call fails, show error and potentially navigate back
      setError(err instanceof Error ? err.message : 'Failed to delete task');
      // In this case, we can't easily revert the navigation, so we'll just show the error
    }
  };

  if (loading) {
    return (
      <div className="min-h-[calc(100vh-128px)] flex items-center justify-center">
        <div className="text-xl text-slate-600">Loading task...</div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="min-h-[calc(100vh-128px)] flex items-center justify-center">
        <div className="text-xl text-error">{error}</div>
      </div>
    );
  }

  if (!task) {
    return (
      <div className="min-h-[calc(100vh-128px)] flex items-center justify-center">
        <div className="text-xl text-slate-600">Task not found</div>
      </div>
    );
  }

  return (
    <ProtectedRoute>
      <div className="min-h-[calc(100vh-128px)]">
        <main className="max-w-3xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
          <div className="mb-6">
            <Link href="/tasks" className="inline-flex items-center text-slate-400 hover:text-indigo-400 text-sm font-medium transition-colors duration-300">
              <svg className="w-4 h-4 mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M10 19l-7-7m0 0l7-7m-7 7h18"></path>
              </svg>
              Back to Tasks
            </Link>
          </div>

          <div className="bg-slate-800 rounded-2xl shadow-lg border border-slate-700 p-6 sm:p-8">
            <div className="flex flex-col sm:flex-row sm:justify-between sm:items-start gap-4 mb-6">
              <div className="flex-1">
                <div className="flex items-center mb-2">
                  <div className="mr-3 flex-shrink-0">
                    <div className={`h-10 w-10 rounded-full flex items-center justify-center ${task.status === 'completed' ? 'bg-emerald-500/20' : 'bg-indigo-500/20'}`}>
                      {task.status === 'completed' ? (
                        <svg xmlns="http://www.w3.org/2000/svg" className="h-5 w-5 text-emerald-400" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
                        </svg>
                      ) : (
                        <svg xmlns="http://www.w3.org/2000/svg" className="h-5 w-5 text-indigo-400" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2" />
                        </svg>
                      )}
                    </div>
                  </div>
                  <h1 className={`text-2xl sm:text-3xl font-bold ${task.status === 'completed' ? 'line-through text-slate-400' : 'text-slate-100'}`}>
                    {task.title}
                  </h1>
                </div>
                {task.description && (
                  <div className="mt-4">
                    <h2 className="text-sm font-medium text-slate-400">Description</h2>
                    <p className="mt-2 text-slate-300">{task.description}</p>
                  </div>
                )}
              </div>
              <span className={`px-3 py-1 rounded-full text-xs font-medium ${task.status === 'completed' ? 'bg-emerald-500/20 text-emerald-400' : 'bg-amber-500/20 text-amber-400'}`}>
                {task.status === 'completed' ? 'Completed' : 'Pending'}
              </span>
            </div>

            <div className="mt-8 pt-6 border-t border-slate-700">
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-4 text-sm">
                <div>
                  <h3 className="text-slate-400 font-medium">Created</h3>
                  <p className="text-slate-300 mt-1">{new Date(task.createdAt).toLocaleString()}</p>
                </div>
                <div>
                  <h3 className="text-slate-400 font-medium">Updated</h3>
                  <p className="text-slate-300 mt-1">{new Date(task.updatedAt).toLocaleString()}</p>
                </div>
              </div>
            </div>

            <div className="mt-8 flex flex-col sm:flex-row sm:space-x-4 space-y-4 sm:space-y-0">
              <Link href={`/tasks/${task.id}/edit`} className="flex-1">
                <Button variant="secondary" className="w-full py-3">Edit Task</Button>
              </Link>
              <Button variant="danger" onClick={handleDelete} className="flex-1 py-3">Delete Task</Button>
            </div>
          </div>
        </main>
      </div>
    </ProtectedRoute>
  );
};

export default TaskDetailsPage;