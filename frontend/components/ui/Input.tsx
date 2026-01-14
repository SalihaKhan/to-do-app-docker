import React from 'react';

interface InputProps extends React.InputHTMLAttributes<HTMLInputElement | HTMLTextAreaElement> {
  label?: string;
  error?: string;
  as?: 'input' | 'textarea';
  rows?: number;
}

const Input: React.FC<InputProps> = ({ label, error, className = '', as = 'input', rows = 3, ...props }) => {
  const baseClasses = `w-full rounded-lg border ${error ? 'border-red-500' : 'border-slate-300'} bg-white text-sm ring-offset-white file:border-0 file:bg-transparent file:text-sm file:font-medium placeholder:text-slate-400 focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 disabled:cursor-not-allowed disabled:opacity-50 transition-colors shadow-sm focus:shadow-md ${className}`;

  const inputClasses = as === 'textarea'
    ? `${baseClasses} px-4 py-3`
    : `${baseClasses} h-12 px-4`;

  return (
    <div className="w-full">
      {label && (
        <label className="block text-sm font-medium text-slate-700 mb-2">
          {label}
        </label>
      )}
      {as === 'textarea' ? (
        <textarea
          className={inputClasses}
          rows={rows}
          {...props as React.TextareaHTMLAttributes<HTMLTextAreaElement>}
        />
      ) : (
        <input
          className={inputClasses}
          {...props as React.InputHTMLAttributes<HTMLInputElement>}
        />
      )}
      {error && <p className="mt-2 text-sm text-red-600">{error}</p>}
    </div>
  );
};

export default Input;