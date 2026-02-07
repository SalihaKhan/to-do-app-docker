'use client';

import { useTheme } from '@/contexts/ThemeContext';

export default function ThemeTestPage() {
  const { theme, toggleTheme } = useTheme();

  return (
    <div className="container mx-auto p-8">
      <h1 className="text-3xl font-bold mb-6">Theme Test Page</h1>
      
      <div className="mb-6 p-4 bg-background-muted rounded-lg">
        <p className="text-lg">Current theme: <strong>{theme}</strong></p>
      </div>
      
      <button
        onClick={toggleTheme}
        className="px-4 py-2 bg-primary text-primary-foreground rounded-lg hover:bg-primary-accent transition-colors duration-300"
      >
        Toggle Theme
      </button>
      
      <div className="mt-8 grid grid-cols-1 md:grid-cols-2 gap-6">
        <div className="p-6 card rounded-lg shadow-md">
          <h2 className="text-xl font-semibold mb-4">Card Component</h2>
          <p className="text-foreground">
            This card demonstrates how content appears in both themes. 
            Notice how the background and text colors change when you toggle the theme.
          </p>
        </div>
        
        <div className="p-6 card rounded-lg shadow-md">
          <h2 className="text-xl font-semibold mb-4">Another Card</h2>
          <p className="text-foreground">
            This card also adapts to the current theme. The background and text colors 
            adjust automatically based on whether dark mode is active.
          </p>
        </div>
      </div>
      
      <div className="mt-8">
        <h3 className="text-lg font-medium mb-4">Input Field Example</h3>
        <input 
          type="text" 
          placeholder="Sample input field" 
          className="input w-full max-w-xs"
        />
      </div>
    </div>
  );
}