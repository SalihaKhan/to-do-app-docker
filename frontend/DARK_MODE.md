## Dark Mode Implementation

The application includes a comprehensive dark mode implementation that:

- Automatically detects the user's system preference for light/dark mode
- Allows users to manually toggle between themes
- Persists the user's theme choice in localStorage
- Provides smooth transitions between themes
- Includes accessible theme toggle controls with proper ARIA labels

### Technical Details

- Implemented using React Context API for state management
- Uses localStorage to persist user's theme preference
- Includes a ThemeProvider that wraps the application
- Features animated SVG icons for theme switching
- Follows accessibility best practices with proper contrast ratios

### Components

- `ThemeContext` - Manages theme state and provides toggle functionality
- `ThemeToggle` - Reusable component for theme switching
- `layout.tsx` - Includes theme initialization script to prevent flash of unstyled content

### CSS Classes

The implementation uses Tailwind's dark mode classes with the `class` strategy, meaning dark mode styles are applied when the `dark` class is present on an ancestor element.