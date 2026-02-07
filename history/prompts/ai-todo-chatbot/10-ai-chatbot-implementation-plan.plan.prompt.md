---
id: 10
title: "AI Chatbot Implementation Plan"
stage: plan
date: "2026-02-04"
surface: agent
model: gpt-4o
feature: ai-todo-chatbot
branch: 1-ai-todo-chatbot
user: Huniza Computer
command: /sp.plan
labels:
  - planning
  - ai-chatbot
  - architecture
  - mcp
links:
  spec: ../spec.md
  ticket: null
  adr: null
  pr: null
files:
  - plan.md
  - research.md
  - data-model.md
  - quickstart.md
  - contracts/chat-api-contract.md
tests: []
---

# Prompt History Record: AI Chatbot Implementation Plan

## Original Prompt

```
/sp.plan You are a senior AI architect and system planner.

Your task is to create a detailed implementation plan (sp.plan) for
PHASE III of a Full-Stack Todo Application: AI Chatbot Integration.

========================
PROJECT CONTEXT
========================
The system already has:
- A working Full-Stack Todo App
- Backend built with FastAPI
- PostgreSQL (Neon Serverless)
- SQLModel ORM
- Authentication via Better Auth
- Tasks CRUD already implemented
- Stateless backend architecture

Now we are adding an AI-powered chatbot.

========================
PHASE III OBJECTIVE
========================
Design and plan an AI chatbot that allows users to manage todos
using natural language.

The chatbot must:
- Understand user intent
- Use MCP tools to manage tasks
- Persist conversation history in DB
- Remain fully stateless at server level
- Integrate seamlessly with existing backend

========================
TECH STACK (MANDATORY)
========================
Frontend:
- OpenAI ChatKit (UI only)
- No AI logic on frontend

Backend:
- Python FastAPI
- SQLModel ORM
- Neon PostgreSQL

AI Layer:
- OpenAI Agents SDK architecture (Agent, Runner, Tools pattern)
- LLM Provider: Cohere API (NOT OpenAI, NOT Gemini)
- MCP Server using Official MCP SDK

========================
ARCHITECTURAL CONSTRAINTS
========================
- Server must remain stateless
- Conversation state stored in database
- MCP tools are stateless
- Agent never directly touches database
- Agent can ONLY interact via MCP tools
- user_id is injected by backend, never inferred

========================
REQUIRED MCP TOOLS
========================
- add_task
- list_tasks
- complete_task
- delete_task
- update_task

Each tool:
- Requires user_id
- Reads/writes to database
- Returns structured output

========================
CHAT FLOW (STATELESS)
========================
1. Receive user message
2. Load conversation history from DB
3. Append new user message
4. Run AI Agent (Cohere-backed)
5. Agent selects MCP tool(s)
6. MCP tool executes DB operation
7. Store assistant response
8. Return response to frontend
9. No memory retained in server

========================
DELIVERABLES TO PLAN
========================
Create a step-by-step plan covering:

1. Folder structure changes (frontend, backend, mcp, specs)
2. Agent design (system prompt, behavior rules)
3. MCP server responsibilities
4. Database schema updates (Conversation, Message)
5. Chat API endpoint contract
6. Cohere API integration strategy
7. Error handling & edge cases
8. Frontend ChatKit integration steps
9. Security & authentication flow
10. Testing strategy for chatbot behavior

========================
PLANNING STYLE
========================
- Clear numbered steps
- Implementation-oriented
- No code unless necessary
- Focus on WHAT and WHY, not HOW
- Assume Phase IV will be implementation

========================
OUTPUT
========================
Return a clean, structured PHASE III IMPLEMENTATION PLAN
that can be directly used to start development.

Do NOT write code.
Do NOT explain basics.
Do NOT include marketing language.
```

## Response Summary

Created a comprehensive implementation plan for the AI Chatbot Integration feature with the following deliverables:

1. **plan.md**: Implementation plan document outlining the technical context, project structure, and constitution check
2. **research.md**: Research document addressing technical decisions and alternatives considered
3. **data-model.md**: Data model specification for Conversation and Message entities
4. **contracts/chat-api-contract.md**: API contract for the chat endpoint
5. **quickstart.md**: Quickstart guide for developers to understand the implementation

The plan addresses all required aspects:
- Folder structure changes for frontend and backend
- Agent design considerations
- MCP server responsibilities
- Database schema updates for conversation history
- Chat API endpoint contract
- Cohere API integration strategy
- Error handling approaches
- Frontend ChatKit integration
- Security and authentication flow
- Testing strategy overview

All architectural constraints are respected, including stateless design, database-stored conversation history, and MCP tool-only access for the agent.

## Outcome

The implementation plan is complete and ready for the next phase. All required research, data modeling, API contracts, and quickstart documentation have been created. The plan respects all architectural constraints and provides a clear roadmap for implementing the AI Chatbot Integration feature. The next step would be to break this plan down into specific tasks using the /sp.tasks command.