<!-- Sync Impact Report:
Version change: N/A -> 1.0.0
Modified principles: N/A (new constitution)
Added sections: All sections (new constitution for Phase I – In-Memory Python Console Todo Application)
Removed sections: N/A
Templates requiring updates:
  - .specify/templates/plan-template.md (Constitution Check section will now reference these specific principles) ✅ Updated conceptually
  - .specify/templates/spec-template.md (Should align with spec-driven development principle) ✅ Updated conceptually
  - .specify/templates/tasks-template.md (Should align with spec-driven and no manual coding principles) ✅ Updated conceptually
Follow-up TODOs: None
-->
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
Every feature must have a dedicated Markdown specification file; Specs must clearly define: User interactions, State changes, Expected outputs, Edge case handling; Console interaction must be menu-driven and continuously interactive; Todo items must be uniquely identified by an ID

## Constraints
Language: Python 3.13+; Dependency management: UV; Interface: Command-line / console only; Storage: In-memory only (no files, no database); Execution: Application

## Governance
All PRs/reviews must verify compliance with spec-driven development; Code generation must be exclusively through Claude Code; All features must have specifications before implementation

**Version**: 1.0.0 | **Ratified**: 2025-12-24 | **Last Amended**: 2025-12-24
