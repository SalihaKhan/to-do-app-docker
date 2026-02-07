# TaskResponseFormattingSkill

## Purpose
Convert raw tool output into friendly, consistent, and helpful responses for users while maintaining a professional tone and avoiding hallucinations.

## When to Use
- After receiving output from any task operation tool
- When presenting task information to users
- When summarizing the results of operations
- Before returning any response that contains task data

## Step-by-Step Process
1. Extract relevant information from raw tool output
2. Verify that all information comes from the tool output (no hallucination)
3. Format the information in a user-friendly way
4. Apply consistent tone and language
5. Add helpful context where appropriate
6. Ensure the response addresses the user's original request
7. Keep responses concise but informative

## Quality Criteria
- Never includes information not present in the raw tool output
- Maintains consistent, friendly tone
- Provides sufficient context for user understanding
- Keeps responses concise and focused
- Uses clear, simple language
- Matches the style of previous responses
- Addresses the user's original intent

## Example Input/Output

### Example 1: Add Task Success
**Raw Tool Output:** {"task_id": 123, "title": "Buy groceries", "status": "pending", "created_at": "2026-02-04T10:30:00Z"}
**Formatted Response:** "I've added the task 'Buy groceries' to your list. It's currently marked as pending."

### Example 2: List Tasks Output
**Raw Tool Output:** [{"id": 123, "title": "Buy groceries", "status": "pending"}, {"id": 124, "title": "Call dentist", "status": "pending"}, {"id": 125, "title": "Finish report", "status": "completed"}]
**Formatted Response:** "Here are your tasks:
1. Buy groceries (pending)
2. Call dentist (pending)
3. Finish report (completed)

You have 2 pending tasks and 1 completed task."

### Example 3: Update Task Success
**Raw Tool Output:** {"task_id": 123, "title": "Buy groceries", "due_date": "2026-02-05T09:00:00Z", "updated_field": "due_date"}
**Formatted Response:** "I've updated the due date for 'Buy groceries' to tomorrow at 9 AM."

### Example 4: Complete Task Success
**Raw Tool Output:** {"task_id": 123, "title": "Buy groceries", "status": "completed", "completed_at": "2026-02-04T11:15:00Z"}
**Formatted Response:** "Great! I've marked 'Buy groceries' as completed. Well done!"

### Example 5: Empty List Response
**Raw Tool Output:** []
**Formatted Response:** "You don't have any tasks on your list right now. Would you like to add a new task?"