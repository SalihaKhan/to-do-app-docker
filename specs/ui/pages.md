# UI Pages Specification

## Overview
This specification defines the pages required for the Todo Web App frontend, including their purpose, content, and navigation flow.

## Pages

### 1. Login Page
**Path:** `/login`
**Purpose:** Allow existing users to log into their accounts
**Components:**
- Email input field
- Password input field
- Login button
- Link to Signup page
- "Forgot password" link (future enhancement)
- Error message display area
- App branding/header

**Behavior:**
- Validates email format
- Validates password is not empty
- On successful login, redirects to the Task List page
- Shows error messages for invalid credentials

### 2. Signup Page
**Path:** `/signup`
**Purpose:** Allow new users to create accounts
**Components:**
- Email input field
- Password input field
- Confirm password field
- Signup button
- Link to Login page
- Error message display area
- App branding/header

**Behavior:**
- Validates email format
- Validates password meets complexity requirements (min 8 chars, uppercase, lowercase, number)
- Validates password and confirm password match
- On successful signup, redirects to the Task List page
- Shows error messages for validation failures or duplicate email

### 3. Task List Page
**Path:** `/tasks`
**Purpose:** Display all tasks for the authenticated user
**Components:**
- Navigation header with logout button
- "Create New Task" button
- Task list (using Task Card component)
- Empty state message when no tasks exist
- Loading state while fetching tasks
- Error message display area

**Behavior:**
- Requires authentication - redirects to login if not authenticated
- Fetches and displays all tasks for the current user
- Allows filtering/sorting of tasks (future enhancement)
- Provides links to view/edit individual tasks

### 4. Task Create Page
**Path:** `/tasks/create`
**Purpose:** Allow users to create new tasks
**Components:**
- Navigation header with logout button
- Task Form component
- "Save Task" button
- "Cancel" button (returns to Task List)

**Behavior:**
- Requires authentication - redirects to login if not authenticated
- On successful creation, redirects to the Task List page
- Shows validation errors if form is invalid

### 5. Task Edit Page
**Path:** `/tasks/[id]/edit`
**Purpose:** Allow users to edit existing tasks
**Components:**
- Navigation header with logout button
- Task Form component (pre-filled with existing task data)
- "Save Task" button
- "Cancel" button (returns to Task Details)
- "Delete Task" button (with confirmation)

**Behavior:**
- Requires authentication - redirects to login if not authenticated
- Only allows editing tasks owned by the current user
- On successful update, redirects to the Task Details page
- On delete, redirects to the Task List page
- Shows validation errors if form is invalid

### 6. Task Details Page
**Path:** `/tasks/[id]`
**Purpose:** Display detailed information about a specific task
**Components:**
- Navigation header with logout button
- Task details (title, description, status, creation date)
- "Edit Task" button
- "Back to Task List" button
- Error message display area

**Behavior:**
- Requires authentication - redirects to login if not authenticated
- Only allows viewing tasks owned by the current user
- Shows 404 error if task doesn't exist or doesn't belong to user

## Navigation Flow
```
Login/Signup → Task List ↔ Task Create
                    ↕         ↕
              Task Details ↔ Task Edit
```

## Responsive Design Requirements
- All pages must be responsive and work on mobile, tablet, and desktop screens
- Mobile view should stack elements vertically
- Desktop view can use horizontal layouts where appropriate
- Touch targets should be appropriately sized for mobile devices