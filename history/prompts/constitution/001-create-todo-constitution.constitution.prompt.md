---
id: 001
title: Create Todo Constitution
stage: constitution
date: 2025-12-24
surface: agent
model: Claude Sonnet 4.5
feature: none
branch: master
user: user
command: sp.constitution
labels: [constitution, todo-app, python]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
tests:
 - none
---

## Prompt

Project: Phase I – In-Memory Python Console Todo Application

Core principles:
- Spec-driven development: All behavior must be defined in specifications before code generation
- No manual coding: All source code must be generated exclusively by Claude Code
- Simplicity: Console-first design focused on ease of use
- Deterministic behavior: The application must behave consistently for the same inputs
- Clean structure: Clear separation of responsibilities within the project

Key standards:
- Every feature must have a dedicated Markdown specification file
- Specs must clearly define:
  - User interactions
  - State changes
  - Expected outputs
  - Edge case handling
- Console interaction must be menu-driven and continuously interactive
- Todo items must be uniquely identified by an ID
- All data must exist only in memory during runtime

Constraints:
- Language: Python 3.13+
- Dependency management: UV
- Interface: Command-line / console only
- Storage: In-memory only (no files, no database)
- Execution: Application

## Response snapshot

# Phase I – In-Memory Python Console Todo Application Constitution

## Core Principles

### Spec-driven development
All behavior must be defined in specifications before code generation

### No manual coding
All source code must be generated exclusively by Claude Code

### Simplicity
Console-first design focused on ease of use

### Deterministic behavior
The application must behave consistently for the same inputs

### Clean structure
Clear separation of responsibilities within the project

### In-memory only storage
All data must exist only in memory during runtime

## Key Standards
Every feature must have a dedicated Markdown specification file; Specs must clearly define: User interactions, State changes, Expected outputs, Edge case handling; Console interaction must be menu-driven and continuously interactive; Todo items must be uniquely identified by ID

## Constraints
Language: Python 3.13+; Dependency management: UV; Interface: Command-line / console only; Storage: In-memory only (no files, no database); Execution: Application

## Governance
All PRs/reviews must verify compliance with spec-driven development; Code generation must be exclusively through Claude Code; All features must have specifications before implementation

**Version**: 1.0.0 | **Ratified**: 2025-12-24 | **Last Amended**: 2025-12-24

## Outcome

- ✅ Impact: Created project constitution with 6 core principles for the Python Console Todo Application
- 🧪 Tests: none
- 📁 Files: Updated .specify/memory/constitution.md with project-specific principles
- 🔁 Next prompts: Feature specification can now be created based on this constitution
- 🧠 Reflection: Constitution properly captures the spec-driven and no-manual-coding requirements

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Create feature specification for the todo application