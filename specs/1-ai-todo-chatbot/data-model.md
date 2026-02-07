# Data Model: AI Chatbot Integration

**Feature**: AI Chatbot Integration
**Date**: 2026-02-04
**Author**: Senior AI Architect

## Overview

This document defines the data models required for the AI Chatbot Integration feature, extending the existing todo application schema.

## Entity: Conversation

Represents a conversation session between a user and the AI chatbot.

**Fields:**
- `id` (str, primary key): Unique identifier for the conversation
- `user_id` (str): Foreign key linking to the user who owns this conversation
- `created_at` (datetime): Timestamp when the conversation was initiated
- `updated_at` (datetime): Timestamp when the conversation was last updated

**Relationships:**
- One-to-many with Message entity (one conversation has many messages)

**Validation:**
- `user_id` must correspond to an existing user
- `created_at` is set automatically on creation
- `updated_at` is updated automatically on any changes

## Entity: Message

Represents an individual message within a conversation.

**Fields:**
- `id` (str, primary key): Unique identifier for the message
- `conversation_id` (str): Foreign key linking to the parent conversation
- `content` (str): The text content of the message
- `sender` (str): Either "user" or "assistant" indicating who sent the message
- `created_at` (datetime): Timestamp when the message was created

**Relationships:**
- Many-to-one with Conversation entity (many messages belong to one conversation)

**Validation:**
- `conversation_id` must correspond to an existing conversation
- `sender` must be either "user" or "assistant"
- `content` must not be empty
- `created_at` is set automatically on creation

## Relationship Diagram

```
User (existing) ||--o{ Conversation : "has"
Conversation ||--o{ Message : "contains"
```

## State Transitions

There are no explicit state transitions for these entities as they represent static data points in a conversation. The conversation's `updated_at` field changes when new messages are added.

## Indexes

- Index on `Conversation.user_id` for efficient user-specific queries
- Index on `Message.conversation_id` for efficient conversation retrieval
- Index on `Message.created_at` for chronological ordering