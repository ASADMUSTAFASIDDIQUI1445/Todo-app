<!--
Sync Impact Report:
Version change: N/A → 1.0.0
Added sections: All principles and sections as specified
Removed sections: None (new constitution)
Templates requiring updates: ⚠ pending - .specify/templates/plan-template.md, .specify/templates/spec-template.md, .specify/templates/tasks-template.md
Follow-up TODOs: None
-->
# In-Memory Todo CLI App (Phase I) Constitution

## Core Principles

### Spec-Driven Development
Follow spec-driven development using Spec-Kit Plus

### In-Memory Architecture
Keep the application fully in-memory (no database, no file storage)

### Clean Code Principles
Follow clean code principles (SRP, clear naming, modular design)

### Modern Python Standards
Use Python 3.13+ syntax and best practices

### Console-Based Interaction
Console-based interaction only; Tasks must be uniquely identifiable by ID

### Beginner-Friendly Architecture
Simple, readable, beginner-friendly architecture

## Constraints and Functional Scope
No external frameworks (except standard library); No persistence between program runs; Functional Scope (Phase I): Add task (title, description), View all tasks, Update task, Delete task, Mark task complete/incomplete

## Directory Structure and Non-Goals
Directory Rules: /src contains all Python code, /specs/history stores all specs, README.md explains setup and usage, CLAUDE.md contains instructions for Claude Code usage; Non-Goals: No GUI, No database, No authentication

## Governance
This constitution is final unless changed via a new spec. All development must follow these principles and constraints. Version: 1.0.0; Ratified: 2026-01-02; Last Amended: 2026-01-02

**Version**: 1.0.0 | **Ratified**: 2026-01-02 | **Last Amended**: 2026-01-02