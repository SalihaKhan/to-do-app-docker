# UI Components Specification

## Overview
This specification defines the reusable UI components for the Todo Web App frontend. These components will be used across multiple pages to ensure consistency and maintainability.

## Components

### 1. Task Card
**Purpose:** Display a summary of a task in list views
**Props:**
- `task`: Task object with id, title, description, status, createdAt
- `onClick`: Function to call when card is clicked (for navigation)

**Content:**
- Task title (prominent display)
- Task description (truncated if too long)
- Status indicator (visual badge for pending/in-progress/completed)
- Creation date
- Visual affordances for interaction (hover, focus states)

**Styling:**
- Clean, card-based design with subtle shadow
- Different colors for different statuses
- Responsive layout that works in grid or list views

### 2. Task Form
**Purpose:** Provide form for creating and editing tasks
**Props:**
- `initialData`: Optional task object to pre-fill form for editing
- `onSubmit`: Function to call with form data when submitted
- `onCancel`: Function to call when cancel button is clicked

**Content:**
- Title input field (required, 1-200 characters)
- Description textarea (optional, max 1000 characters)
- Status dropdown (pending, in-progress, completed)
- "Save Task" button
- "Cancel" button
- Validation error messages below each field

**Styling:**
- Clean, accessible form layout
- Clear visual feedback for validation errors
- Consistent spacing and alignment

### 3. Button Component
**Purpose:** Reusable button with consistent styling
**Props:**
- `variant`: "primary", "secondary", "danger", "ghost"
- `size`: "sm", "md", "lg"
- `disabled`: Boolean to disable the button
- `onClick`: Function to call when clicked
- `children`: Content to display inside the button

**Styling:**
- Consistent color scheme across the app
- Visual feedback for hover, active, and disabled states
- Appropriate sizing for different use cases

### 4. Input Component
**Purpose:** Reusable text input with consistent styling and validation
**Props:**
- `label`: Label text for the input
- `type`: Input type (text, email, password, etc.)
- `value`: Current value of the input
- `onChange`: Function to call when value changes
- `error`: Error message to display (if any)
- `required`: Whether the field is required

**Styling:**
- Consistent border, padding, and font styles
- Visual indication of errors
- Focus states for accessibility

### 5. Header Component
**Purpose:** Consistent header across authenticated pages
**Props:**
- `title`: Page title to display in header
- `onLogout`: Function to call when logout button is clicked

**Content:**
- Page title
- User profile/logout button (top-right)
- App logo/branding (top-left)

**Styling:**
- Fixed position at top of page
- Consistent background and text colors
- Responsive design for mobile

### 6. Navigation Component
**Purpose:** Main navigation for the application
**Props:**
- `currentUser`: User object for personalized navigation

**Content:**
- Links to main sections (Tasks, Profile, etc.)
- User profile dropdown (mobile view)

**Styling:**
- Sidebar on desktop, bottom navigation or hamburger menu on mobile
- Active state highlighting
- Consistent with overall app design

### 7. Loading Spinner
**Purpose:** Indicate loading state to users
**Props:**
- `size`: "sm", "md", "lg"
- `fullScreen`: Whether to cover entire screen or just container

**Styling:**
- Animated spinner with app colors
- Appropriate sizing options
- Full-screen overlay option for page-level loading

### 8. Alert/Notification Component
**Purpose:** Display success, error, warning, or info messages
**Props:**
- `type`: "success", "error", "warning", "info"
- `message`: Text to display
- `onClose`: Function to call when alert is dismissed

**Styling:**
- Color-coded based on type
- Dismissible with X button
- Appropriate positioning (top-center or top-right)

## Design Principles
- Consistent spacing using a standard spacing scale (e.g., 0.25rem, 0.5rem, 1rem, etc.)
- Consistent color palette throughout all components
- Accessibility compliance (proper ARIA attributes, keyboard navigation)
- Responsive design that works on all screen sizes
- Clear visual hierarchy and typography
- Loading and error states for all interactive components