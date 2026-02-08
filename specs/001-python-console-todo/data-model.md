# Data Model: Python Console Todo App (Phase I)

**Feature**: 001-python-console-todo
**Date**: 2026-02-08
**Purpose**: Define data structures and their relationships for Phase I implementation

## Overview

Phase I uses a simple in-memory data model with a single entity (Todo) stored in a Python list. No relationships, no database schema - just pure Python data structures.

## Entities

### Todo

Represents a single todo item with all necessary attributes for Phase I functionality.

**Attributes**:

| Attribute | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| id | int | Yes | Auto-generated | Unique identifier, sequential starting from 1 |
| title | str | Yes | None | Task title, user-provided, cannot be empty |
| description | str | No | "" | Optional task details, can be empty string |
| status | str | Yes | "pending" | Current state: "pending" or "complete" |
| created_at | datetime | Yes | Auto-generated | Timestamp when todo was created |

**Validation Rules**:
- `id`: Must be positive integer, unique within session
- `title`: Must be non-empty string after stripping whitespace
- `description`: Any string including empty (optional field)
- `status`: Must be exactly "pending" or "complete" (no other values)
- `created_at`: Automatically set on creation, immutable

**State Transitions**:
```
[Created] → status="pending"
    ↓
[Mark Complete] → status="complete"
    ↓
[Mark Complete again] → status="complete" (idempotent, no error)
```

**Python Implementation Approach**:
```python
from dataclasses import dataclass
from datetime import datetime

@dataclass
class Todo:
    id: int
    title: str
    description: str = ""
    status: str = "pending"
    created_at: datetime = None

    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now()
```

## Storage Structure

### In-Memory Store

**Type**: Python list
**Location**: TodoService class instance variable
**Lifecycle**: Created on service initialization, destroyed on program exit

**Structure**:
```python
todos: list[Todo] = []
```

**Operations Complexity**:
- Add (append): O(1)
- View all: O(n)
- Find by ID: O(n) linear search
- Update by ID: O(n) find + O(1) modify
- Delete by ID: O(n) find + O(n) remove
- Mark complete by ID: O(n) find + O(1) modify

**ID Management**:
- Counter variable: `next_id: int = 1`
- Increment after each add operation
- No ID reuse (IDs only increase)

## Data Flow

### Add Todo Flow
```
User Input (title, description)
    ↓
Validate title non-empty
    ↓
Create Todo(id=next_id, title, description, status="pending", created_at=now())
    ↓
Append to todos list
    ↓
Increment next_id
    ↓
Return created Todo
```

### View Todos Flow
```
Request all todos
    ↓
Return todos list (may be empty)
    ↓
UI formats and displays
```

### Update Todo Flow
```
User Input (id, new_title?, new_description?)
    ↓
Find todo by ID in list
    ↓
If not found: return error
    ↓
If found: update non-None fields
    ↓
Return updated Todo
```

### Delete Todo Flow
```
User Input (id)
    ↓
Find todo by ID in list
    ↓
If not found: return error
    ↓
If found: remove from list
    ↓
Return success
```

### Mark Complete Flow
```
User Input (id)
    ↓
Find todo by ID in list
    ↓
If not found: return error
    ↓
If found: set status="complete"
    ↓
Return updated Todo
```

## Constraints & Invariants

**Invariants** (must always be true):
1. All todos in list have unique IDs
2. All todos have non-empty titles
3. All todos have status of "pending" or "complete"
4. next_id is always greater than any existing todo ID
5. created_at is never None for any todo

**Constraints**:
1. No persistence - data lost on program exit
2. No concurrent access (single-threaded)
3. No maximum list size (limited by available memory)
4. IDs are not reused after deletion

## Phase II Migration Path

When migrating to Phase II (web app with database):

**Todo Entity Changes**:
- Add SQLModel inheritance: `class Todo(SQLModel, table=True)`
- Add database table name: `__tablename__ = "todos"`
- Change `id` to use database auto-increment
- Add `updated_at` timestamp field
- Add foreign key for user_id (multi-user support)

**Storage Changes**:
- Replace list with database queries
- Add database session management
- Add transaction support
- Add indexes on id and user_id

**No Breaking Changes**:
- Core attributes (id, title, description, status) remain the same
- Business logic in services layer can be adapted without major rewrites
