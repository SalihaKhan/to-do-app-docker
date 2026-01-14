'use client';

import { useState, useEffect } from 'react';
import Link from 'next/link';
import { taskAPI } from '@/lib/api';
import TaskCard from '@/components/ui/TaskCard';
import Button from '@/components/ui/Button';
import Header from '@/components/ui/Header';
import ProtectedRoute from '@/components/ProtectedRoute';
import { useAuth } from '@/contexts/AuthContext';

interface Task {
  id: string;
  title: string;
  description?: string;
  completed: boolean;
  createdAt: string;
  updatedAt: string;
}

const TaskListPage = () => {
  const [tasks, setTasks] = useState<Task[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    fetchTasks();
  }, []);

  const fetchTasks = async () => {
    try {
      setLoading(true);
      const { user } = useAuth();
      if (user) {
        const data = await taskAPI.getAll(user.id);
        setTasks(data.tasks || data);
        setError(null);
      }
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to fetch tasks');
    } finally {
      setLoading(false);
    }
  };

  const { user } = useAuth();

  const handleDelete = async (id: string) => {
    if (window.confirm('Are you sure you want to delete this task?')) {
      try {
        await taskAPI.delete(user.id, id);
        setTasks(tasks.filter(task => task.id !== id));
      } catch (err) {
        setError(err instanceof Error ? err.message : 'Failed to delete task');
      }
    }
  };

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-xl">Loading tasks...</div>
      </div>
    );
  }

  return (
    <ProtectedRoute>
      <div className="min-h-screen bg-slate-50">
        <Header title="Todo App" showAuthLinks={false} />
        <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
          <div className="flex flex-col sm:flex-row justify-between items-start sm:items-center mb-8 gap-4">
            <div>
              <h1 className="text-3xl font-bold text-indigo-600">Your Tasks</h1>
              <p className="text-slate-600 mt-2">Manage your tasks efficiently</p>
            </div>
            <Link href="/tasks/create">
              <Button>Create New Task</Button>
            </Link>
          </div>

          {error && (
            <div className="rounded-lg bg-red-50 p-4 mb-6 border border-red-200">
              <div className="text-sm text-red-700">{error}</div>
            </div>
          )}

          {tasks.length === 0 ? (
            <div className="text-center py-16 bg-white rounded-2xl shadow-sm border border-gray-200">
              <div className="mx-auto h-16 w-16 rounded-full bg-indigo-100 flex items-center justify-center mb-6">
                <svg xmlns="http://www.w3.org/2000/svg" className="h-8 w-8 text-indigo-600" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2" />
                </svg>
              </div>
              <h3 className="text-xl font-medium text-slate-800">No tasks yet</h3>
              <p className="mt-2 text-slate-500">Get started by creating a new task.</p>
              <div className="mt-6">
                <Link href="/tasks/create">
                  <Button>Create Your First Task</Button>
                </Link>
              </div>
            </div>
          ) : (
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
              {tasks.map((task) => (
                <div key={task.id} className="bg-white rounded-2xl shadow-sm border border-gray-200 overflow-hidden transition-all duration-300 hover:shadow-lg">
                  <TaskCard
                    id={task.id}
                    title={task.title}
                    description={task.description}
                    completed={task.completed}
                    createdAt={task.createdAt}
                    updatedAt={task.updatedAt}
                    onToggle={(id, completed) => {
                      setTasks(tasks.map(t =>
                        t.id === id ? {...t, completed} : t
                      ));
                    }}
                  />
                  <div className="px-4 pb-4 flex justify-between">
                    <Link href={`/tasks/${task.id}/edit`}>
                      <Button variant="secondary" size="sm">Edit</Button>
                    </Link>
                    <Button
                      variant="danger"
                      size="sm"
                      onClick={() => handleDelete(task.id)}
                    >
                      Delete
                    </Button>
                  </div>
                </div>
              ))}
            </div>
          )}
        </main>
      </div>
    </ProtectedRoute>
  );
};

export default TaskListPage;