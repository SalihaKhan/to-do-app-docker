'use client';

import { useState, useEffect } from 'react';
import { useParams, useRouter } from 'next/navigation';
import Link from 'next/link';
import { taskAPI } from '@/lib/api';
import TaskForm from '@/components/tasks/TaskForm';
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

const TaskEditPage = () => {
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

  const handleSubmit = async (data: { title: string; description?: string; completed: boolean }) => {
    try {
      if (typeof id === 'string') {
        // Convert completed boolean to status string for the API
        const taskData = {
          title: data.title,
          description: data.description,
          status: data.completed ? 'completed' : 'pending'
        };

        await taskAPI.update(id, taskData);
        router.push(`/tasks/${id}`);
        router.refresh();
      }
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to update task');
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
            <Link href={`/tasks/${task.id}`} className="inline-flex items-center text-slate-400 hover:text-indigo-400 text-sm font-medium transition-colors duration-300">
              <svg className="w-4 h-4 mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M10 19l-7-7m0 0l7-7m-7 7h18"></path>
              </svg>
              Back to Task
            </Link>
          </div>

          <div className="bg-slate-800 rounded-2xl shadow-lg border border-slate-700 p-6 sm:p-8">
            <div className="flex items-center mb-2">
              <div className="mr-3 flex-shrink-0">
                <div className="h-10 w-10 rounded-full bg-indigo-500/20 flex items-center justify-center">
                  <svg xmlns="http://www.w3.org/2000/svg" className="h-5 w-5 text-indigo-400" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z" />
                  </svg>
                </div>
              </div>
              <h1 className="text-2xl font-bold text-slate-100">Edit Task</h1>
            </div>

            {error && (
              <div className="rounded-lg bg-rose-500/10 p-4 mb-6 border border-rose-500/30">
                <div className="text-sm text-rose-500">{error}</div>
              </div>
            )}

            <TaskForm
              initialData={{
                ...task,
                completed: task.status === 'completed'
              }}
              onSubmit={handleSubmit}
              onCancel={() => router.push(`/tasks/${task.id}`)}
            />
          </div>
        </main>
      </div>
    </ProtectedRoute>
  );
};

export default TaskEditPage;