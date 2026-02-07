# API Contract: InteractiveSession

## 1. Overview

The `InteractiveSession` class provides the core functionality for managing an interactive CLI session. It maintains state across multiple commands and handles the lifecycle of the interactive session.

## 2. Interface Definition

### 2.1 Class Definition
```python
class InteractiveSession:
    def __init__(self):
        """
        Initialize a new interactive session with a fresh todo service.

        Post-conditions:
        - A new TodoService instance is created and stored
        - Session is marked as running
        - Command history is initialized (if implemented)
        """

    def process_command(self, input_line: str) -> str:
        """
        Process a single command input and return the output.

        Args:
            input_line: The command input from the user (e.g., "add Buy groceries")

        Returns:
            str: The formatted output to display to the user

        Side Effects:
        - May modify the internal todo list state
        - May update session state (e.g., mark running as False for exit commands)

        Error Handling:
        - Invalid commands return error message without terminating session
        - Invalid arguments return error message without terminating session
        - Task operations on non-existent tasks return error without terminating session
        """

    def is_running(self) -> bool:
        """
        Check if the session is still active.

        Returns:
            bool: True if the session should continue, False if it should terminate
        """

    def shutdown(self):
        """
        Cleanly terminate the session and perform any necessary cleanup.

        Post-conditions:
        - Session is marked as not running
        - Resources are cleaned up (if any)
        - Any cleanup operations are performed
        """
```

## 3. Method Specifications

### 3.1 `__init__()` Method
- **Purpose**: Initialize a new interactive session
- **Pre-conditions**: None
- **Post-conditions**:
  - `self.service` contains a fresh `TodoService` instance
  - `self.running` is `True`
- **Side Effects**: Creates new service instance with empty task list
- **Exceptions**: None expected

### 3.2 `process_command(input_line: str)` Method
- **Purpose**: Parse and execute a command from user input
- **Pre-conditions**: Session is initialized
- **Post-conditions**: Command is executed and state may be modified
- **Returns**: Formatted string output for user display
- **Error Handling**: All errors are caught and converted to user-friendly messages
- **Side Effects**: May modify internal state, may change `running` status for exit commands

### 3.3 `is_running()` Method
- **Purpose**: Check if the session should continue
- **Pre-conditions**: Session is initialized
- **Returns**: Boolean indicating session status
- **Side Effects**: None

### 3.4 `shutdown()` Method
- **Purpose**: Cleanly terminate the session
- **Pre-conditions**: Session is initialized
- **Post-conditions**: Session is marked as not running
- **Side Effects**: May perform cleanup operations
- **Exceptions**: None expected

## 4. Command Mapping

The `process_command` method must handle these commands:

### 4.1 `add` Command
- **Input**: `"add <description>"`
- **Output**: `"Added task with ID: <id>"` or error message
- **Behavior**: Adds new task to the service's todo list

### 4.2 `list` Command
- **Input**: `"list"`
- **Output**: Formatted list of tasks or "No tasks found."
- **Behavior**: Retrieves all tasks from the service

### 4.3 `complete` Command
- **Input**: `"complete <id>"`
- **Output**: `"Task <id> marked as complete"` or error message
- **Behavior**: Marks task as complete in the service

### 4.4 `incomplete` Command
- **Input**: `"incomplete <id>"`
- **Output**: `"Task <id> marked as incomplete"` or error message
- **Behavior**: Marks task as incomplete in the service

### 4.5 `update` Command
- **Input**: `"update <id> <description>"`
- **Output**: `"Task <id> updated"` or error message
- **Behavior**: Updates task description in the service

### 4.6 `delete` Command
- **Input**: `"delete <id>"`
- **Output**: `"Task <id> deleted"` or error message
- **Behavior**: Removes task from the service

### 4.7 `exit` or `quit` Command
- **Input**: `"exit"` or `"quit"`
- **Output**: (empty or farewell message)
- **Behavior**: Sets `running` to `False`

## 5. Error Handling Contract

### 5.1 Error Types
- **CommandError**: Unknown command
- **ArgumentError**: Missing or invalid arguments
- **TaskNotFoundError**: Operation on non-existent task
- **ValidationError**: Invalid input data

### 5.2 Error Response Format
All errors must return user-friendly messages without terminating the session:
- `"Error: <user-friendly message>"`
- Session continues after error display

## 6. State Management Contract

### 6.1 Session State
- The session maintains a single `TodoService` instance throughout its lifetime
- All commands operate on the same service instance
- State persists between commands within the same session
- State is lost when session ends

### 6.2 Thread Safety
- This class is not required to be thread-safe
- Designed for single-threaded interactive use
- No concurrent access expected

## 7. Performance Contract

### 7.1 Response Time
- Command processing should complete in under 100ms
- No blocking operations that would delay user interaction

### 7.2 Memory Usage
- Memory usage should be proportional to number of tasks
- No memory leaks during extended sessions
- Proper cleanup on session termination

## 8. Dependencies Contract

### 8.1 External Dependencies
- Depends on `TodoService` for business logic
- Uses validation utilities as needed
- Standard library only (no external packages)

### 8.2 Internal Dependencies
- Does not depend on CLI layer
- Maintains separation from presentation concerns
- Pure business logic for session management