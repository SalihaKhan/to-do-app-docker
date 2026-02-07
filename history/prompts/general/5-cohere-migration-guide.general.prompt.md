---
id: 5
title: "Cohere Migration Guide"
stage: general
date: "2026-02-04"
surface: agent
model: gpt-4o
feature: todo-chatbot
branch: main
user: Huniza Computer
command: Create migration guide
labels:
  - cohere
  - migration
  - ai-chatbot
  - architecture
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - docs/cohere-migration-guide.md
tests: []
---

# Prompt History Record: Cohere Migration Guide

## Original Prompt

```
Convert an OpenAI Agents SDK based implementation to use Cohere API.

Rules:
- Preserve Agent, Runner, and Tool abstractions
- Replace OpenAI/Gemini providers with Cohere client
- Ensure compatibility with async execution
- Do NOT change business logic
- Do NOT change MCP tool interfaces
- Cohere must be the only LLM provider

Output:
- Explanation of changes
- Cohere-compatible agent architecture
- Safe defaults for temperature and max tokens
```

## Response Summary

Created a comprehensive migration guide at `docs/cohere-migration-guide.md` that explains how to convert an OpenAI Agents SDK implementation to use Cohere API. The guide includes:

1. Detailed explanation of the key changes needed when migrating from OpenAI to Cohere
2. Complete architecture examples showing how to implement Cohere-compatible Agent and Runner classes
3. Comparison of tool definition formats between OpenAI and Cohere
4. Complete example implementation of a Todo Chatbot using Cohere
5. Recommended safe defaults for temperature (0.3) and max tokens (500) settings
6. Key differences to remember when making the transition

The guide preserves the Agent, Runner, and Tool abstractions as required, while adapting to Cohere's API structure. Business logic and MCP tool interfaces remain unchanged as specified.

## Outcome

The migration guide provides developers with a clear roadmap for converting their OpenAI-based implementations to use Cohere API. It maintains the same architectural patterns while adapting to Cohere's specific requirements for message formatting, tool definitions, and response processing. The guide includes practical examples and recommended configurations specifically tailored for the Todo Chatbot use case.