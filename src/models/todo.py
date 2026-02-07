"""
Data models for the todo application.
"""
from dataclasses import dataclass
from typing import Dict, List, Optional


@dataclass
class TodoTask:
    """
    Represents a single todo item with properties for identification, content, and status.
    """
    id: int
    description: str
    completed: bool = False

    def __post_init__(self):
        """Validate the task after initialization."""
        if self.id <= 0:
            raise ValueError("Task ID must be a positive integer")
        if not self.description or not self.description.strip():
            raise ValueError("Task description cannot be empty or contain only whitespace")
        if not isinstance(self.completed, bool):
            raise ValueError("Task completed status must be a boolean value")


class TodoList:
    """
    Collection of TodoTask objects stored in memory, supporting operations to add, remove, update, and retrieve tasks.
    """

    def __init__(self):
        self.tasks: Dict[int, TodoTask] = {}
        self.next_id: int = 1

    def add_task(self, description: str) -> int:
        """
        Creates new task with unique ID and returns the ID.

        Args:
            description: Text content describing the task

        Returns:
            int: The unique ID of the created task
        """
        if not description or not description.strip():
            raise ValueError("Task description cannot be empty or contain only whitespace")

        task_id = self.next_id
        task = TodoTask(id=task_id, description=description, completed=False)
        self.tasks[task_id] = task
        self.next_id += 1
        return task_id

    def get_task(self, task_id: int) -> Optional[TodoTask]:
        """
        Retrieves a task by its ID.

        Args:
            task_id: The unique identifier of the task

        Returns:
            TodoTask: The task object if found, None otherwise
        """
        return self.tasks.get(task_id)

    def get_all_tasks(self) -> List[TodoTask]:
        """
        Returns all tasks in the list.

        Returns:
            List[TodoTask]: All tasks in the list
        """
        return list(self.tasks.values())

    def update_task(self, task_id: int, description: str) -> bool:
        """
        Updates task description, returns True if successful.

        Args:
            task_id: The unique identifier of the task
            description: The new description for the task

        Returns:
            bool: True if the task was successfully updated, False otherwise
        """
        if task_id not in self.tasks:
            return False

        if not description or not description.strip():
            raise ValueError("Task description cannot be empty or contain only whitespace")

        self.tasks[task_id].description = description
        return True

    def complete_task(self, task_id: int) -> bool:
        """
        Marks task as completed, returns True if successful.

        Args:
            task_id: The unique identifier of the task

        Returns:
            bool: True if the task was successfully marked as completed, False otherwise
        """
        if task_id not in self.tasks:
            return False

        self.tasks[task_id].completed = True
        return True

    def incomplete_task(self, task_id: int) -> bool:
        """
        Marks task as incomplete, returns True if successful.

        Args:
            task_id: The unique identifier of the task

        Returns:
            bool: True if the task was successfully marked as incomplete, False otherwise
        """
        if task_id not in self.tasks:
            return False

        self.tasks[task_id].completed = False
        return True

    def delete_task(self, task_id: int) -> bool:
        """
        Removes task from list, returns True if successful.

        Args:
            task_id: The unique identifier of the task

        Returns:
            bool: True if the task was successfully removed, False otherwise
        """
        if task_id not in self.tasks:
            return False

        del self.tasks[task_id]
        return True