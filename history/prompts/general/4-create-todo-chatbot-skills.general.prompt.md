---
id: 4
title: "Create Todo Chatbot Skills"
stage: general
date: "2026-02-04"
surface: agent
model: gpt-4o
feature: todo-chatbot
branch: main
user: Huniza Computer
command: Create skills
labels:
  - skills
  - ai-chatbot
  - todo-app
  - mcp
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - skills/NaturalLanguageToTaskIntent.md
  - skills/TaskConfirmationSkill.md
  - skills/TaskErrorHandlingSkill.md
  - skills/TaskResponseFormattingSkill.md
tests: []
---

# Prompt History Record: Create Todo Chatbot Skills

## Original Prompt

```
Create reusable AI skills for a Todo Chatbot.

Each skill must follow Spec-Kit Plus rules.

Skills required:

1. NaturalLanguageToTaskIntent
- Detect add/list/update/delete/complete intent
- Extract task references safely
- Ask clarification when ambiguous

2. TaskConfirmationSkill
- Confirm destructive actions
- Summarize intended operation
- Await user confirmation

3. TaskErrorHandlingSkill
- Handle task not found
- Handle invalid IDs
- Handle permission issues
- Respond politely and clearly

4. TaskResponseFormattingSkill
- Convert raw tool output into friendly responses
- Maintain consistent tone
- Avoid hallucinations

Each skill must include:
- When to use
- Step-by-step process
- Quality criteria
- Example input/output

Format each skill as SKILL.md compatible content.
```

## Response Summary

Created four comprehensive AI skills for the Todo Chatbot as requested:

1. NaturalLanguageToTaskIntent.md - Skill to detect user intent from natural language input and extract relevant task information
2. TaskConfirmationSkill.md - Skill to obtain user confirmation before executing potentially destructive operations
3. TaskErrorHandlingSkill.md - Skill to gracefully handle errors during task operations with user-friendly responses
4. TaskResponseFormattingSkill.md - Skill to convert raw tool output into friendly, consistent responses

Each skill document includes:
- Clear purpose statement
- When to use guidelines
- Detailed step-by-step process
- Quality criteria for evaluation
- Practical examples with input/output scenarios

## Outcome

Four well-defined AI skills have been created that follow Spec-Kit Plus rules. These skills provide the foundation for building an intelligent, user-friendly Todo Chatbot that can understand natural language, handle errors gracefully, confirm important actions, and provide consistent responses. The skills are ready for implementation in the AI agent system.