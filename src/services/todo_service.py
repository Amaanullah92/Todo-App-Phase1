"""
Business logic for todo operations.
"""
from typing import List, Optional
from src.models.todo import TodoList, TodoTask
from src.lib.validators import validate_task_description, validate_task_id


class TodoService:
    """
    Business logic for todo operations.
    """

    def __init__(self):
        self.todo_list = TodoList()

    def add_task(self, description: str) -> int:
        """
        Adds a new task with the given description.

        Args:
            description: The description of the task to add

        Returns:
            int: The ID of the newly created task

        Raises:
            ValueError: If the description is invalid
        """
        if not validate_task_description(description):
            raise ValueError("Task description cannot be empty or contain only whitespace")

        return self.todo_list.add_task(description)

    def list_tasks(self) -> List[TodoTask]:
        """
        Returns all tasks in the todo list.

        Returns:
            List[TodoTask]: All tasks in the list
        """
        return self.todo_list.get_all_tasks()

    def get_task(self, task_id: int) -> Optional[TodoTask]:
        """
        Gets a specific task by its ID.

        Args:
            task_id: The ID of the task to retrieve

        Returns:
            TodoTask: The task if found, None otherwise
        """
        if not validate_task_id(task_id):
            return None
        return self.todo_list.get_task(task_id)

    def update_task(self, task_id: int, description: str) -> bool:
        """
        Updates the description of a task.

        Args:
            task_id: The ID of the task to update
            description: The new description for the task

        Returns:
            bool: True if the task was successfully updated, False otherwise
        """
        if not validate_task_id(task_id):
            return False
        if not validate_task_description(description):
            raise ValueError("Task description cannot be empty or contain only whitespace")

        return self.todo_list.update_task(task_id, description)

    def complete_task(self, task_id: int) -> bool:
        """
        Marks a task as complete.

        Args:
            task_id: The ID of the task to mark as complete

        Returns:
            bool: True if the task was successfully marked as complete, False otherwise
        """
        if not validate_task_id(task_id):
            return False
        return self.todo_list.complete_task(task_id)

    def incomplete_task(self, task_id: int) -> bool:
        """
        Marks a task as incomplete.

        Args:
            task_id: The ID of the task to mark as incomplete

        Returns:
            bool: True if the task was successfully marked as incomplete, False otherwise
        """
        if not validate_task_id(task_id):
            return False
        return self.todo_list.incomplete_task(task_id)

    def delete_task(self, task_id: int) -> bool:
        """
        Deletes a task.

        Args:
            task_id: The ID of the task to delete

        Returns:
            bool: True if the task was successfully deleted, False otherwise
        """
        if not validate_task_id(task_id):
            return False
        return self.todo_list.delete_task(task_id)