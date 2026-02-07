"""
Command-line interface for the todo application.
"""
import argparse
import sys
from typing import List
from src.services.todo_service import TodoService
from src.services.interactive_session import InteractiveSession


def create_parser() -> argparse.ArgumentParser:
    """Create the argument parser for the CLI."""
    parser = argparse.ArgumentParser(
        description="A simple in-memory todo application",
        prog="todo-app"
    )

    # Add interactive mode flag
    parser.add_argument('--interactive', '-i', action='store_true',
                        help='Run in interactive mode allowing multiple commands in a single session')

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Add command
    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("description", nargs="*", help="Task description")

    # List command
    list_parser = subparsers.add_parser("list", help="List all tasks")

    # Complete command
    complete_parser = subparsers.add_parser("complete", help="Mark a task as complete")
    complete_parser.add_argument("id", type=int, help="Task ID")

    # Incomplete command
    incomplete_parser = subparsers.add_parser("incomplete", help="Mark a task as incomplete")
    incomplete_parser.add_argument("id", type=int, help="Task ID")

    # Update command
    update_parser = subparsers.add_parser("update", help="Update a task description")
    update_parser.add_argument("id", type=int, help="Task ID")
    update_parser.add_argument("description", nargs="*", help="New task description")

    # Delete command
    delete_parser = subparsers.add_parser("delete", help="Delete a task")
    delete_parser.add_argument("id", type=int, help="Task ID")

    return parser


def format_task(task) -> str:
    """Format a task for display."""
    status = "[x]" if task.completed else "[ ]"
    return f"{status} {task.id}: {task.description}"


def main(args: List[str] = None):
    """Main entry point for the CLI."""
    if args is None:
        args = sys.argv[1:]

    parser = create_parser()
    parsed_args = parser.parse_args(args)

    # Check if interactive mode is requested
    if parsed_args.interactive:
        return run_interactive_mode()
    else:
        # Create the todo service for single command mode
        service = TodoService()

        # Handle commands
        if parsed_args.command == "add":
            if not parsed_args.description:
                print("Error: Description is required for add command")
                return 1
            description = " ".join(parsed_args.description)
            try:
                task_id = service.add_task(description)
                print(f"Added task with ID: {task_id}")
            except ValueError as e:
                print(f"Error: {e}")
                return 1
        elif parsed_args.command == "list":
            tasks = service.list_tasks()
            if not tasks:
                print("No tasks found.")
            else:
                for task in tasks:
                    print(format_task(task))
        elif parsed_args.command == "complete":
            success = service.complete_task(parsed_args.id)
            if success:
                print(f"Task {parsed_args.id} marked as complete")
            else:
                print(f"Error: Task with ID {parsed_args.id} not found")
                return 1
        elif parsed_args.command == "incomplete":
            success = service.incomplete_task(parsed_args.id)
            if success:
                print(f"Task {parsed_args.id} marked as incomplete")
            else:
                print(f"Error: Task with ID {parsed_args.id} not found")
                return 1
        elif parsed_args.command == "update":
            if not parsed_args.description:
                print("Error: Description is required for update command")
                return 1
            description = " ".join(parsed_args.description)
            try:
                success = service.update_task(parsed_args.id, description)
                if success:
                    print(f"Task {parsed_args.id} updated")
                else:
                    print(f"Error: Task with ID {parsed_args.id} not found")
                    return 1
            except ValueError as e:
                print(f"Error: {e}")
                return 1
        elif parsed_args.command == "delete":
            success = service.delete_task(parsed_args.id)
            if success:
                print(f"Task {parsed_args.id} deleted")
            else:
                print(f"Error: Task with ID {parsed_args.id} not found")
                return 1
        elif parsed_args.command is None:
            parser.print_help()
            return 1
        else:
            parser.print_help()
            return 1

        return 0


def run_interactive_mode():
    """Run the CLI in interactive mode with a REPL loop."""
    print("Starting interactive mode. Type 'help' for commands or 'exit'/'quit' to exit.")
    session = InteractiveSession()

    try:
        while session.is_running():
            try:
                user_input = input("todo> ").strip()

                output = session.process_command(user_input)
                if output:
                    print(output)
            except KeyboardInterrupt:
                print("\nExiting...")
                break
            except EOFError:
                print("\nExiting...")
                break
    finally:
        session.shutdown()

    return 0


if __name__ == "__main__":
    sys.exit(main())