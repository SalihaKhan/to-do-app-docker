import React from 'react';

interface InputProps extends React.InputHTMLAttributes<HTMLInputElement | HTMLTextAreaElement | HTMLInputElement> {
  label?: string;
  error?: string;
  as?: 'input' | 'textarea' | 'checkbox';
  rows?: number;
}

const Input: React.FC<InputProps> = ({ label, error, className = '', as = 'input', rows = 3, id, ...props }) => {
  const inputId = id || `input-${Math.random().toString(36).substr(2, 9)}`;

  // Base classes for all input types
  const baseClasses = `rounded-lg border ${error ? 'border-rose-500' : 'border-slate-600'} text-sm ring-offset-white file:border-0 file:bg-transparent file:text-sm file:font-medium placeholder:text-slate-400 focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 disabled:cursor-not-allowed disabled:opacity-50 transition-all duration-200 ease-in-out shadow-sm ${className}`;

  // Specific classes for different input types
  const inputClasses = as === 'textarea'
    ? `${baseClasses} w-full px-4 py-3 bg-slate-900 text-slate-100`
    : as === 'checkbox'
      ? `${baseClasses} h-5 w-5 text-indigo-500 rounded border-slate-600 focus:ring-indigo-500 bg-slate-800`
      : `${baseClasses} w-full h-12 px-4 bg-slate-900 text-slate-100`;

  return (
    <div className={as === 'checkbox' ? 'flex items-center' : 'w-full'}>
      {as === 'checkbox' ? (
        <>
          <input
            id={inputId}
            type="checkbox"
            className={inputClasses}
            aria-invalid={!!error}
            aria-describedby={error ? `${inputId}-error` : undefined}
            {...props as React.InputHTMLAttributes<HTMLInputElement>}
          />
          {label && (
            <label htmlFor={inputId} className="ml-3 block text-sm text-slate-400 transition-colors duration-200 ease-in-out">
              {label}
            </label>
          )}
        </>
      ) : (
        <>
          {label && (
            <label htmlFor={inputId} className="block text-sm font-medium text-slate-300 mb-2">
              {label}
            </label>
          )}
          {as === 'textarea' ? (
            <textarea
              id={inputId}
              className={`input ${inputClasses}`}
              rows={rows}
              aria-invalid={!!error}
              aria-describedby={error ? `${inputId}-error` : undefined}
              {...props as React.TextareaHTMLAttributes<HTMLTextAreaElement>}
            />
          ) : (
            <input
              id={inputId}
              className={`input ${inputClasses}`}
              aria-invalid={!!error}
              aria-describedby={error ? `${inputId}-error` : undefined}
              {...props as React.InputHTMLAttributes<HTMLInputElement>}
            />
          )}
        </>
      )}
      {error && (
        <p id={`${inputId}-error`} className={`mt-2 text-sm text-error ${as === 'checkbox' ? 'ml-8' : ''}`} role="alert">
          {error}
        </p>
      )}
    </div>
  );
};

export default Input;