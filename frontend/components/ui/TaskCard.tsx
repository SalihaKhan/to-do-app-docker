import React from 'react';
import Link from 'next/link';
import { taskAPI } from '@/lib/api';
import { useAuth } from '@/contexts/AuthContext';

interface TaskCardProps {
  id: string;
  title: string;
  description?: string;
  completed: boolean;
  createdAt: string;
  updatedAt: string;
  onToggle?: (id: string, completed: boolean) => void; // Callback to update parent component
}

const TaskCard: React.FC<TaskCardProps> = ({
  id,
  title,
  description,
  completed,
  createdAt,
  updatedAt,
  onToggle
}) => {
  const { user } = useAuth();

  const handleToggle = async () => {
    if (!user) return;

    try {
      const updatedTask = await taskAPI.toggleCompletion(user.id, id, !completed);
      if (onToggle) {
        onToggle(id, updatedTask.completed);
      }
    } catch (error) {
      console.error('Error toggling task completion:', error);
    }
  };

  return (
    <div className={`bg-white rounded-xl shadow-sm border border-gray-200 p-6 transition-all duration-300 hover:shadow-lg ${completed ? 'bg-emerald-50' : ''}`}>
      <div className="flex justify-between items-start">
        <div className="flex-1">
          <div className="flex items-start">
            <div className={`mr-3 flex-shrink-0 mt-1 ${completed ? 'text-emerald-500' : 'text-indigo-500'}`}>
              {completed ? (
                <svg xmlns="http://www.w3.org/2000/svg" className="h-5 w-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
                </svg>
              ) : (
                <svg xmlns="http://www.w3.org/2000/svg" className="h-5 w-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2" />
                </svg>
              )}
            </div>
            <div>
              <h3 className={`text-lg font-semibold ${completed ? 'line-through text-emerald-700' : 'text-slate-800'}`}>
                {title}
              </h3>
              {description && (
                <p className={`mt-2 ${completed ? 'text-emerald-600' : 'text-slate-600'}`}>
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
            className="h-5 w-5 text-indigo-600 rounded border-gray-300 focus:ring-indigo-500 cursor-pointer"
          />
          <span className={`ml-2 px-2.5 py-0.5 rounded-full text-xs font-medium ${completed ? 'bg-emerald-100 text-emerald-800' : 'bg-slate-100 text-slate-800'}`}>
            {completed ? 'Completed' : 'Pending'}
          </span>
        </div>
      </div>
      <div className="mt-4 flex justify-between items-center pt-4 border-t border-gray-100">
        <div className="text-sm text-slate-500">
          Created: {new Date(createdAt).toLocaleDateString()}
        </div>
        <Link
          href={`/tasks/${id}`}
          className="text-indigo-600 hover:text-indigo-800 text-sm font-medium transition-colors"
        >
          View Details
        </Link>
      </div>
    </div>
  );
};

export default TaskCard;