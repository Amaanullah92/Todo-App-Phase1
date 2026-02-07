# In-Memory Console Todo Application

A simple, in-memory todo application that runs in the console. All data is stored in memory and will be lost when the application exits.

## Features

- Add new todo tasks
- View all todo tasks
- Mark tasks as complete/incomplete
- Update task descriptions
- Delete tasks
- Interactive mode for multiple commands in a single session

## Usage

### Non-Interactive Mode (Single Commands)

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

### Interactive Mode (Multiple Commands in Single Session)

```bash
# Start interactive mode
python -m src.cli.todo_cli --interactive
# or
python -m src.cli.todo_cli -i

# In interactive mode, you can run multiple commands:
todo> add Buy groceries
Added task with ID: 1
todo> add Walk the dog
Added task with ID: 2
todo> list
[ ] 1: Buy groceries
[ ] 2: Walk the dog
todo> complete 1
Task 1 marked as complete
todo> list
[x] 1: Buy groceries
[ ] 2: Walk the dog
todo> exit
```

Available interactive commands:
- `add <description>` - Add a new task
- `list` - List all tasks
- `complete <id>` - Mark task as complete
- `incomplete <id>` - Mark task as incomplete
- `update <id> <description>` - Update task description
- `delete <id>` - Delete a task
- `help` - Show available commands
- `exit` or `quit` - Exit the interactive session