"""Main entry point for the Todo application."""

from src.services.todo_service import TodoService
from src.ui.console import Console


def main():
    """Run the todo application with menu-driven interface."""
    service = TodoService()
    console = Console()

    while True:
        console.display_menu()
        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            console.handle_add_todo(service)
        elif choice == "2":
            console.handle_view_todos(service)
        elif choice == "3":
            console.handle_update_todo(service)
        elif choice == "4":
            console.handle_delete_todo(service)
        elif choice == "5":
            console.handle_mark_complete(service)
        elif choice == "6":
            print("\nThank you for using Todo App!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 6.")


if __name__ == "__main__":
    main()
