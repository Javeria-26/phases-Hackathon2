"""Todo service layer for business logic and data management."""

from typing import Optional
from src.models.todo import Todo


class TodoService:
    """Service class for managing todo operations.

    Handles all CRUD operations for todos with in-memory storage.
    """

    def __init__(self):
        """Initialize the service with empty todos list and ID counter."""
        self.todos: list[Todo] = []
        self.next_id: int = 1

    def add_todo(self, title: str, description: str = "") -> Todo:
        """Add a new todo to the list.

        Args:
            title: Task title (required, non-empty)
            description: Optional task details (defaults to empty string)

        Returns:
            The created Todo object

        Raises:
            ValueError: If title is empty or invalid
        """
        # Validate title is non-empty
        if not title or not title.strip():
            raise ValueError("Title cannot be empty")

        # Create new todo with current next_id
        todo = Todo(
            id=self.next_id,
            title=title.strip(),
            description=description.strip()
        )

        # Add to list and increment counter
        self.todos.append(todo)
        self.next_id += 1

        return todo

    def get_all_todos(self) -> list[Todo]:
        """Get all todos in the list.

        Returns:
            List of all Todo objects (may be empty)
        """
        return self.todos

    def find_todo_by_id(self, todo_id: int) -> Optional[Todo]:
        """Find a todo by its ID.

        Args:
            todo_id: The ID of the todo to find

        Returns:
            The Todo object if found, None otherwise
        """
        for todo in self.todos:
            if todo.id == todo_id:
                return todo
        return None

    def mark_complete(self, todo_id: int) -> tuple[bool, str]:
        """Mark a todo as complete by its ID.

        Args:
            todo_id: The ID of the todo to mark complete

        Returns:
            Tuple of (success: bool, message: str)
            - (True, message) if todo was marked complete or already complete
            - (False, error_message) if todo not found
        """
        todo = self.find_todo_by_id(todo_id)

        if todo is None:
            return False, f"Todo with ID {todo_id} not found."

        if todo.status == "complete":
            return True, f"Todo is already marked as complete."

        todo.status = "complete"
        return True, f"Todo marked as complete!"

    def update_todo(self, todo_id: int, new_title: Optional[str] = None, new_description: Optional[str] = None) -> tuple[bool, str, Optional[Todo]]:
        """Update a todo's title and/or description by its ID.

        Args:
            todo_id: The ID of the todo to update
            new_title: New title (None to keep current)
            new_description: New description (None to keep current)

        Returns:
            Tuple of (success: bool, message: str, todo: Optional[Todo])
            - (True, message, todo) if todo was updated
            - (False, error_message, None) if todo not found
        """
        todo = self.find_todo_by_id(todo_id)

        if todo is None:
            return False, f"Todo with ID {todo_id} not found.", None

        # Update title if provided
        if new_title is not None and new_title.strip():
            todo.title = new_title.strip()

        # Update description if provided (can be empty string)
        if new_description is not None:
            todo.description = new_description.strip()

        return True, "Todo updated successfully!", todo

    def delete_todo(self, todo_id: int) -> tuple[bool, str, Optional[str]]:
        """Delete a todo by its ID.

        Args:
            todo_id: The ID of the todo to delete

        Returns:
            Tuple of (success: bool, message: str, deleted_title: Optional[str])
            - (True, message, title) if todo was deleted
            - (False, error_message, None) if todo not found
        """
        todo = self.find_todo_by_id(todo_id)

        if todo is None:
            return False, f"Todo with ID {todo_id} not found.", None

        deleted_title = todo.title
        self.todos.remove(todo)
        return True, "Todo deleted successfully!", deleted_title



