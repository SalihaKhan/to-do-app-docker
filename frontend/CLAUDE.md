# Frontend Development Guidelines

## Project Structure
- `app/` - Contains Next.js App Router pages and layouts
- `components/` - Reusable UI components
- `contexts/` - React Context providers for state management
- `lib/` - Utility functions and shared libraries
- `styles/` - Global styles and Tailwind configuration

## Technologies Used
- Next.js 14+ with App Router
- TypeScript
- Tailwind CSS
- React Hooks
- Client-side and server-side rendering patterns

## Coding Standards

### Component Development
- Use TypeScript interfaces for all props
- Follow the container/presentational component pattern
- Implement proper error boundaries
- Use React.memo for performance optimization where appropriate

### Styling
- Use Tailwind CSS utility classes
- Create reusable components with consistent design tokens
- Follow mobile-first responsive design principles
- Implement dark/light mode support

### State Management
- Use React Context for global state
- Use useState/useReducer for component-local state
- Implement proper loading/error states
- Follow consistent patterns for async operations

### API Integration
- Use fetch or axios for API calls
- Implement proper error handling
- Use React Query or SWR for server state management
- Handle authentication headers consistently

### Accessibility
- Implement semantic HTML
- Use proper ARIA attributes
- Ensure keyboard navigation support
- Follow WCAG guidelines

## File Naming Conventions
- Use PascalCase for React components
- Use camelCase for utility functions
- Use kebab-case for CSS class names
- Use index.tsx for route components