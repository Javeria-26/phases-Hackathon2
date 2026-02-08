# Quickstart Guide: Python Console Todo App (Phase I)

**Feature**: 001-python-console-todo
**Date**: 2026-02-08
**Purpose**: Step-by-step guide to run and use the Python Console Todo App

## Prerequisites

- Python 3.13 or higher installed
- Terminal/Command Prompt access
- No additional dependencies required

## Installation

### Step 1: Verify Python Version

```bash
python --version
# Should show Python 3.13.x or higher
```

If Python 3.13+ is not installed, download from [python.org](https://www.python.org/downloads/).

### Step 2: Navigate to Project Directory

```bash
cd /path/to/Hackathon2
```

### Step 3: Run the Application

```bash
python src/main.py
```

## First-Time Usage

### Starting the App

When you run the application, you'll see the main menu:

```
Todo Application - Phase I
==========================

Main Menu:
1. Add Todo
2. View Todos
3. Update Todo
4. Delete Todo
5. Mark Complete
6. Exit

Enter your choice (1-6):
```

### Adding Your First Todo

1. Enter `1` to select "Add Todo"
2. Enter a title when prompted (e.g., "Buy groceries")
3. Optionally enter a description (or press Enter to skip)
4. You'll see a confirmation with your todo's ID

**Example**:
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

### Viewing Your Todos

1. Enter `2` to select "View Todos"
2. All your todos will be displayed with their details

**Example**:
```
Enter your choice (1-6): 2

--- All Todos ---

ID: 1
Title: Buy groceries
Description: Get milk and bread
Status: pending
Created: 2026-02-08 14:30:15

Total: 1 todos (1 pending, 0 complete)
```

### Marking a Todo Complete

1. Enter `5` to select "Mark Complete"
2. Enter the ID of the todo you want to mark complete
3. The todo's status will change to "complete"

**Example**:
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

1. Enter `3` to select "Update Todo"
2. Enter the ID of the todo you want to update
3. Enter new title (or press Enter to keep current)
4. Enter new description (or press Enter to keep current)

**Example**:
```
Enter your choice (1-6): 3

--- Update Todo ---
Enter todo ID: 1
Enter new title (press Enter to keep current): Buy organic groceries
Enter new description (press Enter to keep current):

✓ Todo updated successfully!
  ID: 1
  Title: Buy organic groceries
  Description: Get milk and bread
  Status: complete
```

### Deleting a Todo

1. Enter `4` to select "Delete Todo"
2. Enter the ID of the todo you want to delete
3. The todo will be permanently removed

**Example**:
```
Enter your choice (1-6): 4

--- Delete Todo ---
Enter todo ID: 1

✓ Todo deleted successfully!
  Deleted: "Buy organic groceries"
```

### Exiting the App

1. Enter `6` to select "Exit"
2. The application will close

**Example**:
```
Enter your choice (1-6): 6

Thank you for using Todo App!
```

## Common Workflows

### Daily Task Management

**Morning - Add tasks for the day**:
```
1. Add Todo → "Review project proposal"
1. Add Todo → "Team meeting at 2pm"
1. Add Todo → "Send status update email"
2. View Todos → See all 3 tasks
```

**During the day - Mark tasks complete**:
```
5. Mark Complete → ID 1 (after reviewing proposal)
5. Mark Complete → ID 2 (after team meeting)
2. View Todos → See 1 pending, 2 complete
```

**End of day - Clean up**:
```
4. Delete Todo → ID 1 (completed tasks)
4. Delete Todo → ID 2 (completed tasks)
2. View Todos → See only remaining tasks
```

### Quick Task Capture

**Add multiple tasks quickly**:
```
1. Add Todo → "Call client" → [Enter to skip description]
1. Add Todo → "Fix bug #123" → [Enter to skip description]
1. Add Todo → "Update documentation" → [Enter to skip description]
2. View Todos → See all 3 tasks
```

### Task Refinement

**Update task details as you learn more**:
```
3. Update Todo → ID 1
   → [Enter to keep title]
   → "Client prefers email communication"
2. View Todos → See updated description
```

## Important Notes

### Data Persistence

⚠️ **IMPORTANT**: All todos are stored in memory only. When you exit the application, all data is lost.

- Todos are NOT saved to disk
- Closing the terminal loses all data
- Restarting the app starts with an empty list
- This is expected Phase I behavior

**Workaround**: Keep the application running in a terminal window throughout your work session.

### ID Behavior

- IDs start at 1 and increment with each new todo
- IDs are NOT reused after deletion
- After restart, IDs reset to 1

**Example**:
```
Add todo → ID 1
Add todo → ID 2
Delete ID 1
Add todo → ID 3 (not ID 1)
```

### Input Validation

The app validates your input and provides helpful error messages:

**Empty title**:
```
Enter title:
✗ Error: Title cannot be empty. Please enter a valid title.
Enter title: _
```

**Invalid ID**:
```
Enter todo ID: 999
✗ Error: Todo with ID 999 not found.
```

**Invalid menu choice**:
```
Enter your choice (1-6): 7
✗ Error: Invalid choice. Please enter a number between 1 and 6.
Enter your choice (1-6): _
```

## Troubleshooting

### Problem: "python: command not found"

**Solution**: Python is not installed or not in PATH
- Install Python 3.13+ from python.org
- On Windows, try `py` instead of `python`
- On macOS/Linux, try `python3` instead of `python`

### Problem: "No module named 'src'"

**Solution**: You're not in the correct directory
- Navigate to the project root (Hackathon2/)
- Ensure `src/` directory exists
- Run `python src/main.py` from project root

### Problem: Application crashes on input

**Solution**: This should not happen - report as bug
- The app is designed to handle all invalid inputs gracefully
- If you encounter a crash, note the exact steps to reproduce

### Problem: Todos disappear

**Solution**: This is expected behavior
- Phase I does not persist data
- Todos are lost when the application exits
- Keep the app running to maintain your todo list

## Tips & Best Practices

### Effective Todo Management

1. **Use descriptive titles**: "Buy groceries" is better than "Shopping"
2. **Add context in descriptions**: Include details you'll need later
3. **Mark complete promptly**: Keep your list current
4. **Delete completed tasks**: Reduce clutter in your list
5. **Keep the app running**: Avoid data loss by not closing the terminal

### Keyboard Shortcuts

- **Enter**: Submit input or skip optional fields
- **Ctrl+C**: Force quit (data will be lost)
- **Ctrl+D** (Unix) / **Ctrl+Z** (Windows): EOF signal (may cause exit)

### Performance Tips

- The app handles 100+ todos efficiently
- No performance degradation expected in normal use
- If you notice slowness, restart the app (data will be lost)

## Next Steps

After mastering Phase I, look forward to Phase II features:
- **Persistent storage**: Todos saved to database
- **Web interface**: Access via browser
- **Multi-user support**: Separate todo lists per user
- **API access**: Integrate with other tools

For now, enjoy the simplicity of Phase I console-based todo management!

## Support

For issues or questions:
- Check this quickstart guide
- Review the CLI interface contract: `specs/001-python-console-todo/contracts/cli-interface.md`
- Review the specification: `specs/001-python-console-todo/spec.md`

## Version

- **Phase**: I (Console Application)
- **Date**: 2026-02-08
- **Status**: Ready for implementation
