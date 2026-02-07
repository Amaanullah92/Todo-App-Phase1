"""
Unit tests for todo services.
"""
import pytest
from src.services.todo_service import TodoService


def test_todo_service_add_task():
    """Test adding a task through the service."""
    service = TodoService()

    # Add a task
    task_id = service.add_task("Buy groceries")

    # Verify the task was added
    assert task_id == 1
    task = service.get_task(task_id)
    assert task is not None
    assert task.description == "Buy groceries"
    assert task.completed is False


def test_todo_service_add_multiple_tasks():
    """Test adding multiple tasks through the service."""
    service = TodoService()

    # Add first task
    id1 = service.add_task("First task")
    # Add second task
    id2 = service.add_task("Second task")

    # Verify both tasks were added with unique IDs
    assert id1 == 1
    assert id2 == 2

    # Verify both tasks exist
    task1 = service.get_task(1)
    task2 = service.get_task(2)
    assert task1.description == "First task"
    assert task2.description == "Second task"


def test_todo_service_add_task_invalid_description():
    """Test adding a task with invalid description raises ValueError."""
    service = TodoService()

    with pytest.raises(ValueError):
        service.add_task("")

    with pytest.raises(ValueError):
        service.add_task("   ")


def test_todo_service_list_tasks():
    """Test listing all tasks through the service."""
    service = TodoService()

    # Add some tasks
    service.add_task("First task")
    service.add_task("Second task")

    # Get all tasks
    tasks = service.list_tasks()

    # Verify we have 2 tasks
    assert len(tasks) == 2

    # Verify the descriptions are correct
    descriptions = [task.description for task in tasks]
    assert "First task" in descriptions
    assert "Second task" in descriptions


def test_todo_service_list_tasks_empty():
    """Test listing tasks when there are no tasks."""
    service = TodoService()

    tasks = service.list_tasks()
    assert len(tasks) == 0


def test_todo_service_list_tasks_functionality():
    """Test the service's list_tasks functionality."""
    service = TodoService()

    # Initially empty
    tasks = service.list_tasks()
    assert len(tasks) == 0

    # Add some tasks
    service.add_task("First task")
    service.add_task("Second task")
    service.add_task("Third task")

    # List all tasks
    tasks = service.list_tasks()
    assert len(tasks) == 3

    # Verify all tasks are present
    descriptions = [task.description for task in tasks]
    assert "First task" in descriptions
    assert "Second task" in descriptions
    assert "Third task" in descriptions

    # Verify they have correct IDs
    ids = [task.id for task in tasks]
    assert 1 in ids
    assert 2 in ids
    assert 3 in ids

    # Verify completion status
    for task in tasks:
        assert task.completed is False  # Since we didn't complete any


def test_todo_service_get_task():
    """Test getting a specific task through the service."""
    service = TodoService()

    # Add a task
    task_id = service.add_task("Test task")

    # Retrieve the task
    task = service.get_task(task_id)

    # Verify the task details
    assert task is not None
    assert task.id == task_id
    assert task.description == "Test task"
    assert task.completed is False


def test_todo_service_get_nonexistent_task():
    """Test getting a non-existent task returns None."""
    service = TodoService()

    task = service.get_task(999)
    assert task is None


def test_todo_service_update_task():
    """Test updating a task through the service."""
    service = TodoService()

    # Add a task
    task_id = service.add_task("Original task")

    # Update the task
    success = service.update_task(task_id, "Updated task")

    # Verify the update was successful
    assert success is True

    # Get the updated task
    task = service.get_task(task_id)
    assert task.description == "Updated task"


def test_todo_service_update_nonexistent_task():
    """Test updating a non-existent task returns False."""
    service = TodoService()

    success = service.update_task(999, "Updated task")
    assert success is False


def test_todo_service_update_task_invalid_description():
    """Test updating a task with invalid description raises ValueError."""
    service = TodoService()

    # Add a task
    task_id = service.add_task("Original task")

    # Try to update with invalid description
    with pytest.raises(ValueError):
        service.update_task(task_id, "")

    with pytest.raises(ValueError):
        service.update_task(task_id, "   ")


def test_todo_service_complete_task():
    """Test marking a task as complete through the service."""
    service = TodoService()

    # Add a task
    task_id = service.add_task("Test task")

    # Initially, the task should be incomplete
    task = service.get_task(task_id)
    assert task.completed is False

    # Mark as complete
    success = service.complete_task(task_id)

    # Verify the task was marked as complete
    assert success is True
    task = service.get_task(task_id)
    assert task.completed is True


def test_todo_service_complete_nonexistent_task():
    """Test marking a non-existent task as complete returns False."""
    service = TodoService()

    success = service.complete_task(999)
    assert success is False


def test_todo_service_incomplete_task():
    """Test marking a task as incomplete through the service."""
    service = TodoService()

    # Add and complete a task
    task_id = service.add_task("Test task")
    service.complete_task(task_id)

    # Verify it's complete
    task = service.get_task(task_id)
    assert task.completed is True

    # Mark as incomplete
    success = service.incomplete_task(task_id)

    # Verify the task was marked as incomplete
    assert success is True
    task = service.get_task(task_id)
    assert task.completed is False


def test_todo_service_incomplete_nonexistent_task():
    """Test marking a non-existent task as incomplete returns False."""
    service = TodoService()

    success = service.incomplete_task(999)
    assert success is False


def test_todo_service_delete_task():
    """Test deleting a task through the service."""
    service = TodoService()

    # Add a task
    task_id = service.add_task("Test task")

    # Verify the task exists
    task = service.get_task(task_id)
    assert task is not None

    # Delete the task
    success = service.delete_task(task_id)

    # Verify the task was deleted
    assert success is True
    task = service.get_task(task_id)
    assert task is None


def test_todo_service_delete_nonexistent_task():
    """Test deleting a non-existent task returns False."""
    service = TodoService()

    success = service.delete_task(999)
    assert success is False


def test_todo_service_complete_task():
    """Test the service's complete_task functionality."""
    service = TodoService()

    # Add a task
    task_id = service.add_task("Test task")

    # Initially, the task should be incomplete
    task = service.get_task(task_id)
    assert task.completed is False

    # Complete the task
    success = service.complete_task(task_id)
    assert success is True

    # Verify the task is now complete
    task = service.get_task(task_id)
    assert task.completed is True


def test_todo_service_complete_nonexistent_task():
    """Test the service's complete_task with non-existent task."""
    service = TodoService()

    success = service.complete_task(999)
    assert success is False


def test_todo_service_incomplete_task():
    """Test the service's incomplete_task functionality."""
    service = TodoService()

    # Add and complete a task
    task_id = service.add_task("Test task")
    service.complete_task(task_id)

    # Verify the task is complete
    task = service.get_task(task_id)
    assert task.completed is True

    # Mark the task as incomplete
    success = service.incomplete_task(task_id)
    assert success is True

    # Verify the task is now incomplete
    task = service.get_task(task_id)
    assert task.completed is False


def test_todo_service_incomplete_nonexistent_task():
    """Test the service's incomplete_task with non-existent task."""
    service = TodoService()

    success = service.incomplete_task(999)
    assert success is False


def test_todo_service_update_task():
    """Test the service's update_task functionality."""
    service = TodoService()

    # Add a task
    task_id = service.add_task("Original task")

    # Update the task
    success = service.update_task(task_id, "Updated task")
    assert success is True

    # Verify the task was updated
    task = service.get_task(task_id)
    assert task.description == "Updated task"


def test_todo_service_update_nonexistent_task():
    """Test the service's update_task with non-existent task."""
    service = TodoService()

    success = service.update_task(999, "Updated task")
    assert success is False


def test_todo_service_update_task_invalid_description():
    """Test the service's update_task with invalid description."""
    service = TodoService()

    # Add a task
    task_id = service.add_task("Original task")

    # Try to update with empty description
    with pytest.raises(ValueError):
        service.update_task(task_id, "")

    # Try to update with whitespace-only description
    with pytest.raises(ValueError):
        service.update_task(task_id, "   ")

    # Verify the original task is unchanged
    task = service.get_task(task_id)
    assert task.description == "Original task"


def test_todo_service_delete_task():
    """Test the service's delete_task functionality."""
    service = TodoService()

    # Add a task
    task_id = service.add_task("Task to delete")

    # Verify the task exists
    task = service.get_task(task_id)
    assert task is not None
    assert task.description == "Task to delete"

    # Delete the task
    success = service.delete_task(task_id)
    assert success is True

    # Verify the task no longer exists
    task = service.get_task(task_id)
    assert task is None

    # Verify the task is not in list_tasks
    all_tasks = service.list_tasks()
    task_ids = [task.id for task in all_tasks]
    assert task_id not in task_ids


def test_todo_service_delete_nonexistent_task():
    """Test the service's delete_task with non-existent task."""
    service = TodoService()

    # Try to delete a non-existent task
    success = service.delete_task(999)
    assert success is False


def test_todo_service_delete_multiple_tasks():
    """Test deleting multiple tasks from the service."""
    service = TodoService()

    # Add multiple tasks
    id1 = service.add_task("First task")
    id2 = service.add_task("Second task")
    id3 = service.add_task("Third task")

    # Verify all tasks exist
    assert len(service.list_tasks()) == 3

    # Delete one task
    success = service.delete_task(id2)
    assert success is True

    # Verify only two tasks remain
    remaining_tasks = service.list_tasks()
    assert len(remaining_tasks) == 2

    # Verify the correct task was deleted
    remaining_ids = [task.id for task in remaining_tasks]
    assert id1 in remaining_ids
    assert id2 not in remaining_ids
    assert id3 in remaining_ids


def test_todo_service_edge_cases():
    """Test edge cases for TodoService."""
    service = TodoService()

    # Test operations on empty service
    tasks = service.list_tasks()
    assert len(tasks) == 0

    # Test getting non-existent task
    task = service.get_task(999)
    assert task is None

    # Test operations with invalid task IDs
    success = service.complete_task(0)
    assert success is False

    success = service.complete_task(-1)
    assert success is False

    success = service.incomplete_task(0)
    assert success is False

    success = service.incomplete_task(-1)
    assert success is False

    success = service.delete_task(0)
    assert success is False

    success = service.delete_task(-1)
    assert success is False

    success = service.update_task(0, "New description")
    assert success is False

    # Test adding task with invalid description
    with pytest.raises(ValueError):
        service.add_task("")

    with pytest.raises(ValueError):
        service.add_task("   ")

    with pytest.raises(ValueError):
        service.add_task("\t\n")