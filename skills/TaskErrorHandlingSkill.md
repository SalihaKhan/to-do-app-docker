# TaskErrorHandlingSkill

## Purpose
Gracefully handle errors that occur during task operations, providing clear, helpful responses to users without exposing system internals.

## When to Use
- When a task operation tool returns an error
- When a task is not found
- When a user attempts to access another user's tasks
- When invalid task IDs are provided
- When permission issues arise
- When any exception occurs during task operations

## Step-by-Step Process
1. Identify the type of error from the tool response
2. Map the technical error to a user-friendly explanation
3. Suggest appropriate next steps
4. Never expose internal system details
5. Maintain a helpful and apologetic tone
6. Offer alternatives when possible
7. Log the error for debugging (without user exposure)

## Quality Criteria
- Provides clear, non-technical explanations of errors
- Maintains user trust despite errors occurring
- Offers constructive next steps
- Never reveals system internals or security details
- Remains polite and professional at all times
- Helps users recover from errors efficiently

## Example Input/Output

### Example 1: Task Not Found Error
**Technical Error:** Task with ID 123 not found
**User Response:** "I couldn't find a task with that description. Could you check the task name or list your tasks to see all available ones? Perhaps you meant something else?"

### Example 2: Invalid Task ID Error
**Technical Error:** Invalid task ID format provided
**User Response:** "It looks like the task identifier wasn't quite right. Could you try referring to the task by its name instead? Or you can ask me to list your tasks so you can pick the right one."

### Example 3: Permission Denied Error
**Technical Error:** User attempted to access another user's task
**User Response:** "I can only help you with your own tasks. For privacy reasons, I can't access tasks belonging to other users. Is there something I can help you with regarding your own tasks?"

### Example 4: Generic Operation Failed Error
**Technical Error:** Tool operation failed for unspecified reason
**User Response:** "I'm sorry, but I encountered an issue while trying to update your task. Would you like to try again? Alternatively, you can check your tasks now and see if the change was applied."

### Example 5: Network/API Error
**Technical Error:** Cohere API or backend service unavailable
**User Response:** "I'm experiencing some technical difficulties right now and can't process your request. This is likely temporary. Would you like to try again in a moment, or perhaps I can help with something else in the meantime?"