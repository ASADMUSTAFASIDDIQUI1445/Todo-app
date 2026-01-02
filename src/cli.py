from typing import Optional
from todo_manager import TodoManager


class CLI:
    """
    Command-line interface for the Todo Console Application.
    """

    def __init__(self):
        """Initialize the CLI with a TodoManager instance."""
        self.todo_manager = TodoManager()

    def display_menu(self):
        """Display the main menu options."""
        print("\n" + "="*40)
        print("         TODO CONSOLE APPLICATION")
        print("="*40)
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Complete/Incomplete")
        print("6. Exit")
        print("-"*40)

    def get_user_choice(self) -> int:
        """
        Get and validate user menu choice.

        Returns:
            The selected menu option (1-6)
        """
        while True:
            try:
                choice = input("Select an option (1-6): ").strip()
                if not choice:
                    print("Error: Please enter a number between 1 and 6.")
                    continue
                choice_num = int(choice)
                if 1 <= choice_num <= 6:
                    return choice_num
                else:
                    print("Error: Please enter a number between 1 and 6.")
            except ValueError:
                print("Error: Invalid input. Please enter a number between 1 and 6.")

    def add_task(self):
        """Handle adding a new task."""
        print("\n--- Add New Task ---")
        title = input("Enter task title: ").strip()

        if not title:
            print("Task title cannot be empty.")
            return

        description = input("Enter task description (optional, press Enter to skip): ").strip()
        if not description:  # If empty, set to None
            description = None

        try:
            task_id = self.todo_manager.add_task(title, description)
            print(f"Task added successfully with ID: {task_id}")
        except ValueError as e:
            print(f"Error: {e}")

    def view_tasks(self):
        """Handle viewing all tasks."""
        print("\n--- View All Tasks ---")
        tasks = self.todo_manager.list_tasks()

        if not tasks:
            print("No tasks found.")
            return

        for task in tasks:
            print(task)

    def update_task(self):
        """Handle updating an existing task."""
        print("\n--- Update Task ---")
        tasks = self.todo_manager.list_tasks()

        if not tasks:
            print("No tasks available to update.")
            return

        print("Current tasks:")
        for task in tasks:
            print(task)

        try:
            task_id = int(input("\nEnter task ID to update: ").strip())
        except ValueError:
            print("Invalid task ID. Please enter a number.")
            return

        # Check if task exists
        existing_task = self.todo_manager.get_task_by_id(task_id)
        if not existing_task:
            print(f"Task with ID {task_id} not found.")
            return

        print(f"Current task: {existing_task}")

        new_title = input(f"Enter new title (current: '{existing_task.title}', press Enter to keep current): ").strip()
        new_title = new_title if new_title else None  # Use None if user pressed Enter to keep current

        new_description = input(f"Enter new description (current: '{existing_task.description or 'None'}', press Enter to keep current): ").strip()
        new_description = new_description if new_description else None  # Use None if user pressed Enter to keep current

        try:
            success = self.todo_manager.update_task(task_id, new_title, new_description)
            if success:
                print("Task updated successfully.")
            else:
                print("Failed to update task.")
        except ValueError as e:
            print(f"Error: {e}")

    def delete_task(self):
        """Handle deleting a task."""
        print("\n--- Delete Task ---")
        tasks = self.todo_manager.list_tasks()

        if not tasks:
            print("No tasks available to delete.")
            return

        print("Current tasks:")
        for task in tasks:
            print(task)

        try:
            task_id = int(input("\nEnter task ID to delete: ").strip())
        except ValueError:
            print("Invalid task ID. Please enter a number.")
            return

        success = self.todo_manager.delete_task(task_id)
        if success:
            print(f"Task with ID {task_id} deleted successfully.")
        else:
            print(f"Task with ID {task_id} not found.")

    def toggle_task_status(self):
        """Handle toggling task completion status."""
        print("\n--- Mark Task Complete/Incomplete ---")
        tasks = self.todo_manager.list_tasks()

        if not tasks:
            print("No tasks available to mark.")
            return

        print("Current tasks:")
        for task in tasks:
            print(task)

        try:
            task_id = int(input("\nEnter task ID to toggle status: ").strip())
        except ValueError:
            print("Invalid task ID. Please enter a number.")
            return

        success = self.todo_manager.toggle_complete(task_id)
        if success:
            task = self.todo_manager.get_task_by_id(task_id)
            status = "completed" if task.completed else "incomplete"
            print(f"Task with ID {task_id} marked as {status}.")
        else:
            print(f"Task with ID {task_id} not found.")

    def run(self):
        """Run the main application loop."""
        print("Welcome to the Todo Console Application!")

        while True:
            self.display_menu()
            choice = self.get_user_choice()

            if choice == 1:
                self.add_task()
            elif choice == 2:
                self.view_tasks()
            elif choice == 3:
                self.update_task()
            elif choice == 4:
                self.delete_task()
            elif choice == 5:
                self.toggle_task_status()
            elif choice == 6:
                print("\nThank you for using the Todo Console Application. Goodbye!")
                break
            else:
                print("Invalid option selected.")

            # Pause to let user see the result before showing the menu again
            input("\nPress Enter to continue...")