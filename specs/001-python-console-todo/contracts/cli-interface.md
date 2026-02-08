# CLI Interface Contract: Python Console Todo App (Phase I)

**Feature**: 001-python-console-todo
**Date**: 2026-02-08
**Purpose**: Define the console interface contract for user interactions

## Overview

This document specifies the exact console interface behavior for the Python Console Todo App. It defines menu structure, input formats, output formats, and error messages to ensure consistent user experience.

## Application Lifecycle

### Startup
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

Enter your choice (1-6): _
```

### Exit
```
Enter your choice (1-6): 6

Thank you for using Todo App!
[Program terminates]
```

## Menu Operations

### Operation 1: Add Todo

**Input Flow**:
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

[Return to main menu]
```

**Empty Title Error**:
```
Enter title:
✗ Error: Title cannot be empty. Please enter a valid title.
Enter title: _
```

**Success Output Format**:
- Confirmation message with checkmark
- Display all todo attributes
- Return to main menu

### Operation 2: View Todos

**With Todos**:
```
Enter your choice (1-6): 2

--- All Todos ---

ID: 1
Title: Buy groceries
Description: Get milk and bread
Status: pending
Created: 2026-02-08 14:30:15

ID: 2
Title: Call dentist
Description:
Status: complete
Created: 2026-02-08 14:32:45

Total: 2 todos (1 pending, 1 complete)

[Return to main menu]
```

**Empty List**:
```
Enter your choice (1-6): 2

--- All Todos ---

No todos found. Add your first todo!

[Return to main menu]
```

**Output Format**:
- Each todo separated by blank line
- All attributes displayed
- Summary line with counts
- Empty description shown as blank (not "None")

### Operation 3: Update Todo

**Input Flow**:
```
Enter your choice (1-6): 3

--- Update Todo ---
Enter todo ID: 1
Enter new title (press Enter to keep current): Buy organic groceries
Enter new description (press Enter to keep current): Get organic milk and whole grain bread

✓ Todo updated successfully!
  ID: 1
  Title: Buy organic groceries
  Description: Get organic milk and whole grain bread
  Status: pending

[Return to main menu]
```

**Keep Current Values**:
```
Enter new title (press Enter to keep current): [Enter]
Enter new description (press Enter to keep current): Updated description only

✓ Todo updated successfully!
  [Shows updated todo with original title, new description]
```

**Invalid ID Error**:
```
Enter todo ID: 999
✗ Error: Todo with ID 999 not found.

[Return to main menu]
```

**Non-Numeric ID Error**:
```
Enter todo ID: abc
✗ Error: Invalid ID. Please enter a number.
Enter todo ID: _
```

### Operation 4: Delete Todo

**Input Flow**:
```
Enter your choice (1-6): 4

--- Delete Todo ---
Enter todo ID: 1

✓ Todo deleted successfully!
  Deleted: "Buy groceries"

[Return to main menu]
```

**Invalid ID Error**:
```
Enter todo ID: 999
✗ Error: Todo with ID 999 not found.

[Return to main menu]
```

### Operation 5: Mark Complete

**Input Flow**:
```
Enter your choice (1-6): 5

--- Mark Complete ---
Enter todo ID: 1

✓ Todo marked as complete!
  ID: 1
  Title: Buy groceries
  Status: complete

[Return to main menu]
```

**Already Complete**:
```
Enter todo ID: 1

ℹ Todo is already marked as complete.
  ID: 1
  Title: Buy groceries
  Status: complete

[Return to main menu]
```

**Invalid ID Error**:
```
Enter todo ID: 999
✗ Error: Todo with ID 999 not found.

[Return to main menu]
```

## Input Validation Rules

### Menu Choice
- **Valid**: 1, 2, 3, 4, 5, 6
- **Invalid**: Any other input
- **Error Message**: `✗ Error: Invalid choice. Please enter a number between 1 and 6.`
- **Behavior**: Re-prompt for valid input

### Todo ID
- **Valid**: Positive integers (1, 2, 3, ...)
- **Invalid**: Non-numeric, zero, negative, non-existent ID
- **Error Messages**:
  - Non-numeric: `✗ Error: Invalid ID. Please enter a number.`
  - Non-existent: `✗ Error: Todo with ID {id} not found.`
- **Behavior**: Re-prompt for numeric input, return to menu for non-existent ID

### Title
- **Valid**: Any non-empty string after stripping whitespace
- **Invalid**: Empty string or only whitespace
- **Error Message**: `✗ Error: Title cannot be empty. Please enter a valid title.`
- **Behavior**: Re-prompt until valid title provided

### Description
- **Valid**: Any string including empty (optional field)
- **Invalid**: None (all inputs accepted)
- **Behavior**: Empty input (Enter) results in empty string

## Output Formatting Standards

### Success Messages
- Prefix: `✓` (checkmark)
- Format: `✓ {Action} successfully!`
- Examples:
  - `✓ Todo added successfully!`
  - `✓ Todo updated successfully!`
  - `✓ Todo deleted successfully!`
  - `✓ Todo marked as complete!`

### Error Messages
- Prefix: `✗` (cross mark)
- Format: `✗ Error: {Description}`
- Examples:
  - `✗ Error: Title cannot be empty. Please enter a valid title.`
  - `✗ Error: Todo with ID 5 not found.`
  - `✗ Error: Invalid choice. Please enter a number between 1 and 6.`

### Info Messages
- Prefix: `ℹ` (info symbol)
- Format: `ℹ {Information}`
- Example:
  - `ℹ Todo is already marked as complete.`

### Section Headers
- Format: `--- {Section Name} ---`
- Examples:
  - `--- Add Todo ---`
  - `--- All Todos ---`
  - `--- Update Todo ---`

## Error Handling

### Graceful Degradation
- Application MUST NOT crash on invalid input
- All errors MUST display clear message and recover
- User MUST be able to return to main menu after any error

### Input Re-prompting
- Numeric inputs (menu choice, ID): Re-prompt on invalid format
- Text inputs (title): Re-prompt on validation failure
- Optional inputs (description): Accept any input including empty

### Edge Cases
- Empty todo list: Display friendly message, not error
- Already complete todo: Display info message, not error
- Very long titles/descriptions: Accept without truncation
- Special characters in text: Accept as-is (no sanitization needed for console)

## Performance Requirements

- Menu display: Instant (<100ms)
- Add operation: <1 second
- View operation: <1 second for 100 todos
- Update/Delete/Mark Complete: <1 second

## Accessibility Considerations

- Clear, readable text output
- Consistent formatting across all operations
- Descriptive error messages
- No color dependencies (works in any terminal)
- No special terminal features required (basic text I/O only)
