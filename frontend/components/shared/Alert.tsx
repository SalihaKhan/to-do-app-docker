import React from 'react';
import Button from './Button';

interface AlertProps {
  type: 'success' | 'error' | 'warning' | 'info';
  message: string;
  onClose?: () => void;
}

const Alert: React.FC<AlertProps> = ({ type, message, onClose }) => {
  const typeClasses = {
    success: 'bg-green-100 border-green-400 text-green-700',
    error: 'bg-red-100 border-red-400 text-red-700',
    warning: 'bg-yellow-100 border-yellow-400 text-yellow-700',
    info: 'bg-blue-100 border-blue-400 text-blue-700',
  };

  return (
    <div
      className={`card p-4 mb-4 ${type === 'error' ? 'bg-rose-500/10 border-rose-500' : type === 'success' ? 'bg-emerald-500/10 border-emerald-500' : type === 'warning' ? 'bg-amber-500/10 border-amber-500' : 'bg-blue-500/10 border-blue-500'}`}
      role="alert"
      aria-live="assertive"
      aria-atomic="true"
    >
      <div className="flex justify-between items-start">
        <span className={`block sm:inline ${type === 'error' ? 'text-error' : type === 'success' ? 'text-success' : type === 'warning' ? 'text-amber-400' : 'text-blue-400'}`}>{message}</span>
        {onClose && (
          <Button
            onClick={onClose}
            variant="ghost"
            size="sm"
            className="ml-4 text-slate-400 hover:text-slate-200 p-1 rounded-full"
            aria-label="Close alert"
          >
            <svg
              className="w-5 h-5 fill-current"
              xmlns="http://www.w3.org/2000/svg"
              viewBox="0 0 20 20"
              focusable="false"
            >
              <title>Close</title>
              <path d="M14.348 14.849a1.2 1.2 0 0 1-1.697 0L10 11.819l-2.651 3.029a1.2 1.2 0 1 1-1.697-1.697l2.758-3.15-2.759-3.152a1.2 1.2 0 1 1 1.697-1.697L10 8.183l2.651-3.031a1.2 1.2 0 1 1 1.697 1.697l-2.758 3.152 2.758 3.15a1.2 1.2 0 0 1 0 1.698z" />
            </svg>
          </Button>
        )}
      </div>
    </div>
  );
};

export default Alert;