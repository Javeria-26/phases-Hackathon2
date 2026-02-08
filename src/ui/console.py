"""Console UI for the todo application."""


class Console:
    """Handles console input/output and menu display."""

    def display_menu(self):
        """Display the main menu with 6 options."""
        print("\nTodo Application - Phase I")
        print("=" * 26)
        print("\nMain Menu:")
        print("1. Add Todo")
        print("2. View Todos")
        print("3. Update Todo")
        print("4. Delete Todo")
        print("5. Mark Complete")
        print("6. Exit")
        print()

    def get_numeric_input(self, prompt: str) -> int:
        """Get and validate numeric input from user.

        Args:
            prompt: The prompt message to display

        Returns:
            Valid integer input from user

        Raises:
            ValueError: If input cannot be converted to integer
        """
        while True:
            user_input = input(prompt).strip()
            try:
                return int(user_input)
            except ValueError:
                print("[X] Error: Invalid ID. Please enter a number.")

    def get_non_empty_string(self, prompt: str) -> str:
        """Get and validate non-empty string input from user.

        Args:
            prompt: The prompt message to display

        Returns:
            Non-empty string input from user
        """
        while True:
            user_input = input(prompt).strip()
            if user_input:
                return user_input
            print("[X] Error: Title cannot be empty. Please enter a valid title.")

    def handle_add_todo(self, service) -> None:
        """Handle adding a new todo.

        Args:
            service: TodoService instance to add the todo
        """
        print("\n--- Add Todo ---")
        title = self.get_non_empty_string("Enter title: ")
        description = input("Enter description (optional, press Enter to skip): ").strip()

        try:
            todo = service.add_todo(title, description)
            print(f"\n[OK] Todo added successfully!")
            print(f"  ID: {todo.id}")
            print(f"  Title: {todo.title}")
            print(f"  Description: {todo.description}")
            print(f"  Status: {todo.status}")
        except ValueError as e:
            print(f"\n[X] Error: {e}")

    def handle_view_todos(self, service) -> None:
        """Handle viewing all todos.

        Args:
            service: TodoService instance to retrieve todos
        """
        print("\n--- All Todos ---\n")
        todos = service.get_all_todos()

        if not todos:
            print("No todos found. Add your first todo!\n")
            return

        for todo in todos:
            print(f"ID: {todo.id}")
            print(f"Title: {todo.title}")
            print(f"Description: {todo.description}")
            print(f"Status: {todo.status}")
            print(f"Created: {todo.created_at.strftime('%Y-%m-%d %H:%M:%S')}")
            print()

        # Summary line
        pending_count = sum(1 for t in todos if t.status == "pending")
        complete_count = sum(1 for t in todos if t.status == "complete")
        print(f"Total: {len(todos)} todos ({pending_count} pending, {complete_count} complete)\n")

    def handle_mark_complete(self, service) -> None:
        """Handle marking a todo as complete.

        Args:
            service: TodoService instance to mark the todo
        """
        print("\n--- Mark Complete ---")
        todo_id = self.get_numeric_input("Enter todo ID: ")

        success, message = service.mark_complete(todo_id)

        if success:
            todo = service.find_todo_by_id(todo_id)
            if todo:
                if "already" in message:
                    print(f"\n[INFO] {message}")
                else:
                    print(f"\n[OK] {message}")
                print(f"  ID: {todo.id}")
                print(f"  Title: {todo.title}")
                print(f"  Status: {todo.status}")
        else:
            print(f"\n[X] Error: {message}")

    def handle_update_todo(self, service) -> None:
        """Handle updating a todo's title and/or description.

        Args:
            service: TodoService instance to update the todo
        """
        print("\n--- Update Todo ---")
        todo_id = self.get_numeric_input("Enter todo ID: ")

        # First check if todo exists
        todo = service.find_todo_by_id(todo_id)
        if todo is None:
            print(f"\n✗ Error: Todo with ID {todo_id} not found.")
            return

        # Get new title (optional - press Enter to keep current)
        print(f"Current title: {todo.title}")
        new_title_input = input("Enter new title (press Enter to keep current): ").strip()
        new_title = new_title_input if new_title_input else None

        # Get new description (optional - press Enter to keep current)
        print(f"Current description: {todo.description}")
        new_description_input = input("Enter new description (press Enter to keep current): ")
        # For description, we need to distinguish between "keep current" (None) and "set to empty" (empty string after stripping)
        # If user presses Enter without any input, keep current (None)
        # If user enters spaces and we strip to empty, that's intentional empty string
        if new_description_input == "":
            new_description = None  # Keep current
        else:
            new_description = new_description_input.strip()

        # Update the todo
        success, message, updated_todo = service.update_todo(todo_id, new_title, new_description)

        if success and updated_todo:
            print(f"\n[OK] {message}")
            print(f"  ID: {updated_todo.id}")
            print(f"  Title: {updated_todo.title}")
            print(f"  Description: {updated_todo.description}")
            print(f"  Status: {updated_todo.status}")
        else:
            print(f"\n[X] Error: {message}")

    def handle_delete_todo(self, service) -> None:
        """Handle deleting a todo by its ID.

        Args:
            service: TodoService instance to delete the todo
        """
        print("\n--- Delete Todo ---")
        todo_id = self.get_numeric_input("Enter todo ID: ")

        success, message, deleted_title = service.delete_todo(todo_id)

        if success and deleted_title:
            print(f"\n[OK] {message}")
            print(f'  Deleted: "{deleted_title}"')
        else:
            print(f"\n[X] Error: {message}")






