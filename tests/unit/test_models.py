"""
Unit tests for data models.
"""
import pytest
from src.models.todo import TodoTask, TodoList


def test_todotask_creation():
    """Test creating a TodoTask with valid data."""
    task = TodoTask(id=1, description="Test task", completed=False)
    assert task.id == 1
    assert task.description == "Test task"
    assert task.completed is False


def test_todotask_creation_defaults():
    """Test creating a TodoTask with default values."""
    task = TodoTask(id=1, description="Test task")
    assert task.id == 1
    assert task.description == "Test task"
    assert task.completed is False


def test_todotask_invalid_id():
    """Test creating a TodoTask with invalid ID raises ValueError."""
    with pytest.raises(ValueError):
        TodoTask(id=0, description="Test task")

    with pytest.raises(ValueError):
        TodoTask(id=-1, description="Test task")


def test_todotask_invalid_description():
    """Test creating a TodoTask with invalid description raises ValueError."""
    with pytest.raises(ValueError):
        TodoTask(id=1, description="")

    with pytest.raises(ValueError):
        TodoTask(id=1, description="   ")

    with pytest.raises(ValueError):
        TodoTask(id=1, description="\t\n")


def test_todotask_invalid_completed():
    """Test creating a TodoTask with invalid completed status raises ValueError."""
    with pytest.raises(ValueError):
        TodoTask(id=1, description="Test task", completed="true")


def test_todolist_add_task():
    """Test adding a task to TodoList."""
    todo_list = TodoList()
    task_id = todo_list.add_task("Test task")

    assert task_id == 1
    assert len(todo_list.tasks) == 1
    assert 1 in todo_list.tasks
    assert todo_list.tasks[1].description == "Test task"
    assert todo_list.tasks[1].completed is False


def test_todolist_add_task_unique_ids():
    """Test that TodoList generates unique IDs for tasks."""
    todo_list = TodoList()
    first_id = todo_list.add_task("First task")
    second_id = todo_list.add_task("Second task")

    assert first_id == 1
    assert second_id == 2
    assert len(todo_list.tasks) == 2
    assert 1 in todo_list.tasks
    assert 2 in todo_list.tasks


def test_todolist_add_task_invalid_description():
    """Test adding a task with invalid description raises ValueError."""
    todo_list = TodoList()

    with pytest.raises(ValueError):
        todo_list.add_task("")

    with pytest.raises(ValueError):
        todo_list.add_task("   ")


def test_todolist_get_task():
    """Test retrieving a task from TodoList."""
    todo_list = TodoList()
    task_id = todo_list.add_task("Test task")

    task = todo_list.get_task(task_id)
    assert task is not None
    assert task.id == task_id
    assert task.description == "Test task"


def test_todolist_get_nonexistent_task():
    """Test retrieving a non-existent task returns None."""
    todo_list = TodoList()
    task = todo_list.get_task(999)
    assert task is None


def test_todolist_get_all_tasks():
    """Test retrieving all tasks from TodoList."""
    todo_list = TodoList()
    todo_list.add_task("First task")
    todo_list.add_task("Second task")

    tasks = todo_list.get_all_tasks()
    assert len(tasks) == 2
    descriptions = [task.description for task in tasks]
    assert "First task" in descriptions
    assert "Second task" in descriptions


def test_todolist_get_all_tasks_empty():
    """Test retrieving all tasks from empty TodoList."""
    todo_list = TodoList()
    tasks = todo_list.get_all_tasks()
    assert len(tasks) == 0


def test_todolist_add_task_functionality():
    """Test TodoList add_task functionality specifically."""
    todo_list = TodoList()

    # Test adding a task
    task_id = todo_list.add_task("Buy groceries")
    assert task_id == 1
    assert len(todo_list.tasks) == 1
    assert todo_list.tasks[1].description == "Buy groceries"
    assert todo_list.tasks[1].completed is False

    # Test adding another task
    task_id2 = todo_list.add_task("Walk the dog")
    assert task_id2 == 2
    assert len(todo_list.tasks) == 2
    assert todo_list.tasks[2].description == "Walk the dog"

    # Verify both tasks exist
    assert 1 in todo_list.tasks
    assert 2 in todo_list.tasks


def test_todolist_get_all_tasks_functionality():
    """Test TodoList get_all_tasks functionality specifically."""
    todo_list = TodoList()

    # Test with empty list
    tasks = todo_list.get_all_tasks()
    assert len(tasks) == 0

    # Add some tasks
    todo_list.add_task("First task")
    todo_list.add_task("Second task")
    todo_list.add_task("Third task")

    # Get all tasks
    tasks = todo_list.get_all_tasks()
    assert len(tasks) == 3

    # Verify all tasks are present
    descriptions = [task.description for task in tasks]
    assert "First task" in descriptions
    assert "Second task" in descriptions
    assert "Third task" in descriptions

    # Verify they have correct properties
    for task in tasks:
        assert task.id in [1, 2, 3]
        assert task.completed is False  # Since we didn't complete any


def test_todolist_complete_task():
    """Test TodoList complete_task functionality."""
    todo_list = TodoList()

    # Add a task
    task_id = todo_list.add_task("Test task")

    # Initially, the task should be incomplete
    task = todo_list.get_task(task_id)
    assert task.completed is False

    # Complete the task
    success = todo_list.complete_task(task_id)
    assert success is True

    # Verify the task is now complete
    task = todo_list.get_task(task_id)
    assert task.completed is True


def test_todolist_complete_nonexistent_task():
    """Test TodoList complete_task with non-existent task."""
    todo_list = TodoList()

    # Try to complete a non-existent task
    success = todo_list.complete_task(999)
    assert success is False


def test_todolist_incomplete_task():
    """Test TodoList incomplete_task functionality."""
    todo_list = TodoList()

    # Add and complete a task
    task_id = todo_list.add_task("Test task")
    todo_list.complete_task(task_id)

    # Verify the task is complete
    task = todo_list.get_task(task_id)
    assert task.completed is True

    # Mark the task as incomplete
    success = todo_list.incomplete_task(task_id)
    assert success is True

    # Verify the task is now incomplete
    task = todo_list.get_task(task_id)
    assert task.completed is False


def test_todolist_incomplete_nonexistent_task():
    """Test TodoList incomplete_task with non-existent task."""
    todo_list = TodoList()

    # Try to mark a non-existent task as incomplete
    success = todo_list.incomplete_task(999)
    assert success is False


def test_todolist_update_task():
    """Test TodoList update_task functionality."""
    todo_list = TodoList()

    # Add a task
    task_id = todo_list.add_task("Original task")

    # Update the task
    success = todo_list.update_task(task_id, "Updated task")
    assert success is True

    # Verify the task was updated
    task = todo_list.get_task(task_id)
    assert task.description == "Updated task"


def test_todolist_update_nonexistent_task():
    """Test TodoList update_task with non-existent task."""
    todo_list = TodoList()

    # Try to update a non-existent task
    success = todo_list.update_task(999, "Updated task")
    assert success is False


def test_todolist_update_task_invalid_description():
    """Test TodoList update_task with invalid description."""
    todo_list = TodoList()

    # Add a task
    task_id = todo_list.add_task("Original task")

    # Try to update with empty description
    with pytest.raises(ValueError):
        todo_list.update_task(task_id, "")

    # Try to update with whitespace-only description
    with pytest.raises(ValueError):
        todo_list.update_task(task_id, "   ")

    # Verify the original task is unchanged
    task = todo_list.get_task(task_id)
    assert task.description == "Original task"


def test_todolist_delete_task():
    """Test TodoList delete_task functionality."""
    todo_list = TodoList()

    # Add a task
    task_id = todo_list.add_task("Task to delete")

    # Verify the task exists
    task = todo_list.get_task(task_id)
    assert task is not None
    assert task.description == "Task to delete"

    # Delete the task
    success = todo_list.delete_task(task_id)
    assert success is True

    # Verify the task no longer exists
    task = todo_list.get_task(task_id)
    assert task is None

    # Verify the task is not in get_all_tasks
    all_tasks = todo_list.get_all_tasks()
    task_ids = [task.id for task in all_tasks]
    assert task_id not in task_ids


def test_todolist_delete_nonexistent_task():
    """Test TodoList delete_task with non-existent task."""
    todo_list = TodoList()

    # Try to delete a non-existent task
    success = todo_list.delete_task(999)
    assert success is False


def test_todolist_delete_multiple_tasks():
    """Test deleting multiple tasks from TodoList."""
    todo_list = TodoList()

    # Add multiple tasks
    id1 = todo_list.add_task("First task")
    id2 = todo_list.add_task("Second task")
    id3 = todo_list.add_task("Third task")

    # Verify all tasks exist
    assert len(todo_list.get_all_tasks()) == 3

    # Delete one task
    success = todo_list.delete_task(id2)
    assert success is True

    # Verify only two tasks remain
    remaining_tasks = todo_list.get_all_tasks()
    assert len(remaining_tasks) == 2

    # Verify the correct task was deleted
    remaining_ids = [task.id for task in remaining_tasks]
    assert id1 in remaining_ids
    assert id2 not in remaining_ids
    assert id3 in remaining_ids


def test_todotask_edge_cases():
    """Test edge cases for TodoTask."""
    # Test with empty string description but with spaces
    with pytest.raises(ValueError):
        TodoTask(id=1, description="   ")

    # Test with tab and newline characters only
    with pytest.raises(ValueError):
        TodoTask(id=1, description="\t\n")

    # Test with zero ID
    with pytest.raises(ValueError):
        TodoTask(id=0, description="Valid task")

    # Test with negative ID
    with pytest.raises(ValueError):
        TodoTask(id=-1, description="Valid task")


def test_todolist_edge_cases():
    """Test edge cases for TodoList."""
    todo_list = TodoList()

    # Test deleting from empty list
    success = todo_list.delete_task(1)
    assert success is False

    # Test getting non-existent task from empty list
    task = todo_list.get_task(1)
    assert task is None

    # Test getting all tasks from empty list
    tasks = todo_list.get_all_tasks()
    assert len(tasks) == 0

    # Test update with invalid description
    task_id = todo_list.add_task("Test task")
    with pytest.raises(ValueError):
        todo_list.update_task(task_id, "   ")

    # Test complete/incomplete non-existent tasks
    success = todo_list.complete_task(999)
    assert success is False

    success = todo_list.incomplete_task(999)
    assert success is False