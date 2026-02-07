"""
Integration tests for the todo application.
"""
import sys
from io import StringIO
from unittest.mock import patch
from src.cli.todo_cli import main


def test_add_command_integration():
    """Test the add command integration."""
    # Mock command line arguments for adding a task
    test_args = ["todo_cli.py", "add", "Test", "integration", "task"]

    # Capture stdout
    captured_output = StringIO()

    with patch('sys.argv', test_args):
        with patch('sys.stdout', captured_output):
            # Run the main function
            result = main(["add", "Test", "integration", "task"])

    # Check that the function executed successfully
    assert result == 0

    # Check that the output contains the expected message
    output = captured_output.getvalue()
    assert "Added task with ID:" in output


def test_add_list_commands_integration():
    """Test adding and then listing tasks."""
    # First, add a task
    add_args = ["add", "Integration", "test", "task"]
    add_output = StringIO()

    with patch('sys.stdout', add_output):
        add_result = main(add_args)

    # Verify the add was successful
    assert add_result == 0
    add_output_str = add_output.getvalue()
    assert "Added task with ID:" in add_output_str

    # Extract the task ID from the output
    output_lines = add_output_str.strip().split('\n')
    task_id_line = [line for line in output_lines if "Added task with ID:" in line][0]
    task_id = int(task_id_line.split()[-1])

    # Now list the tasks
    list_args = ["list"]
    list_output = StringIO()

    with patch('sys.stdout', list_output):
        list_result = main(list_args)

    # Verify the list was successful
    assert list_result == 0
    list_output_str = list_output.getvalue()
    assert str(task_id) in list_output_str
    assert "Integration test task" in list_output_str


def test_complete_command_integration():
    """Test the complete command integration."""
    # Add a task first
    add_args = ["add", "Complete", "me", "please"]
    add_output = StringIO()

    with patch('sys.stdout', add_output):
        add_result = main(add_args)

    assert add_result == 0
    add_output_str = add_output.getvalue()
    assert "Added task with ID:" in add_output_str

    # Extract the task ID
    task_id_line = [line for line in add_output_str.strip().split('\n') if "Added task with ID:" in line][0]
    task_id = int(task_id_line.split()[-1])

    # Complete the task
    complete_args = ["complete", str(task_id)]
    complete_output = StringIO()

    with patch('sys.stdout', complete_output):
        complete_result = main(complete_args)

    assert complete_result == 0
    complete_output_str = complete_output.getvalue()
    assert f"Task {task_id} marked as complete" in complete_output_str


def test_update_command_integration():
    """Test the update command integration."""
    # Add a task first
    add_args = ["add", "Old", "description"]
    add_output = StringIO()

    with patch('sys.stdout', add_output):
        add_result = main(add_args)

    assert add_result == 0
    add_output_str = add_output.getvalue()
    assert "Added task with ID:" in add_output_str

    # Extract the task ID
    task_id_line = [line for line in add_output_str.strip().split('\n') if "Added task with ID:" in line][0]
    task_id = int(task_id_line.split()[-1])

    # Update the task
    update_args = ["update", str(task_id), "New", "description"]
    update_output = StringIO()

    with patch('sys.stdout', update_output):
        update_result = main(update_args)

    assert update_result == 0
    update_output_str = update_output.getvalue()
    assert f"Task {task_id} updated" in update_output_str


def test_delete_command_integration():
    """Test the delete command integration."""
    # Add a task first
    add_args = ["add", "Delete", "me"]
    add_output = StringIO()

    with patch('sys.stdout', add_output):
        add_result = main(add_args)

    assert add_result == 0
    add_output_str = add_output.getvalue()
    assert "Added task with ID:" in add_output_str

    # Extract the task ID
    task_id_line = [line for line in add_output_str.strip().split('\n') if "Added task with ID:" in line][0]
    task_id = int(task_id_line.split()[-1])

    # Delete the task
    delete_args = ["delete", str(task_id)]
    delete_output = StringIO()

    with patch('sys.stdout', delete_output):
        delete_result = main(delete_args)

    assert delete_result == 0
    delete_output_str = delete_output.getvalue()
    assert f"Task {task_id} deleted" in delete_output_str


def test_list_command_integration():
    """Test the list command integration."""
    # Add a task first
    add_args = ["add", "List", "me", "please"]
    add_output = StringIO()

    with patch('sys.stdout', add_output):
        add_result = main(add_args)

    assert add_result == 0
    add_output_str = add_output.getvalue()
    assert "Added task with ID:" in add_output_str

    # Extract the task ID
    task_id_line = [line for line in add_output_str.strip().split('\n') if "Added task with ID:" in line][0]
    task_id = int(task_id_line.split()[-1])

    # List the tasks
    list_args = ["list"]
    list_output = StringIO()

    with patch('sys.stdout', list_output):
        list_result = main(list_args)

    assert list_result == 0
    list_output_str = list_output.getvalue()
    assert str(task_id) in list_output_str
    assert "List me please" in list_output_str
    assert "○" in list_output_str  # Incomplete task marker


def test_list_empty_command_integration():
    """Test the list command with no tasks."""
    # List tasks when there are none
    list_args = ["list"]
    list_output = StringIO()

    with patch('sys.stdout', list_output):
        list_result = main(list_args)

    assert list_result == 0
    list_output_str = list_output.getvalue()
    assert "No tasks found." in list_output_str


def test_complete_and_incomplete_integration():
    """Test the complete and incomplete commands integration."""
    # Add a task first
    add_args = ["add", "Complete", "and", "incomplete", "me"]
    add_output = StringIO()

    with patch('sys.stdout', add_output):
        add_result = main(add_args)

    assert add_result == 0
    add_output_str = add_output.getvalue()
    assert "Added task with ID:" in add_output_str

    # Extract the task ID
    task_id_line = [line for line in add_output_str.strip().split('\n') if "Added task with ID:" in line][0]
    task_id = int(task_id_line.split()[-1])

    # Initially, check the task is incomplete
    list_args = ["list"]
    list_output = StringIO()

    with patch('sys.stdout', list_output):
        list_result = main(list_args)

    assert list_result == 0
    list_output_str = list_output.getvalue()
    assert f"[○] {task_id}: Complete and incomplete me" in list_output_str  # Incomplete marker

    # Complete the task
    complete_args = ["complete", str(task_id)]
    complete_output = StringIO()

    with patch('sys.stdout', complete_output):
        complete_result = main(complete_args)

    assert complete_result == 0
    complete_output_str = complete_output.getvalue()
    assert f"Task {task_id} marked as complete" in complete_output_str

    # Check the task is now complete
    list_output_after_complete = StringIO()

    with patch('sys.stdout', list_output_after_complete):
        list_result = main(list_args)

    assert list_result == 0
    list_output_after_complete_str = list_output_after_complete.getvalue()
    assert f"[✓] {task_id}: Complete and incomplete me" in list_output_after_complete_str  # Complete marker

    # Mark the task as incomplete
    incomplete_args = ["incomplete", str(task_id)]
    incomplete_output = StringIO()

    with patch('sys.stdout', incomplete_output):
        incomplete_result = main(incomplete_args)

    assert incomplete_result == 0
    incomplete_output_str = incomplete_output.getvalue()
    assert f"Task {task_id} marked as incomplete" in incomplete_output_str

    # Check the task is now incomplete
    list_output_after_incomplete = StringIO()

    with patch('sys.stdout', list_output_after_incomplete):
        list_result = main(list_args)

    assert list_result == 0
    list_output_after_incomplete_str = list_output_after_incomplete.getvalue()
    assert f"[○] {task_id}: Complete and incomplete me" in list_output_after_incomplete_str  # Incomplete marker again


def test_update_command_integration():
    """Test the update command integration."""
    # Add a task first
    add_args = ["add", "Update", "me", "please"]
    add_output = StringIO()

    with patch('sys.stdout', add_output):
        add_result = main(add_args)

    assert add_result == 0
    add_output_str = add_output.getvalue()
    assert "Added task with ID:" in add_output_str

    # Extract the task ID
    task_id_line = [line for line in add_output_str.strip().split('\n') if "Added task with ID:" in line][0]
    task_id = int(task_id_line.split()[-1])

    # Initially, check the task description
    list_args = ["list"]
    list_output = StringIO()

    with patch('sys.stdout', list_output):
        list_result = main(list_args)

    assert list_result == 0
    list_output_str = list_output.getvalue()
    assert f"[○] {task_id}: Update me please" in list_output_str

    # Update the task
    update_args = ["update", str(task_id), "Updated", "description"]
    update_output = StringIO()

    with patch('sys.stdout', update_output):
        update_result = main(update_args)

    assert update_result == 0
    update_output_str = update_output.getvalue()
    assert f"Task {task_id} updated" in update_output_str

    # Check the task has the new description
    list_output_after_update = StringIO()

    with patch('sys.stdout', list_output_after_update):
        list_result = main(list_args)

    assert list_result == 0
    list_output_after_update_str = list_output_after_update.getvalue()
    assert f"[○] {task_id}: Updated description" in list_output_after_update_str
    assert "Update me please" not in list_output_after_update_str


def test_delete_command_integration():
    """Test the delete command integration."""
    # Add a task first
    add_args = ["add", "Delete", "me", "please"]
    add_output = StringIO()

    with patch('sys.stdout', add_output):
        add_result = main(add_args)

    assert add_result == 0
    add_output_str = add_output.getvalue()
    assert "Added task with ID:" in add_output_str

    # Extract the task ID
    task_id_line = [line for line in add_output_str.strip().split('\n') if "Added task with ID:" in line][0]
    task_id = int(task_id_line.split()[-1])

    # Initially, check the task exists
    list_args = ["list"]
    list_output = StringIO()

    with patch('sys.stdout', list_output):
        list_result = main(list_args)

    assert list_result == 0
    list_output_str = list_output.getvalue()
    assert f"[○] {task_id}: Delete me please" in list_output_str

    # Delete the task
    delete_args = ["delete", str(task_id)]
    delete_output = StringIO()

    with patch('sys.stdout', delete_output):
        delete_result = main(delete_args)

    assert delete_result == 0
    delete_output_str = delete_output.getvalue()
    assert f"Task {task_id} deleted" in delete_output_str

    # Check the task no longer exists
    list_output_after_delete = StringIO()

    with patch('sys.stdout', list_output_after_delete):
        list_result = main(list_args)

    assert list_result == 0
    list_output_after_delete_str = list_output_after_delete.getvalue()
    assert f"[○] {task_id}: Delete me please" not in list_output_after_delete_str
    assert f"Task {task_id}" not in list_output_after_delete_str
    assert "Delete me please" not in list_output_after_delete_str


def test_delete_nonexistent_task_integration():
    """Test deleting a non-existent task."""
    # Try to delete a task that doesn't exist
    delete_args = ["delete", "999"]
    delete_output = StringIO()

    with patch('sys.stdout', delete_output):
        delete_result = main(delete_args)

    # Should return error code since task doesn't exist
    assert delete_result == 1
    delete_output_str = delete_output.getvalue()
    assert "Error: Task with ID 999 not found" in delete_output_str