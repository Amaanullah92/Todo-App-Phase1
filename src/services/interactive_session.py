"""
Interactive session management for the todo application.
"""
from typing import List
from src.services.todo_service import TodoService


class InteractiveSession:
    """
    Manages the interactive session state and provides command processing.
    """
    def __init__(self):
        self.service = TodoService()
        self.running = True
        self.command_history: List[str] = []

    def process_command(self, input_line: str) -> str:
        """
        Process a single command line and return output.

        Args:
            input_line: The command input from the user (e.g., "add Buy groceries")

        Returns:
            str: The formatted output to display to the user
        """
        input_line = input_line.strip()
        if not input_line:
            return ""

        # Add command to history
        self.command_history.append(input_line)

        # Parse the command
        parts = input_line.split()
        if not parts:
            return ""

        command = parts[0].lower()
        args = parts[1:]

        # Process the command
        if command == "add":
            return self._handle_add(args)
        elif command == "list":
            return self._handle_list(args)
        elif command == "complete":
            return self._handle_complete(args)
        elif command == "incomplete":
            return self._handle_incomplete(args)
        elif command == "update":
            return self._handle_update(args)
        elif command == "delete":
            return self._handle_delete(args)
        elif command in ["exit", "quit"]:
            self.running = False
            return ""
        elif command == "help":
            return self._handle_help()
        else:
            return f"Error: Unknown command '{command}'. Available commands: add, list, complete, incomplete, update, delete, exit, quit, help"

    def _handle_add(self, args: List[str]) -> str:
        """Handle the add command."""
        if not args:
            return "Error: add requires a description"

        description = " ".join(args)
        try:
            task_id = self.service.add_task(description)
            return f"Added task with ID: {task_id}"
        except ValueError as e:
            return f"Error: {e}"

    def _handle_list(self, args: List[str]) -> str:
        """Handle the list command."""
        if args:
            return "Error: list command takes no arguments"

        tasks = self.service.list_tasks()
        if not tasks:
            return "No tasks found."

        output_lines = []
        for task in tasks:
            status = "[x]" if task.completed else "[ ]"
            output_lines.append(f"{status} {task.id}: {task.description}")
        return "\n".join(output_lines)

    def _handle_complete(self, args: List[str]) -> str:
        """Handle the complete command."""
        if len(args) != 1:
            return "Error: complete requires exactly one argument (task ID)"

        try:
            task_id = int(args[0])
        except ValueError:
            return "Error: task ID must be a number"

        success = self.service.complete_task(task_id)
        if success:
            return f"Task {task_id} marked as complete"
        else:
            return f"Error: Task with ID {task_id} not found"

    def _handle_incomplete(self, args: List[str]) -> str:
        """Handle the incomplete command."""
        if len(args) != 1:
            return "Error: incomplete requires exactly one argument (task ID)"

        try:
            task_id = int(args[0])
        except ValueError:
            return "Error: task ID must be a number"

        success = self.service.incomplete_task(task_id)
        if success:
            return f"Task {task_id} marked as incomplete"
        else:
            return f"Error: Task with ID {task_id} not found"

    def _handle_update(self, args: List[str]) -> str:
        """Handle the update command."""
        if len(args) < 2:
            return "Error: update requires a task ID and a new description"

        try:
            task_id = int(args[0])
        except ValueError:
            return "Error: task ID must be a number"

        description = " ".join(args[1:])
        try:
            success = self.service.update_task(task_id, description)
            if success:
                return f"Task {task_id} updated"
            else:
                return f"Error: Task with ID {task_id} not found"
        except ValueError as e:
            return f"Error: {e}"

    def _handle_delete(self, args: List[str]) -> str:
        """Handle the delete command."""
        if len(args) != 1:
            return "Error: delete requires exactly one argument (task ID)"

        try:
            task_id = int(args[0])
        except ValueError:
            return "Error: task ID must be a number"

        success = self.service.delete_task(task_id)
        if success:
            return f"Task {task_id} deleted"
        else:
            return f"Error: Task with ID {task_id} not found"

    def _handle_help(self) -> str:
        """Handle the help command."""
        help_text = """
Available commands:
  add <description>     - Add a new task
  list                  - List all tasks
  complete <id>         - Mark task as complete
  incomplete <id>       - Mark task as incomplete
  update <id> <desc>    - Update task description
  delete <id>           - Delete a task
  exit/quit             - Exit the interactive session
  help                  - Show this help message
        """.strip()
        return help_text

    def is_running(self) -> bool:
        """
        Check if session is still active.

        Returns:
            bool: True if the session should continue, False if it should terminate
        """
        return self.running

    def shutdown(self):
        """
        Clean up session resources.
        """
        self.running = False