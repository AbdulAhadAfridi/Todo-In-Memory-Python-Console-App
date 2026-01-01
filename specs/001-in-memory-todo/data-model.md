# Data Model: Phase I – In-Memory Console Todo App

**Feature**: 001-in-memory-todo
**Date**: 2026-01-02

## Entities

### Task

**Description**: Represents a single todo item with an ID, description, and completion status.

**Fields**:
- `id`: Integer - Unique identifier for the task (auto-generated, sequential)
- `title`: String - The description or title of the task
- `completed`: Boolean - Whether the task has been completed (default: False)

**Validation Rules**:
- `id` must be unique within the application session
- `title` must not be empty or whitespace-only
- `completed` must be a boolean value

**State Transitions**:
- `pending` → `completed`: When user marks task as complete
- `completed` → `pending`: When user marks task as incomplete (if this functionality is implemented)

**Relationships**: None (standalone entity)

### Task List

**Description**: Collection of Task entities stored in memory during the application session.

**Structure**: List/Array of Task objects

**Operations**:
- Add new Task
- Find Task by ID
- Update Task properties
- Remove Task by ID
- List all Tasks
- Filter by completion status