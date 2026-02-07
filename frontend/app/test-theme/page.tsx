'use client';

import { useTheme } from '@/contexts/ThemeContext';

export default function ThemeTestPage() {
  const { theme, toggleTheme } = useTheme();

  return (
    <div className="container mx-auto p-8">
      <h1 className="text-3xl font-bold mb-6">Theme Test Page</h1>
      
      <div className="mb-6 p-4 bg-slate-200 dark:bg-slate-700 rounded-lg">
        <p className="text-lg">Current theme: <strong>{theme}</strong></p>
      </div>
      
      <button
        onClick={toggleTheme}
        className="px-4 py-2 bg-indigo-600 text-white rounded-lg hover:bg-indigo-700 transition-colors"
      >
        Toggle Theme
      </button>
      
      <div className="mt-8 grid grid-cols-1 md:grid-cols-2 gap-6">
        <div className="p-6 bg-white dark:bg-slate-800 rounded-lg shadow-md">
          <h2 className="text-xl font-semibold mb-4 text-gray-900 dark:text-slate-200">Light/Dark Cards</h2>
          <p className="text-gray-700 dark:text-slate-300">
            This card demonstrates how content appears in both themes. 
            Notice how the background and text colors change when you toggle the theme.
          </p>
        </div>
        
        <div className="p-6 bg-slate-100 dark:bg-slate-700 rounded-lg shadow-md">
          <h2 className="text-xl font-semibold mb-4 text-gray-900 dark:text-slate-200">Another Card</h2>
          <p className="text-gray-700 dark:text-slate-300">
            This card also adapts to the current theme. The background and text colors 
            adjust automatically based on whether dark mode is active.
          </p>
        </div>
      </div>
    </div>
  );
}