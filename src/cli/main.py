"""
Main CLI application for the in-memory console todo app.
Provides a menu-driven interface for managing todo items.
"""
from src.services.task_service import TaskService


class TodoApp:
    """
    Main application class that handles the CLI interface.
    """
    def __init__(self):
        self.task_service = TaskService()

    def display_menu(self):
        """Display the main menu options."""
        print("\n" + "="*40)
        print("         TODO LIST APPLICATION")
        print("="*40)
        print("1. Add new todo")
        print("2. View all todos")
        print("3. Mark todo as complete")
        print("4. Update todo description")
        print("5. Delete todo")
        print("6. Exit")
        print("="*40)

    def run(self):
        """Main application loop."""
        print("Welcome to the Todo List Application!")

        while True:
            self.display_menu()
            try:
                choice = input("Please select an option (1-6): ").strip()

                if choice == '1':
                    self.add_todo()
                elif choice == '2':
                    self.view_todos()
                elif choice == '3':
                    self.mark_complete()
                elif choice == '4':
                    self.update_todo()
                elif choice == '5':
                    self.delete_todo()
                elif choice == '6':
                    print("Thank you for using the Todo List Application. Goodbye!")
                    break
                else:
                    print("Invalid option. Please select a number between 1 and 6.")
            except KeyboardInterrupt:
                print("\n\nApplication interrupted. Goodbye!")
                break
            except Exception as e:
                print(f"An error occurred: {e}")

    def add_todo(self):
        """Handle adding a new todo."""
        try:
            title = input("Enter the task description: ").strip()
            if not title:
                print("Error: Task description cannot be empty.")
                return

            task = self.task_service.add_task(title)
            print(f"Successfully added task: {task}")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred while adding the task: {e}")

    def view_todos(self):
        """Handle viewing all todos."""
        tasks = self.task_service.get_all_tasks()

        if not tasks:
            print("\nYour todo list is empty.")
            return

        print("\nYour Todo List:")
        print("-" * 40)
        for task in tasks:
            print(task)
        print("-" * 40)

    def mark_complete(self):
        """Handle marking a todo as complete."""
        try:
            if not self.task_service.get_all_tasks():
                print("Your todo list is empty. Nothing to mark as complete.")
                return

            self.view_todos()
            task_id_input = input("Enter the ID of the task to mark as complete: ").strip()

            if not task_id_input.isdigit():
                print("Error: Please enter a valid task ID (number).")
                return

            task_id = int(task_id_input)
            success = self.task_service.mark_complete(task_id)

            if success:
                print(f"Task {task_id} marked as complete.")
            else:
                print(f"Error: Task with ID {task_id} not found.")
        except Exception as e:
            print(f"An unexpected error occurred while marking task as complete: {e}")

    def update_todo(self):
        """Handle updating a todo description."""
        try:
            if not self.task_service.get_all_tasks():
                print("Your todo list is empty. Nothing to update.")
                return

            self.view_todos()
            task_id_input = input("Enter the ID of the task to update: ").strip()

            if not task_id_input.isdigit():
                print("Error: Please enter a valid task ID (number).")
                return

            task_id = int(task_id_input)
            task = self.task_service.get_task_by_id(task_id)

            if not task:
                print(f"Error: Task with ID {task_id} not found.")
                return

            new_title = input(f"Enter new description for task {task_id} (current: '{task.title}'): ").strip()

            if not new_title:
                print("Error: Task description cannot be empty.")
                return

            success = self.task_service.update_task(task_id, new_title)

            if success:
                print(f"Task {task_id} updated successfully.")
            else:
                print(f"Error: Failed to update task with ID {task_id}.")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred while updating the task: {e}")

    def delete_todo(self):
        """Handle deleting a todo."""
        try:
            if not self.task_service.get_all_tasks():
                print("Your todo list is empty. Nothing to delete.")
                return

            self.view_todos()
            task_id_input = input("Enter the ID of the task to delete: ").strip()

            if not task_id_input.isdigit():
                print("Error: Please enter a valid task ID (number).")
                return

            task_id = int(task_id_input)
            success = self.task_service.delete_task(task_id)

            if success:
                print(f"Task {task_id} deleted successfully.")
            else:
                print(f"Error: Task with ID {task_id} not found.")
        except Exception as e:
            print(f"An unexpected error occurred while deleting the task: {e}")


def main():
    """Main entry point for the application."""
    app = TodoApp()
    app.run()


if __name__ == "__main__":
    main()