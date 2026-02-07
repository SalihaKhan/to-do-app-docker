# Todo Chatbot Integration Guide

## Overview
This document explains how to integrate the task-focused chatbot UI into your existing Todo web application. The chatbot is designed to feel like a task assistant rather than a generic chatbot, with a floating button that opens a modal chat interface.

## Components

### TodoChatbot Component
The main component consists of:
- Floating chat button that appears on all pages
- Modal chat interface with message bubbles
- Input field for natural language task commands
- Loading indicators and error states
- Connection to the backend API

## Integration Steps

### 1. Install Dependencies
Make sure your project has React installed:
```bash
npm install react react-dom
```

### 2. Add Component Files
Place the following files in your project:
- `frontend/components/TodoChatbot.jsx` - The main React component
- `frontend/components/TodoChatbot.css` - Styles for the chatbot

### 3. Import and Use the Component
In your main application layout (e.g., `App.jsx` or `Layout.jsx`):

```jsx
import React from 'react';
import TodoChatbot from './components/TodoChatbot';

function App() {
  // Get user info from your auth context/state
  const userId = 'user-123'; // Replace with actual user ID
  const userName = 'John';   // Replace with actual user name

  return (
    <div className="app">
      {/* Your existing app content */}
      
      {/* Chatbot component - will appear on all pages */}
      <TodoChatbot userId={userId} userName={userName} />
    </div>
  );
}

export default App;
```

### 4. API Endpoint
The component connects to the backend via:
- **Endpoint**: `POST /api/{user_id}/chat`
- **Request Body**: `{ "message": "user's natural language command" }`
- **Response**: `{ "response": "assistant's response" }`

### 5. Styling Considerations
The component uses Tailwind-inspired classes but has its own CSS file. You may need to adjust colors to match your existing theme by modifying the CSS variables in `TodoChatbot.css`.

## Features

### Floating Chat Button
- Fixed position at bottom-right of screen
- Smooth hover animations
- Accessible with proper ARIA labels

### Chat Interface
- Clean message bubbles for user and assistant
- Timestamps on messages
- Loading indicators when waiting for responses
- Error handling with user-friendly messages

### Responsive Design
- Works on mobile, tablet, and desktop
- Adapts layout based on screen size
- Touch-friendly elements

### Accessibility
- Proper ARIA attributes
- Keyboard navigation support
- Screen reader friendly
- Respects user preferences (reduced motion, high contrast)

## Customization

### Colors
Modify the primary color by changing the `#4f46e5` values in the CSS to match your brand colors.

### Placeholder Text
Update the input placeholder text to match your app's voice:
```jsx
placeholder="Ask me to add, list, or manage your tasks..."
```

### Animation Timing
Adjust animation speeds in the CSS file if needed for performance or preference.

## Error Handling
The component handles various error states:
- Network errors when connecting to the API
- Server errors (non-200 responses)
- Invalid responses from the backend

Error messages are displayed to the user in a user-friendly way without exposing technical details.

## Security Considerations
- The component uses the logged-in user's context via the `userId` prop
- All API requests include the user ID in the URL
- No sensitive information is stored in the component