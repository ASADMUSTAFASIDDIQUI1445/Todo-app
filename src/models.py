from dataclasses import dataclass
from typing import Optional


@dataclass
class Task:
    """
    Represents a task in the todo list.

    Attributes:
        id: Unique identifier for the task (auto-incremented)
        title: Required title of the task (max 200 characters)
        description: Optional description of the task (max 1000 characters)
        completed: Boolean indicating if the task is completed (default: False)
    """
    id: int
    title: str
    description: Optional[str] = None
    completed: bool = False

    def __post_init__(self):
        """Validate the task after initialization."""
        if not self.title or not self.title.strip():
            raise ValueError("Task title cannot be empty or whitespace only")
        if len(self.title) > 200:
            raise ValueError("Task title cannot exceed 200 characters")
        if self.description and len(self.description) > 1000:
            raise ValueError("Task description cannot exceed 1000 characters")

    def __str__(self) -> str:
        """Return a string representation of the task for display."""
        status = "✓" if self.completed else "○"
        desc = f"\n    {self.description}" if self.description else ""
        return f"[{status}] {self.id}. {self.title}{desc}"