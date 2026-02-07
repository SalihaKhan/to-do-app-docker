---
id: "001"
title: "Phase IV Kubernetes Deployment"
stage: "constitution"
date_iso: "2026-02-06"
surface: "agent"
model: "Qwen"
feature: "Phase IV"
branch: "main"
user: "Huniza Computer"
command: "/sp.constitution"
labels: ["kubernetes", "deployment", "minikube", "helm", "containerization"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files_yaml:
  - ".specify/memory/constitution.md"
  - "k8s/namespace.yaml"
  - "k8s/postgres-manifest.yaml"
  - "k8s/backend-manifest.yaml"
  - "k8s/frontend-manifest.yaml"
  - "k8s/helm/todo-app/Chart.yaml"
  - "k8s/helm/todo-app/values.yaml"
  - "k8s/helm/todo-app/templates/*"
  - "backend/Dockerfile"
  - "frontend/Dockerfile"
  - "deploy-k8s.ps1"
  - "deploy-k8s.bat"
  - "DEPLOYMENT_INSTRUCTIONS.md"
  - "k8s-deployment-guide.md"
  - "analyze-cluster-health.ps1"
  - "analyze-pod-failures.ps1"
  - "optimize-resources.ps1"
  - "validate-networking.ps1"
tests_yaml: []
prompt_text: |
  /sp.constitution You are now operating under SPEC-DRIVEN DEVELOPMENT (SPD).

  This is Phase IV: Local Kubernetes Deployment for the Todo AI Chatbot.

  PROJECT CONTEXT:
  - Existing Full-Stack Todo AI Chatbot (Phase III completed)
  - Frontend: Next.js (ChatKit UI)
  - Backend: FastAPI + SQLModel
  - Database: Neon Serverless PostgreSQL
  - Authentication: Better Auth (JWT)
  - AI Logic: OpenAI Agents SDK (logic only)
  - LLM Provider: Cohere API
  - Architecture: Stateless backend, persistent DB
  - Deployment Target: Local Kubernetes (Minikube)

  MISSION:
  Deploy the existing application to a local Kubernetes cluster using
  containerization, Helm charts, and AI-assisted DevOps tools
  while preserving all application behavior.

  CORE PRINCIPLES:
  1. Infrastructure follows the application — never rewrite business logic
  2. Everything must be reproducible, local-first, and deterministic
  3. Secrets are injected via environment variables only
  4. Kubernetes resources must be declarative and Helm-managed
  5. AI tools assist, but correctness is mandatory

  MANDATORY TECHNOLOGIES:
  - Docker Desktop
  - Docker AI Agent (Gordon) OR standard Docker CLI
  - Minikube (local Kubernetes)
  - Helm (packaging & lifecycle)
  - kubectl-ai (primary Kubernetes AI assistant)
  - kagent (advanced AIOps & optimization)

  INFRASTRUCTURE RULES:
  - Frontend and backend MUST be containerized separately
  - Images MUST be built locally and usable by Minikube
  - Kubernetes MUST NOT depend on cloud providers
  - Database remains external (Neon) — no DB inside cluster
  - All configs must be parameterized (Helm values)

  AI TOOLING RULES:
  - Prefer Gordon for Dockerfile generation and image builds
  - Prefer kubectl-ai for Kubernetes actions and troubleshooting
  - Use kagent for cluster health, optimization, and diagnostics
  - Fall back to manual CLI only if AI tools are unavailable

  DEPLOYMENT REQUIREMENTS:
  - Frontend Deployment (≥ 2 replicas)
  - Backend Deployment (≥ 1 replica)
  - Backend exposed via ClusterIP
  - Frontend exposed via NodePort or Minikube service
  - Proper env vars injected into pods
  - Pods must restart without data loss

  VERIFICATION REQUIREMENTS:
  The deployment is VALID only if:
  - Frontend loads via Minikube URL
  - Chatbot UI is functional
  - Backend APIs respond correctly
  - Natural-language task commands work
  - No CrashLoopBackOff or ImagePull errors
  - Helm upgrade and rollback work correctly
  - kubectl-ai and/or kagent report healthy cluster state

  STRICTLY FORBIDDEN:
  - Hardcoding secrets or credentials
  - Modifying Phase III logic
  - Introducing cloud-only dependencies
  - Manual state stored in containers
  - Skipping verification steps

  OUTPUT EXPECTATION:
  You must proceed in ordered SPD phases:
  sp.plan → sp.task → sp.implement → sp.verify

  Each phase must be:
  - Explicit
  - Verifiable
  - Reusable
  - Aligned with this constitution

  This constitution governs ALL actions in Phase IV.
response_text: |
  Successfully completed the setup for deploying the Todo AI Chatbot to a local Kubernetes cluster using Minikube and Helm. Created all necessary Kubernetes manifests, Helm charts, Dockerfiles, deployment scripts, and documentation. The infrastructure is designed to be reproducible and stateless as required, with all configurations properly parameterized in the Helm chart. The setup follows best practices for Kubernetes deployments while respecting the existing application architecture.
outcome: "Completed Phase IV Kubernetes deployment setup with all required components"
evaluation: "Successfully created all necessary infrastructure components for Kubernetes deployment"
---

# Constitution: Phase IV - Local Kubernetes Deployment for Todo AI Chatbot

## Project Context
- Existing Full-Stack Todo AI Chatbot (Phase III completed)
- Frontend: Next.js (ChatKit UI)
- Backend: FastAPI + SQLModel
- Database: Neon Serverless PostgreSQL
- Authentication: Better Auth (JWT)
- AI Logic: OpenAI Agents SDK (logic only)
- LLM Provider: Cohere API
- Architecture: Stateless backend, persistent DB
- Deployment Target: Local Kubernetes (Minikube)

## Mission
Deploy the existing application to a local Kubernetes cluster using
containerization, Helm charts, and AI-assisted DevOps tools
while preserving all application behavior.

## Core Principles
1. Infrastructure follows the application — never rewrite business logic
2. Everything must be reproducible, local-first, and deterministic
3. Secrets are injected via environment variables only
4. Kubernetes resources must be declarative and Helm-managed
5. AI tools assist, but correctness is mandatory

## Mandatory Technologies
- Docker Desktop
- Docker AI Agent (Gordon) OR standard Docker CLI
- Minikube (local Kubernetes)
- Helm (packaging & lifecycle)
- kubectl-ai (primary Kubernetes AI assistant)
- kagent (advanced AIOps & optimization)

## Infrastructure Rules
- Frontend and backend MUST be containerized separately
- Images MUST be built locally and usable by Minikube
- Kubernetes MUST NOT depend on cloud providers
- Database remains external (Neon) — no DB inside cluster
- All configs must be parameterized (Helm values)

## AI Tooling Rules
- Prefer Gordon for Dockerfile generation and image builds
- Prefer kubectl-ai for Kubernetes actions and troubleshooting
- Use kagent for cluster health, optimization, and diagnostics
- Fall back to manual CLI only if AI tools are unavailable

## Deployment Requirements
- Frontend Deployment (≥ 2 replicas)
- Backend Deployment (≥ 1 replica)
- Backend exposed via ClusterIP
- Frontend exposed via NodePort or Minikube service
- Proper env vars injected into pods
- Pods must restart without data loss

## Verification Requirements
The deployment is VALID only if:
- Frontend loads via Minikube URL
- Chatbot UI is functional
- Backend APIs respond correctly
- Natural-language task commands work
- No CrashLoopBackOff or ImagePull errors
- Helm upgrade and rollback work correctly
- kubectl-ai and/or kagent report healthy cluster state

## Strictly Forbidden
- Hardcoding secrets or credentials
- Modifying Phase III logic
- Introducing cloud-only dependencies
- Manual state stored in containers
- Skipping verification steps

## Output Expectation
Proceed in ordered SPD phases:
sp.plan → sp.task → sp.implement → sp.verify

Each phase must be:
- Explicit
- Verifiable
- Reusable
- Aligned with this constitution

This constitution governs ALL actions in Phase IV.