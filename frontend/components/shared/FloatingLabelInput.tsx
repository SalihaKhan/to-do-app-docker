import React, { useState, useRef } from 'react';

interface FloatingLabelInputProps extends React.InputHTMLAttributes<HTMLInputElement | HTMLTextAreaElement> {
  label: string;
  error?: string;
  as?: 'input' | 'textarea';
  rows?: number;
}

const FloatingLabelInput: React.FC<FloatingLabelInputProps> = ({
  label,
  error,
  className = '',
  as = 'input',
  rows = 3,
  id,
  ...props
}) => {
  const [hasValue, setHasValue] = useState(props.value ? true : false);
  const inputRef = useRef<HTMLInputElement | HTMLTextAreaElement>(null);

  // Generate a unique ID if none is provided
  const inputId = id || `floating-input-${Math.random().toString(36).substr(2, 9)}`;

  const handleFocus = (e: React.FocusEvent<HTMLInputElement | HTMLTextAreaElement>) => {
    if (props.onFocus) props.onFocus(e);
  };

  const handleBlur = (e: React.FocusEvent<HTMLInputElement | HTMLTextAreaElement>) => {
    setHasValue(!!e.target.value);
    if (props.onBlur) props.onBlur(e);
  };

  const handleChange = (e: React.ChangeEvent<HTMLInputElement | HTMLTextAreaElement>) => {
    setHasValue(!!e.target.value);
    if (props.onChange) props.onChange(e);
  };

  const baseClasses = `w-full rounded-lg border ${
    error ? 'border-rose-500' : 'border-slate-600'
  } bg-slate-900 text-slate-100 text-sm ring-offset-white file:border-0 file:bg-transparent file:text-sm file:font-medium placeholder:text-slate-400 focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 disabled:cursor-not-allowed disabled:opacity-50 transition-all duration-200 ease-in-out shadow-sm peer ${
    className
  }`;

  const inputClasses = as === 'textarea'
    ? `${baseClasses} px-4 pt-6 pb-2`
    : `${baseClasses} h-12 px-4 pt-5 pb-2`;

  // Determine if the label should float based on focus, value, or if the input has been interacted with
  const shouldFloat = hasValue || (inputRef.current && inputRef.current === document.activeElement);

  return (
    <div className="relative w-full">
      {as === 'textarea' ? (
        <textarea
          ref={inputRef as React.Ref<HTMLTextAreaElement>}
          id={inputId}
          className={`input ${inputClasses}`}
          rows={rows}
          placeholder=" "
          onFocus={handleFocus}
          onBlur={handleBlur}
          onChange={handleChange}
          aria-invalid={!!error}
          aria-describedby={error ? `${inputId}-error` : undefined}
          {...props as React.TextareaHTMLAttributes<HTMLTextAreaElement>}
        />
      ) : (
        <input
          ref={inputRef as React.Ref<HTMLInputElement>}
          id={inputId}
          className={`input ${inputClasses}`}
          placeholder=" "
          onFocus={handleFocus}
          onBlur={handleBlur}
          onChange={handleChange}
          aria-invalid={!!error}
          aria-describedby={error ? `${inputId}-error` : undefined}
          {...props as React.InputHTMLAttributes<HTMLInputElement>}
        />
      )}

      <label
        htmlFor={inputId}
        className={`absolute left-3 top-3 text-sm text-slate-400 pointer-events-none transition-all duration-200 ease-out ${
          shouldFloat
            ? 'top-1.5 scale-75 text-indigo-400 text-xs'
            : 'top-3.5 text-sm scale-100 text-slate-400'
        } ${error ? 'text-rose-500' : ''}`}
      >
        {label}
      </label>

      {error && (
        <p
          id={`${inputId}-error`}
          className="mt-2 text-sm text-error"
          role="alert"
        >
          {error}
        </p>
      )}
    </div>
  );
};

export default FloatingLabelInput;