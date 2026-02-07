# Implementation Plan: AI Chatbot Integration

**Branch**: `1-ai-todo-chatbot` | **Date**: 2026-02-04 | **Spec**: [link to spec](../../specs/1-ai-todo-chatbot/spec.md)
**Input**: Feature specification from `/specs/1-ai-todo-chatbot/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Integrate an AI-powered chatbot into the existing Full-Stack Todo Application that allows users to manage their tasks using natural language. The chatbot will use MCP tools to interact with the database, remain stateless at the server level, and maintain conversation history in the database.

## Technical Context

**Language/Version**: Python 3.9+ for backend, JavaScript/TypeScript for frontend
**Primary Dependencies**: FastAPI, SQLModel, Cohere API, Better Auth, MCP SDK
**Storage**: Neon PostgreSQL with existing schema extended for conversations
**Testing**: pytest for backend, Jest for frontend
**Target Platform**: Web application
**Project Type**: Web application with backend API and frontend UI
**Performance Goals**: Response time under 3 seconds for 90% of requests
**Constraints**: Server must remain stateless, all state in database, MCP tools only
**Scale/Scope**: Individual user conversations, horizontally scalable

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- Verify integration with existing backend (tasks, users, auth already exist) ✓
- Confirm stateless design at server level with database persistence ✓
- Ensure MCP tools are used exclusively for task operations ✓
- Validate AI provider abstraction (Cohere API with OpenAI Agents SDK patterns) ✓
- Confirm strict user authentication and authorization with user_id inclusion ✓
- Verify all architectural constraints compliance (FastAPI, SQLModel, Neon PG, Better Auth) ✓

## Project Structure

### Documentation (this feature)

```text
specs/1-ai-todo-chatbot/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
# Web application (when "frontend" + "backend" detected)
backend/
├── src/
│   ├── models/
│   │   ├── todo.py      # Existing task models
│   │   └── chat.py      # New conversation/message models
│   ├── services/
│   │   ├── todo_service.py
│   │   └── chat_service.py
│   ├── api/
│   │   ├── v1/
│   │   │   ├── todo_router.py
│   │   │   └── chat_router.py  # New chat endpoint
│   │   └── __init__.py
│   ├── agents/
│   │   ├── __init__.py
│   │   ├── todo_agent.py
│   │   └── cohere_adapter.py
│   ├── mcp/
│   │   ├── __init__.py
│   │   ├── server.py
│   │   └── tools/
│   │       ├── __init__.py
│   │       ├── add_task.py
│   │       ├── list_tasks.py
│   │       ├── complete_task.py
│   │       ├── delete_task.py
│   │       └── update_task.py
│   └── config/
│       ├── __init__.py
│       └── settings.py
└── tests/
    ├── unit/
    ├── integration/
    └── contract/

frontend/
├── src/
│   ├── components/
│   │   ├── TodoList/
│   │   └── ChatBot/      # New chatbot UI component
│   ├── pages/
│   ├── services/
│   └── utils/
└── tests/
```

**Structure Decision**: Following the web application structure with backend API and frontend UI, extending existing patterns to accommodate the new chatbot functionality.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| [None] | [No violations identified] | [N/A] |