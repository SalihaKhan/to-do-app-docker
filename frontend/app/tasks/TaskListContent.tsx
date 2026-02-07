'use client';

import { useState, useEffect, useMemo, useCallback } from 'react';
import Link from 'next/link';
import { useSearchParams } from 'next/navigation';
import { taskAPI } from '@/lib/api';
import TaskCard from '@/components/tasks/TaskCard';
import TaskFilters from '@/components/tasks/TaskFilters';
import TaskList from '@/components/tasks/TaskList';
import TaskSkillChat from '@/components/tasks/TaskSkillChat';
import Button from '@/components/shared/Button';
import ProtectedRoute from '@/components/ProtectedRoute';
import { useAuth } from '@/contexts/AuthContext';

interface Task {
  id: string;
  title: string;
  description?: string;
  status: string;
  priority: string;
  due_date?: Date;
  user_id: string;
  category_id?: string;
  created_at: string;
  updated_at: string;
}

const TaskListContent = () => {
  const [tasks, setTasks] = useState<Task[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const searchParams = useSearchParams();

  // Initialize filters from URL params
  const initialStatus = (searchParams.get('status') as 'all' | 'active' | 'completed' | 'high' | 'medium' | 'low') || 'all';
  const initialSort = (searchParams.get('sort') as 'created_desc' | 'created_asc' | 'title_asc' | 'title_desc') || 'created_desc';
  const initialSearch = searchParams.get('search') || '';

  const [filters, setFilters] = useState({
    status: initialStatus,
    sort: initialSort,
    search: initialSearch
  });

  // Update filters when URL params change
  useEffect(() => {
    const urlStatus = (searchParams.get('status') as 'all' | 'active' | 'completed' | 'high' | 'medium' | 'low') || 'all';
    const urlSort = (searchParams.get('sort') as 'created_desc' | 'created_asc' | 'title_asc' | 'title_desc') || 'created_desc';
    const urlSearch = searchParams.get('search') || '';

    setFilters(prevFilters => {
      // Only update if the URL params actually differ from current state
      if (prevFilters.status !== urlStatus || prevFilters.sort !== urlSort || prevFilters.search !== urlSearch) {
        return {
          status: urlStatus,
          sort: urlSort,
          search: urlSearch
        };
      }
      return prevFilters;
    });
  }, [searchParams]);

  useEffect(() => {
    fetchTasks();
  }, []); // Only fetch once on mount, not when filters change

  const fetchTasks = async () => {
    try {
      setLoading(true);
      const data = await taskAPI.getAll();
      setTasks(data);
      setError(null);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Failed to fetch tasks');
    } finally {
      setLoading(false);
    }
  };

  const handleFilterChange = useCallback((newFilters: {
    status: 'all' | 'active' | 'completed' | 'high' | 'medium' | 'low';
    sort: 'created_desc' | 'created_asc' | 'title_asc' | 'title_desc';
    search: string;
  }) => {
    setFilters(newFilters);
  }, []);

  // Apply filters and sorting to tasks
  const filteredAndSortedTasks = useMemo(() => {
    let result = [...tasks];

    // Apply status filter
    if (filters.status !== 'all') {
      switch (filters.status) {
        case 'active':
          result = result.filter(task => task.status !== 'completed');
          break;
        case 'completed':
          result = result.filter(task => task.status === 'completed');
          break;
        case 'high':
          result = result.filter(task => task.priority.toLowerCase() === 'high');
          break;
        case 'medium':
          result = result.filter(task => task.priority.toLowerCase() === 'medium');
          break;
        case 'low':
          result = result.filter(task => task.priority.toLowerCase() === 'low');
          break;
      }
    }

    // Apply search filter
    if (filters.search) {
      const searchTerm = filters.search.toLowerCase();
      result = result.filter(task =>
        task.title.toLowerCase().includes(searchTerm) ||
        (task.description && task.description.toLowerCase().includes(searchTerm))
      );
    }

    // Apply sorting
    switch (filters.sort) {
      case 'created_asc':
        result.sort((a, b) => new Date(a.created_at).getTime() - new Date(b.created_at).getTime());
        break;
      case 'created_desc':
        result.sort((a, b) => new Date(b.created_at).getTime() - new Date(a.created_at).getTime());
        break;
      case 'title_asc':
        result.sort((a, b) => a.title.localeCompare(b.title));
        break;
      case 'title_desc':
        result.sort((a, b) => b.title.localeCompare(a.title));
        break;
    }

    return result;
  }, [tasks, filters.status, filters.sort, filters.search]);

  const { user } = useAuth();

  const handleDelete = async (id: string) => {
    // Optimistic UI: immediately remove from UI
    setTasks(tasks.filter(task => task.id !== id));

    try {
      await taskAPI.delete(id);
    } catch (err) {
      // If API call fails, revert the optimistic update
      setError(err instanceof Error ? err.message : 'Failed to delete task');
      // Refetch tasks to restore the deleted task if the API call failed
      fetchTasks();
    }
  };

  if (loading) {
    return (
      <div className="min-h-[calc(100vh-128px)] flex items-center justify-center">
        Loading tasks...
      </div>
    );
  }

  return (
    <ProtectedRoute>
      <div className="min-h-[calc(100vh-128px)]">
        <div className="mb-8">
          <h1 className="heading-primary">Your Tasks</h1>
          <p className="text-body mt-2">Manage your tasks efficiently</p>
        </div>

        <TaskFilters onFilterChange={handleFilterChange} />

        {error && (
          <div className="card mb-6 animate-fadeInUp">
            <div className="text-sm text-error">{error}</div>
          </div>
        )}

        {filteredAndSortedTasks.length === 0 ? (
          <div className="text-center py-16 card">
            <div className="mx-auto h-16 w-16 rounded-full bg-slate-800 flex items-center justify-center mb-6">
              <svg xmlns="http://www.w3.org/2000/svg" className="h-8 w-8 text-indigo-500" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2" />
              </svg>
            </div>
            <h3 className="heading-tertiary">
              {filters.search ? 'No tasks match your search' : 'No tasks found'}
            </h3>
            <p className="mt-2 text-body">
              {filters.status === 'all' && !filters.search
                ? 'Get started by creating a new task.'
                : `No ${filters.status} tasks found${filters.search ? ` matching "${filters.search}"` : ''}.`}
            </p>
            <div className="mt-6">
              <Link href="/tasks/create">
                <Button variant="primary">Create New Task</Button>
              </Link>
            </div>
          </div>
        ) : (
          <TaskList
            tasks={filteredAndSortedTasks}
            onToggle={(id, completed) => {
              setTasks(prevTasks => prevTasks.map(t =>
                t.id === id ? {...t, status: completed ? 'completed' : 'pending'} : t
              ));
            }}
            onDelete={handleDelete}
          />
        )}

        {/* Task Skill Chat Interface */}
        <div className="mt-12 card p-6">
          <h2 className="heading-secondary mb-4">Ask me to manage your tasks</h2>
          <p className="text-body mb-4">Use natural language to add, list, update, or delete tasks</p>
          <div className="h-80">
            <TaskSkillChat onTaskUpdate={fetchTasks} />
          </div>
        </div>
      </div>
    </ProtectedRoute>
  );
};

export default TaskListContent;