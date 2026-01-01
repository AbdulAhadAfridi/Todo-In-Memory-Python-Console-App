"""
Task service for the in-memory console todo app.
Handles all business logic for task operations using in-memory storage.
"""
from typing import List, Optional
from src.models.task import Task


class TaskService:
    """
    Service class that handles all task operations with in-memory storage.
    """
    def __init__(self):
        self._tasks: List[Task] = []
        self._next_id: int = 1

    def add_task(self, title: str) -> Task:
        """
        Add a new task to the in-memory store.

        Args:
            title: The title/description of the task

        Returns:
            The newly created Task object
        """
        if not title or not title.strip():
            raise ValueError("Task title cannot be empty or whitespace only")

        task = Task(id=self._next_id, title=title.strip())
        self._tasks.append(task)
        self._next_id += 1
        return task

    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks from the in-memory store.

        Returns:
            List of all Task objects
        """
        return self._tasks.copy()

    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Get a specific task by its ID.

        Args:
            task_id: The ID of the task to retrieve

        Returns:
            The Task object if found, None otherwise
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def mark_complete(self, task_id: int) -> bool:
        """
        Mark a task as complete.

        Args:
            task_id: The ID of the task to mark complete

        Returns:
            True if the task was found and updated, False otherwise
        """
        task = self.get_task_by_id(task_id)
        if task:
            task.mark_complete()
            return True
        return False

    def update_task(self, task_id: int, new_title: str) -> bool:
        """
        Update the title of an existing task.

        Args:
            task_id: The ID of the task to update
            new_title: The new title for the task

        Returns:
            True if the task was found and updated, False otherwise
        """
        if not new_title or not new_title.strip():
            raise ValueError("Task title cannot be empty or whitespace only")

        task = self.get_task_by_id(task_id)
        if task:
            task.title = new_title.strip()
            return True
        return False

    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task from the store.

        Args:
            task_id: The ID of the task to delete

        Returns:
            True if the task was found and deleted, False otherwise
        """
        task = self.get_task_by_id(task_id)
        if task:
            self._tasks.remove(task)
            return True
        return False

    def get_next_id(self) -> int:
        """
        Get the next available ID for a new task.

        Returns:
            The next available ID
        """
        return self._next_id