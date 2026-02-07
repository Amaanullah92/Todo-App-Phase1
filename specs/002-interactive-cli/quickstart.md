# Quickstart Guide: Interactive CLI Mode Update

## 1. Overview

This guide provides quick instructions for developers to understand and implement the Interactive CLI Mode Update. The feature adds an interactive mode to the existing todo application that allows users to run multiple commands in a single session.

## 2. Prerequisites

Before implementing the interactive mode:
- Python 3.13+ installed
- Understanding of the existing todo application architecture
- Familiarity with the existing CLI, service, and model layers
- Access to the existing codebase in `src/` directory

## 3. Key Components

### 3.1 InteractiveSession Class
Location: `src/services/interactive_session.py`
- Manages the interactive session state
- Maintains a single TodoService instance throughout the session
- Handles command processing and session lifecycle

### 3.2 Enhanced CLI
Location: `src/cli/todo_cli.py`
- Extended to support both interactive and non-interactive modes
- Contains the REPL loop for interactive mode
- Preserves existing non-interactive functionality

## 4. Implementation Steps

### 4.1 Step 1: Create InteractiveSession Class
1. Create `src/services/interactive_session.py`
2. Implement the InteractiveSession class with:
   - TodoService instance for state management
   - Command processing methods
   - Session lifecycle management
3. Add proper error handling to prevent session termination

### 4.2 Step 2: Enhance CLI with Interactive Mode
1. Modify `src/cli/todo_cli.py` to:
   - Add command-line flag for interactive mode
   - Implement REPL loop with "todo> " prompt
   - Connect to InteractiveSession for command processing
2. Ensure existing functionality remains unchanged

### 4.3 Step 3: Implement Command Handlers
1. Map interactive commands to existing service methods
2. Handle all existing commands: add, list, complete, incomplete, update, delete
3. Add exit/quit command handling
4. Implement proper error handling and user feedback

## 5. Testing

### 5.1 Unit Tests
- Test InteractiveSession functionality
- Test command parsing and processing
- Test error handling scenarios
- Test session lifecycle management

### 5.2 Integration Tests
- Test complete interactive session flow
- Test command execution within session
- Test session termination
- Test edge cases and invalid inputs

## 6. Running the Interactive Mode

### 6.1 Starting Interactive Mode
```bash
python -m src.cli.todo_cli --interactive
# or
python -m src.cli.todo_cli -i
```

### 6.2 Available Commands in Interactive Mode
- `add <description>` - Add a new task
- `list` - List all tasks
- `complete <id>` - Mark task as complete
- `incomplete <id>` - Mark task as incomplete
- `update <id> <description>` - Update task description
- `delete <id>` - Delete a task
- `exit` or `quit` - Exit the interactive session

### 6.3 Example Session
```
$ python -m src.cli.todo_cli --interactive
todo> add Buy groceries
Added task with ID: 1
todo> add Walk the dog
Added task with ID: 2
todo> list
[○] 1: Buy groceries
[○] 2: Walk the dog
todo> complete 1
Task 1 marked as complete
todo> list
[✓] 1: Buy groceries
[○] 2: Walk the dog
todo> exit
$
```

## 7. Development Tips

### 7.1 Maintaining Backward Compatibility
- Preserve existing command-line interface
- Don't modify existing service methods unnecessarily
- Use separate code paths for interactive vs non-interactive modes

### 7.2 Error Handling Best Practices
- Never let errors terminate the interactive session
- Provide clear, user-friendly error messages
- Continue the session after displaying error messages
- Log technical errors for debugging while showing user-friendly messages

### 7.3 Testing Tips
- Test both interactive and non-interactive modes after changes
- Test session state persistence across commands
- Test error scenarios to ensure session doesn't terminate
- Test exit commands to ensure clean termination

## 8. Troubleshooting

### 8.1 Common Issues
- **Session terminates unexpectedly**: Check error handling paths
- **Commands not working**: Verify command parsing and mapping
- **State not persisting**: Ensure using same service instance throughout session
- **Existing functionality broken**: Verify backward compatibility

### 8.2 Debugging Commands
- Add debug logging to InteractiveSession for command flow
- Use unit tests to isolate specific functionality
- Test commands individually in interactive mode
- Verify service methods work as expected in session context

## 9. Further Resources

- See `specs/002-interactive-cli/spec.md` for detailed requirements
- See `specs/002-interactive-cli/plan.md` for implementation plan
- Review existing code in `src/` for architectural patterns
- Check existing tests in `tests/` for testing patterns