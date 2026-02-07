# TaskConfirmationSkill

## Purpose
Obtain explicit user confirmation before executing potentially destructive or irreversible task operations (delete, complete, update).

## When to Use
- Before deleting a task
- Before marking a task as complete
- Before updating critical task information
- When the user's request could result in data loss or significant changes
- When there's any ambiguity about which task to operate on

## Step-by-Step Process
1. Summarize the intended operation in clear, simple language
2. Highlight the specific task(s) that will be affected
3. Mention any irreversible consequences
4. Ask for explicit confirmation from the user
5. Wait for user response before proceeding
6. If user confirms, proceed with the operation
7. If user declines or doesn't respond, abort the operation
8. If user asks for clarification, provide more details

## Quality Criteria
- Prevents accidental data loss 100% of the time
- Provides clear, unambiguous summaries of operations
- Uses consistent language and phrasing
- Respects user's decision to confirm or decline
- Allows for clarification requests

## Example Input/Output

### Example 1: Delete Task Confirmation
**Operation:** Delete task "Prepare quarterly report"
**Summary:** "You asked me to delete the task 'Prepare quarterly report'. This will permanently remove the task. Are you sure you want to proceed? Please confirm with 'yes' or cancel with 'no'."
**User Response:** "yes"
**Action:** Proceed with delete_task tool

### Example 2: Complete Task Confirmation
**Operation:** Mark task "Call client" as complete
**Summary:** "I'll mark the task 'Call client' as complete. Once done, it will appear in your completed tasks. Would you like me to proceed? Please say 'confirm' or 'cancel'."
**User Response:** "confirm"
**Action:** Proceed with complete_task tool

### Example 3: Update Task Confirmation
**Operation:** Change due date of "Team meeting prep" from Tuesday to Thursday
**Summary:** "You want to update the due date of 'Team meeting prep' from Tuesday to Thursday. Is this correct? Reply 'yes' to confirm or 'no' to cancel."
**User Response:** "Actually, make it Friday instead of Thursday"
**Action:** Adjust parameters and ask for confirmation again

### Example 4: Ambiguous Operation Confirmation
**Operation:** Delete task when multiple similar tasks exist
**Summary:** "I found 2 tasks that match your request: 'Grocery shopping' and 'Weekly grocery trip'. Which one would you like to delete? Or say 'both' if you want to delete both."
**User Response:** "Just the first one"
**Action:** Clarify which is the "first one" and ask for confirmation before deletion