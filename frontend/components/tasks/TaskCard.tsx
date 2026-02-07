import React, { useState } from 'react';
import Link from 'next/link';
import { taskAPI } from '@/lib/api';
import { useAuth } from '@/contexts/AuthContext';
import ConfirmationDialog from '@/components/shared/ConfirmationDialog';
import Badge from '@/components/shared/Badge';
import Button from '@/components/shared/Button';

interface TaskCardProps {
  id: string;
  title: string;
  description?: string;
  completed: boolean;
  priority: string; // Add priority property
  createdAt: string;
  updatedAt: string;
  onToggle?: (id: string, completed: boolean) => void; // Callback to update parent component
  onDelete?: (id: string) => void; // Callback to handle deletion in parent component
  isDeleting?: boolean;
}

const TaskCard: React.FC<TaskCardProps> = ({
  id,
  title,
  description,
  completed,
  priority,
  createdAt,
  updatedAt,
  onToggle,
  onDelete
}) => {
  const { user } = useAuth();

  const [isDeleting, setIsDeleting] = useState(false);
  const [isCompleting, setIsCompleting] = useState(false);
  const [showDeleteDialog, setShowDeleteDialog] = useState(false);

  const handleDelete = async () => {
    setShowDeleteDialog(true);
  };

  const confirmDelete = async () => {
    setShowDeleteDialog(false);
    setIsDeleting(true);

    // Optimistic UI: immediately remove from UI
    if (onDelete) {
      onDelete(id);
    }

    try {
      // Attempt to delete from backend
      await taskAPI.delete(id);
    } catch (error) {
      // If API call fails, revert the optimistic update
      console.error('Error deleting task:', error);
      // Since we don't have a way to revert the optimistic update from here,
      // we'll rely on the parent component to refetch the data if needed
    }
  };

  const cancelDelete = () => {
    setShowDeleteDialog(false);
  };

  const handleToggle = async () => {
    if (!user) return;

    // Optimistic UI: immediately update the UI
    if (onToggle) {
      onToggle(id, !completed);
    }

    try {
      // Set the completing state to trigger animation
      if (!completed) {
        setIsCompleting(true);
        // Reset the completing state after animation completes
        setTimeout(() => setIsCompleting(false), 300);
      }

      // Convert boolean to status string for the API
      const taskData = { completed: !completed };
      const updatedTask = await taskAPI.toggleCompletion(id, taskData);
      // The API call succeeded, so the UI is already in sync
    } catch (error) {
      // If API call fails, revert the optimistic update
      console.error('Error toggling task completion:', error);
      if (onToggle) {
        onToggle(id, completed); // Revert to original state
      }
      // Reset the completing state if there's an error
      setIsCompleting(false);
    }
  };

  // Determine priority styling with consistent design system
  const getPriorityStyles = (priority: string) => {
    switch (priority.toLowerCase()) {
      case 'high':
        return 'border-l-4 border-rose-500';
      case 'medium':
        return 'border-l-4 border-cyan-500';
      case 'low':
        return 'border-l-4 border-emerald-500';
      default:
        return 'border-l-4 border-slate-600'; // Default for no priority
    }
  };

  // Determine priority badge styling
  const getPriorityBadgeStyles = (priority: string) => {
    switch (priority.toLowerCase()) {
      case 'high':
        return 'bg-rose-500/20 text-rose-400 border border-rose-500/30';
      case 'medium':
        return 'bg-cyan-500/20 text-cyan-400 border border-cyan-500/30';
      case 'low':
        return 'bg-emerald-500/20 text-emerald-400 border border-emerald-500/30';
      default:
        return 'bg-slate-800 text-slate-400 border border-slate-600';
    }
  };

  return (
    <div
      className={`card hover-elevate transition-medium ${isDeleting ? 'animate-fadeOutDown' : ''} ${isCompleting ? 'ring-2 ring-emerald-400/40 animate-pulse' : ''} ${completed ? 'opacity-subtle' : ''}`}
      role="article"
      aria-label={`Task: ${title}, ${completed ? 'completed' : 'pending'}, priority ${priority}`}
    >
      <div className="flex justify-between items-start">
        <div className="flex-1">
          <div className="flex items-start">
            <div className={`mr-3 flex-shrink-0 mt-1 transition-colors duration-200 ease-in-out ${completed ? 'text-rose-500' : 'text-indigo-500'}`} aria-hidden="true">
              {completed ? (
                <svg xmlns="http://www.w3.org/2000/svg" className="h-5 w-5 transition-colors duration-200 ease-in-out" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
                </svg>
              ) : (
                <svg xmlns="http://www.w3.org/2000/svg" className="h-5 w-5 transition-colors duration-200 ease-in-out" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2" />
                </svg>
              )}
            </div>
            <div>
              <div className="flex items-center gap-2">
                <h3 className={`text-lg font-medium transition-all duration-200 ease-in-out ${completed ? 'line-through opacity-subtle text-slate-400' : 'text-slate-100'}`}>
                  {title}
                </h3>
                <Badge
                  variant={
                    priority.toLowerCase() === 'high' ? 'error' :
                    priority.toLowerCase() === 'medium' ? 'warning' :
                    priority.toLowerCase() === 'low' ? 'success' : 'secondary'
                  }
                >
                  {priority}
                </Badge>
              </div>
              {description && (
                <p className={`mt-2 text-sm transition-all duration-200 ease-in-out ${completed ? 'text-slate-400' : 'text-slate-300'}`}>
                  {description}
                </p>
              )}
            </div>
          </div>
        </div>
        <div className="flex items-center ml-4">
          <input
            type="checkbox"
            checked={completed}
            onChange={handleToggle}
            className={`h-5 w-5 rounded border-slate-600 focus:ring-indigo-500 cursor-pointer transition-all duration-200 ease-in-out bg-slate-800 ${completed ? 'text-emerald-500' : 'text-indigo-500'}`}
            aria-label={completed ? `Mark task "${title}" as incomplete` : `Mark task "${title}" as complete`}
          />
        </div>
      </div>
      <div className="flex justify-between items-center pt-4 border-t border-slate-700/50 mt-4 transition-colors duration-200 ease-in-out">
        <div className="text-xs text-slate-400 transition-colors duration-200 ease-in-out">
          Created: {new Date(createdAt).toLocaleDateString()}
        </div>
        <div className="flex space-x-2">
          <Button
            onClick={handleToggle}
            variant={completed ? 'outline' : 'primary'}
            size="sm"
            className={completed ? 'text-rose-400 hover:text-rose-300' : ''}
          >
            {completed ? 'Undo' : 'Complete'}
          </Button>
          <Link
            href={`/tasks/${id}/edit`}
            className="w-auto"
          >
            <Button variant="outline" size="sm">
              Edit
            </Button>
          </Link>
          <Button
            onClick={handleDelete}
            variant="ghost"
            size="sm"
            className="text-rose-400 hover:text-rose-300"
          >
            Delete
          </Button>
        </div>
      </div>
      <ConfirmationDialog
        isOpen={showDeleteDialog}
        title="Delete Task"
        message="Are you sure you want to delete this task? This action cannot be undone."
        confirmText="Delete"
        cancelText="Cancel"
        confirmButtonType="danger"
        onConfirm={confirmDelete}
        onCancel={cancelDelete}
      />
    </div>
  );
};

export default TaskCard;