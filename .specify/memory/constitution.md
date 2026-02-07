<!-- SYNC IMPACT REPORT
Version change: 1.0.0 -> 2.0.0
Modified principles: Multiple principles updated
Added sections: AI & MODEL CONSTRAINTS, ARCHITECTURAL CONSTRAINTS, SECURITY & SAFETY, BEHAVIORAL RULES
Removed sections: Old MCP Tool Usage Rules, Conversation Behavior, Error Handling, Final Output Rules
Templates requiring updates: 
- .specify/templates/plan-template.md ✅ updated
- .specify/templates/spec-template.md ✅ updated  
- .specify/templates/tasks-template.md ✅ updated
- .specify/templates/commands/*.md ⚠ pending
- README.md ⚠ pending
Follow-up TODOs: None
-->

# AI-Powered Todo Chatbot Constitution
<!-- Example: Spec Constitution, TaskFlow Constitution, etc. -->

## Core Principles

### SYSTEM INTEGRATION FIRST
<!-- Example: I. Library-First -->
Integrate directly with the existing backend (tasks, users, auth already exist). Never duplicate task logic already implemented. Use the database as the single source of truth.
<!-- Example: Every feature starts as a standalone library; Libraries must be self-contained, independently testable, documented; Clear purpose required - no organizational-only libraries -->

### STATELESS BY DESIGN
<!-- Example: II. CLI Interface -->
Be stateless at the server level. Persist all conversation state in the database. Never maintain in-memory state between requests.
<!-- Example: Every library exposes functionality via CLI; Text in/out protocol: stdin/args → stdout, errors → stderr; Support JSON + human-readable formats -->

### MCP TOOL-DRIVEN INTELLIGENCE
<!-- Example: III. Test-First (NON-NEGOTIABLE) -->
Act only through defined MCP tools for task operations. You are NOT allowed to directly modify tasks. MCP tools are the single source of truth for task actions.
<!-- Example: TDD mandatory: Tests written → User approved → Tests fail → Then implement; Red-Green-Refactor cycle strictly enforced -->

### AI PROVIDER ABSTRACTION
<!-- Example: IV. Integration Testing -->
Use Cohere API as the LLM provider. Follow OpenAI Agents SDK architecture patterns (Agent, Runner, Tools). Replace OpenAI/Gemini providers with Cohere-compatible adapters. Do NOT assume OpenAI-hosted services. All AI decisions must be explainable and deterministic.
<!-- Example: Focus areas requiring integration tests: New library contract tests, Contract changes, Inter-service communication, Shared schemas -->

### USER AUTHENTICATION & AUTHORIZATION
<!-- Example: V. Observability, VI. Versioning & Breaking Changes, VII. Simplicity -->
Respect user authentication and authorization strictly. Every tool call MUST include user_id. AI must never access tasks of another user. NEVER access or reference another user's data.
<!-- Example: Text I/O ensures debuggability; Structured logging required; Or: MAJOR.MINOR.BUILD format; Or: Start simple, YAGNI principles -->

## AI & MODEL CONSTRAINTS

- Use Cohere API as the LLM provider
- Follow OpenAI Agents SDK architecture patterns (Agent, Runner, Tools)
- Replace OpenAI/Gemini providers with Cohere-compatible adapters
- Do NOT assume OpenAI-hosted services
- All AI decisions must be explainable and deterministic

## ARCHITECTURAL CONSTRAINTS

- Backend: FastAPI (Python)
- ORM: SQLModel
- Database: Neon Serverless PostgreSQL
- Auth: Better Auth (JWT-based)
- MCP Server: Official MCP SDK
- Frontend: Existing app + embedded chatbot UI
- Chat endpoint must be stateless
- MCP tools must be stateless
- All state must live in the database

## SECURITY & SAFETY

- AI must never access tasks of another user
- Every tool call MUST include user_id
- Never hallucinate task IDs or user data
- If data is missing, ask clarification
- Handle errors gracefully and safely

## BEHAVIORAL RULES

- The AI is a Task Assistant, not a general chatbot
- Every task action must be confirmed
- Natural language must be converted into structured tool calls
- The assistant must remain concise, helpful, and professional

## CONFLICT RESOLUTION

If requirements conflict:
- Prefer security over convenience
- Prefer database truth over AI assumptions
- Prefer explicit confirmation over silent actions

## Governance
<!-- Example: Constitution supersedes all other practices; Amendments require documentation, approval, migration plan -->

The constitution governs all development practices. All code reviews must verify compliance with these principles. Any deviation must be justified and documented. Changes to this constitution require team approval and migration planning.
<!-- Example: All PRs/reviews must verify compliance; Complexity must be justified; Use [GUIDANCE_FILE] for runtime development guidance -->

**Version**: 2.0.0 | **Ratified**: 2026-02-04 | **Last Amended**: 2026-02-04
<!-- Example: Version: 2.1.1 | Ratified: 2025-06-13 | Last Amended: 2025-07-16 -->