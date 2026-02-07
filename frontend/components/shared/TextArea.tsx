import React from 'react';

interface TextAreaProps extends React.TextareaHTMLAttributes<HTMLTextAreaElement> {
  label?: string;
  error?: string;
  helperText?: string;
  disabled?: boolean;
}

const TextArea: React.FC<TextAreaProps> = ({ 
  label, 
  error, 
  helperText, 
  disabled = false, 
  className = '', 
  ...props 
}) => {
  const baseClasses = `input ${className}`;
  
  return (
    <div className="w-full">
      {label && (
        <label className="block text-sm font-medium text-slate-300 mb-2">
          {label}
        </label>
      )}
      <textarea
        className={baseClasses}
        disabled={disabled}
        aria-invalid={!!error}
        aria-describedby={error ? `${props.id}-error` : undefined}
        {...props}
      />
      {(helperText || error) && (
        <p 
          id={error ? `${props.id}-error` : undefined}
          className={`mt-2 text-sm ${error ? 'text-error' : 'text-muted'}`}
        >
          {error || helperText}
        </p>
      )}
    </div>
  );
};

export default TextArea;