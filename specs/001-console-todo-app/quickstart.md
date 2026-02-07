# Quickstart Guide: In-Memory Console Todo Application

## Prerequisites
- Python 3.13+ installed
- UV package manager (optional, for environment management)

## Project Setup

1. Create a new Python project:
```bash
mkdir todo-app
cd todo-app
```

2. Set up virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Create the basic project structure:
```bash
mkdir -p src/models src/services src/cli src/lib tests/unit tests/integration
```

## Running the Application

The application will be executed as a Python module:

```bash
python -m src.cli.todo_cli
```

## Available Commands

- `add "Task description"` - Add a new todo task
- `list` - View all todo tasks
- `complete <id>` - Mark a task as complete
- `incomplete <id>` - Mark a task as incomplete
- `update <id> "New description"` - Update a task description
- `delete <id>` - Delete a task
- `help` - Show available commands

## Example Usage

```bash
# Add a new task
python -m src.cli.todo_cli add "Buy groceries"

# List all tasks
python -m src.cli.todo_cli list

# Complete a task (assuming it has ID 1)
python -m src.cli.todo_cli complete 1

# Update a task
python -m src.cli.todo_cli update 1 "Buy groceries and cook dinner"

# Delete a task
python -m src.cli.todo_cli delete 1
```

## Testing

Run unit tests:
```bash
python -m pytest tests/unit/
```

Run integration tests:
```bash
python -m pytest tests/integration/
```

Run all tests:
```bash
python -m pytest
```

## Development

1. Implement the data models in `src/models/todo.py`
2. Implement the business logic in `src/services/todo_service.py`
3. Implement the CLI interface in `src/cli/todo_cli.py`
4. Implement validation utilities in `src/lib/validators.py`
5. Write unit tests for each component
6. Write integration tests for end-to-end functionality