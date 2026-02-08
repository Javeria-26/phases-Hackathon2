# Python Console Todo App (Phase I)

A command-line todo application built with Python 3.13+ that stores tasks in memory.

## Phase I Scope

This is Phase I of the Evolution of Todo project, providing foundational console-based task management with five core operations:

1. **Add Todo** - Create new tasks with title and optional description
2. **View Todos** - Display all tasks with their details
3. **Update Todo** - Edit task titles and descriptions
4. **Mark Complete** - Track task completion status
5. **Delete Todo** - Remove tasks from the list

## Features

- ✅ In-memory storage (no persistence)
- ✅ Menu-driven console interface
- ✅ Sequential integer IDs
- ✅ Two status values: "pending" and "complete"
- ✅ No external dependencies (Python standard library only)

## Requirements

- Python 3.13 or higher
- uv (for project management)

## Installation

```bash
# Clone the repository
cd Hackathon2

# Install with uv
uv sync
```

## Usage

```bash
# Run the application
python src/main.py
```

You'll see a menu with 6 options:
1. Add Todo
2. View Todos
3. Update Todo
4. Delete Todo
5. Mark Complete
6. Exit

Follow the prompts to manage your todos.

## Usage Examples

### Adding a Todo
```
Enter your choice (1-6): 1

--- Add Todo ---
Enter title: Buy groceries
Enter description (optional, press Enter to skip): Get milk and bread

✓ Todo added successfully!
  ID: 1
  Title: Buy groceries
  Description: Get milk and bread
  Status: pending
```

### Viewing Todos
```
Enter your choice (1-6): 2

--- All Todos ---

ID: 1
Title: Buy groceries
Description: Get milk and bread
Status: pending
Created: 2026-02-08 15:30:45

Total: 1 todos (1 pending, 0 complete)
```

### Marking a Todo Complete
```
Enter your choice (1-6): 5

--- Mark Complete ---
Enter todo ID: 1

✓ Todo marked as complete!
  ID: 1
  Title: Buy groceries
  Status: complete
```

### Updating a Todo
```
Enter your choice (1-6): 3

--- Update Todo ---
Enter todo ID: 1
Current title: Buy groceries
Enter new title (press Enter to keep current): Buy organic groceries
Current description: Get milk and bread
Enter new description (press Enter to keep current):

✓ Todo updated successfully!
  ID: 1
  Title: Buy organic groceries
  Description: Get milk and bread
  Status: complete
```

### Deleting a Todo
```
Enter your choice (1-6): 4

--- Delete Todo ---
Enter todo ID: 1

✓ Todo deleted successfully!
  Deleted: "Buy organic groceries"
```

## Important Notes

⚠️ **Data Persistence**: All todos are stored in memory only. When you exit the application, all data is lost. This is expected Phase I behavior.

## Project Structure

```
src/
├── models/
│   └── todo.py          # Todo data class
├── services/
│   └── todo_service.py  # Business logic (CRUD operations)
├── ui/
│   └── console.py       # Menu display and input handling
└── main.py              # Entry point and application loop

tests/
├── contract/            # CLI contract tests (future)
├── integration/         # Integration tests (future)
└── unit/                # Unit tests (future)
```

## Future Phases

- **Phase II**: Web application with persistent storage (Next.js + FastAPI + Neon DB)
- **Phase III**: AI integration for natural language commands (OpenAI ChatKit)
- **Phase IV**: Local Kubernetes deployment (Docker + Minikube + Helm)
- **Phase V**: Cloud deployment with event streaming (Kafka + Dapr + DOKS)

## Development

This project follows spec-driven development using Claude Code. All code is generated from specifications in `specs/001-python-console-todo/`.

## License

Phase I - Evolution of Todo Project
