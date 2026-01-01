"""
Task data model for the in-memory console todo app.
Represents a single todo item with an ID, title, and completion status.
"""
from dataclasses import dataclass
from typing import Optional


@dataclass
class Task:
    """
    Represents a single todo item.

    Attributes:
        id: Unique identifier for the task
        title: Description of the task
        completed: Boolean indicating whether the task is completed
    """
    id: int
    title: str
    completed: bool = False

    def __str__(self) -> str:
        """Return a string representation of the task."""
        status = "COMPLETED" if self.completed else "PENDING"
        return f"[{self.id}] {self.title} - {status}"

    def mark_complete(self) -> None:
        """Mark the task as complete."""
        self.completed = True

    def mark_incomplete(self) -> None:
        """Mark the task as incomplete."""
        self.completed = False