# Implementation Plan: Phase I Todo Console App

**Branch**: `1-todo-console-app`
**Created**: 2026-01-02
**Status**: Draft
**Spec**: `specs/history/phase1_basic_todo.spec.md`

## Technical Context

**Architecture**: Console-based, single-user application with in-memory data storage
**Language**: Python 3.13+
**Platform**: Cross-platform console application
**Dependencies**: Standard library only (per constitution)
**Data Model**: Task entity with id, title, description, and completion status
**Runtime**: In-memory only, no persistence between runs

**Unknowns**:
- [NEEDS CLARIFICATION]: What Python project structure to use (setup.py, pyproject.toml, requirements.txt)
- [NEEDS CLARIFICATION]: How to handle user input validation and sanitization
- [NEEDS CLARIFICATION]: What specific error handling patterns to implement

## Constitution Check

**Constitution**: `.specify/memory/constitution.md`

### Compliance Verification

- ✅ **Spec-Driven Development**: Following spec from `specs/history/phase1_basic_todo.spec.md`
- ✅ **In-Memory Architecture**: Tasks stored in memory only, no file/database persistence
- ✅ **Clean Code Principles**: Planning modular design with separate modules for models, business logic, and CLI
- ✅ **Modern Python Standards**: Using Python 3.13+ syntax and best practices
- ✅ **Console-Based Interaction**: Building CLI-only interface with menu system
- ✅ **Beginner-Friendly Architecture**: Simple, readable code structure planned
- ✅ **No external frameworks**: Using only Python standard library
- ✅ **Tasks uniquely identifiable**: Using auto-incrementing integer IDs

## Gates

### Gate 1: Architecture Compliance
**Status**: PASS - Architecture aligns with constitution requirements

### Gate 2: Scope Validation
**Status**: PASS - Implementation covers all functional requirements from spec

### Gate 3: Technology Constraints
**Status**: PASS - Using only standard library, no external frameworks

## Phase 0: Research & Unknowns Resolution

### research.md

#### Decision: Python Project Structure
- **Rationale**: Using pyproject.toml for modern Python packaging standards
- **Alternatives considered**: setup.py (legacy), requirements.txt (simpler but less standard)

#### Decision: Input Validation Approach
- **Rationale**: Using built-in Python string methods and try/except blocks for validation
- **Alternatives considered**: Third-party validation libraries (not allowed per constitution)

#### Decision: Error Handling Pattern
- **Rationale**: Try/except blocks with custom exception classes and user-friendly messages
- **Alternatives considered**: Return codes vs exceptions (chose exceptions for better error propagation)

## Phase 1: Design & Contracts

### data-model.md

#### Task Entity
- **id**: integer, auto-incrementing, unique identifier
- **title**: string, required, max length 200 characters
- **description**: string, optional, max length 1000 characters
- **completed**: boolean, default False
- **Validation**: Title cannot be empty or whitespace only
- **State transitions**: completed status can toggle between True/False

### contracts/ (API Contracts)

#### CLI Interface Contracts
- **add_task(title: str, description: str) -> int**
  - Input: title (required), description (optional)
  - Output: task ID of created task
  - Error: ValueError if title is empty

- **list_tasks() -> List[Task]**
  - Input: None
  - Output: List of all tasks
  - Error: None

- **update_task(task_id: int, title: str = None, description: str = None) -> bool**
  - Input: task ID, optional title and/or description
  - Output: True if successful, False if task not found
  - Error: ValueError if new title is empty

- **delete_task(task_id: int) -> bool**
  - Input: task ID
  - Output: True if successful, False if task not found
  - Error: None

- **toggle_complete(task_id: int) -> bool**
  - Input: task ID
  - Output: True if successful, False if task not found
  - Error: None

### quickstart.md

# Quickstart: Todo CLI App

## Setup
1. Ensure Python 3.13+ is installed
2. Clone the repository
3. Navigate to project directory
4. Run `python src/main.py`

## Usage
1. Run the application with `python src/main.py`
2. Select options from the numbered menu
3. Follow prompts to enter task details
4. Application maintains tasks in memory during runtime

## Available Commands
- Add Task: Create new tasks with title and description
- View Tasks: Display all tasks with status
- Update Task: Modify existing tasks
- Delete Task: Remove tasks by ID
- Mark Complete: Toggle task completion status
- Exit: Gracefully exit the application

## Development
- Models defined in `src/models.py`
- Business logic in `src/todo_manager.py`
- CLI interface in `src/cli.py`
- Entry point in `src/main.py`

## Implementation Plan Summary

### Step 1: Initialize Project Structure
- Create `/src` directory
- Set up `pyproject.toml` for project metadata
- Create empty files: `main.py`, `models.py`, `todo_manager.py`, `cli.py`

### Step 2: Define Task Data Model
- Implement Task dataclass in `models.py`
- Add validation for required fields
- Ensure proper string representation

### Step 3: Create TodoManager Class
- Implement in-memory storage using list/dict
- Add methods: add_task, list_tasks, update_task, delete_task, toggle_complete
- Include proper error handling for invalid IDs

### Step 4: Implement CLI Interface
- Create menu loop in `cli.py`
- Implement user input handling
- Add validation and error messaging
- Follow numbered menu pattern from spec

### Step 5: Integrate Components
- Connect CLI to TodoManager
- Handle all functional requirements from spec
- Add graceful exit functionality

### Step 6: Testing
- Manual testing of all functionality
- Verify all acceptance criteria met
- Test error conditions and edge cases