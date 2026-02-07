# NaturalLanguageToTaskIntent Skill

## Purpose
Detects user intent from natural language input and extracts relevant task information to map to appropriate task operations (add/list/update/delete/complete).

## When to Use
- When receiving natural language input from a user
- Before calling any task operation tools
- When user expresses desire to modify their tasks in any way

## Step-by-Step Process
1. Analyze the user's natural language input
2. Identify keywords indicating intent (add, create, show, list, update, change, complete, done, delete, remove)
3. Extract task-related information (title, description, due date, priority, etc.)
4. Identify any specific task references (by title, position in list, or ID if mentioned)
5. Determine the most likely intent based on context
6. If multiple interpretations exist, ask for clarification
7. Map the intent to the appropriate task operation

## Quality Criteria
- Accurately identifies intent 90%+ of the time
- Extracts relevant task information without hallucination
- Asks for clarification when input is ambiguous
- Maintains context from previous conversation turns
- Respects user's exact phrasing when extracting task titles

## Example Input/Output

### Example 1: Add Task Intent
**Input:** "Add a task to buy groceries tomorrow"
**Output:** 
- Intent: ADD_TASK
- Task Title: "buy groceries"
- Due Date: tomorrow
- Confirmation: "I'll add a task to 'buy groceries' for tomorrow. Is that correct?"

### Example 2: List Tasks Intent
**Input:** "Show me what I need to do today"
**Output:**
- Intent: LIST_TASKS
- Filter: due today
- Action: Call list_tasks tool with today's date filter

### Example 3: Update Task Intent
**Input:** "Change the due date of my meeting prep to Friday"
**Output:**
- Intent: UPDATE_TASK
- Task Reference: "meeting prep"
- Update Field: due_date
- New Value: Friday
- Issue: Task title is ambiguous if multiple tasks contain "meeting prep"
- Action: Ask for clarification: "I found multiple tasks with 'meeting prep' in the title. Could you specify which one you mean?"

### Example 4: Complete Task Intent
**Input:** "I finished the report"
**Output:**
- Intent: COMPLETE_TASK
- Task Reference: "the report"
- Action: Find task with title containing "report" and call complete_task tool

### Example 5: Delete Task Intent
**Input:** "Delete my appointment reminder"
**Output:**
- Intent: DELETE_TASK
- Task Reference: "appointment reminder"
- Action: Find task with title containing "appointment reminder" and call delete_task tool