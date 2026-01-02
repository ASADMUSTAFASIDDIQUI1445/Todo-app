from typing import List, Optional
from models import Task


class TaskNotFoundError(Exception):
    """Raised when a task with the specified ID is not found."""
    pass


class InvalidTaskError(Exception):
    """Raised when a task has invalid data."""
    pass


class TodoManager:
    """
    Manages tasks in memory with CRUD operations.
    """

    def __init__(self):
        """Initialize the TodoManager with an empty task list and ID counter."""
        self._tasks: List[Task] = []
        self._next_id = 1

    def _get_next_id(self) -> int:
        """Get the next available ID and increment the counter."""
        new_id = self._next_id
        self._next_id += 1
        return new_id

    def add_task(self, title: str, description: Optional[str] = None) -> int:
        """
        Add a new task with the given title and optional description.

        Args:
            title: The task title (required)
            description: The task description (optional)

        Returns:
            The ID of the newly created task

        Raises:
            ValueError: If the title is empty or exceeds length limits
        """
        # Validate inputs
        if not title or not title.strip():
            raise ValueError("Task title cannot be empty or whitespace only")

        # Create task with auto-incremented ID
        task_id = self._get_next_id()
        task = Task(id=task_id, title=title.strip(), description=description)
        self._tasks.append(task)
        return task_id

    def list_tasks(self) -> List[Task]:
        """
        Get all tasks.

        Returns:
            A list of all tasks
        """
        return self._tasks.copy()  # Return a copy to prevent external modification

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Get a task by its ID.

        Args:
            task_id: The ID of the task to retrieve

        Returns:
            The task if found, None otherwise
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def update_task(self, task_id: int, title: Optional[str] = None, description: Optional[str] = None) -> bool:
        """
        Update an existing task's title and/or description.

        Args:
            task_id: The ID of the task to update
            title: New title (optional)
            description: New description (optional)

        Returns:
            True if the task was updated, False if task was not found

        Raises:
            ValueError: If the new title is empty or exceeds length limits
        """
        task = self.get_task_by_id(task_id)
        if not task:
            return False

        # Use existing values if new values are not provided
        new_title = title if title is not None else task.title
        new_description = description if description is not None else task.description

        # Validate the new title if it's being updated
        if title is not None:
            if not title or not title.strip():
                raise ValueError("Task title cannot be empty or whitespace only")

        # Create a new task with updated values
        updated_task = Task(
            id=task.id,
            title=new_title.strip() if new_title else new_title,
            description=new_description,
            completed=task.completed
        )

        # Replace the old task with the updated one
        index = self._tasks.index(task)
        self._tasks[index] = updated_task
        return True

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id: The ID of the task to delete

        Returns:
            True if the task was deleted, False if task was not found
        """
        task = self.get_task_by_id(task_id)
        if not task:
            return False

        self._tasks.remove(task)
        return True

    def toggle_complete(self, task_id: int) -> bool:
        """
        Toggle the completion status of a task.

        Args:
            task_id: The ID of the task to toggle

        Returns:
            True if the task status was toggled, False if task was not found
        """
        task = self.get_task_by_id(task_id)
        if not task:
            return False

        task.completed = not task.completed
        return True