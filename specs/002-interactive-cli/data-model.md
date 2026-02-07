# Data Model: Interactive CLI Mode Update

## 1. Overview

The Interactive CLI Mode Update extends the existing todo application with interactive session capabilities while preserving the existing data models. The core data structures remain unchanged, but new session management models are introduced to handle interactive state.

## 2. Existing Data Models

### 2.1 TodoTask
The `TodoTask` dataclass remains unchanged from the original implementation:

```python
@dataclass
class TodoTask:
    id: int
    description: str
    completed: bool = False
```

**Properties**:
- `id`: Unique identifier for the task (positive integer)
- `description`: Text description of the task (non-empty)
- `completed`: Boolean indicating completion status (default: False)

**Validation**:
- ID must be a positive integer
- Description cannot be empty or whitespace-only
- Completed status must be a boolean

### 2.2 TodoList
The `TodoList` class remains unchanged from the original implementation:

```python
class TodoList:
    def __init__(self):
        self.tasks: Dict[int, TodoTask] = {}
        self.next_id: int = 1
```

**Properties**:
- `tasks`: Dictionary mapping task IDs to TodoTask objects
- `next_id`: Counter for generating unique task IDs

## 3. New Interactive Data Models

### 3.1 InteractiveSession
The `InteractiveSession` class manages the state for an interactive CLI session:

```python
class InteractiveSession:
    def __init__(self):
        self.service: TodoService = TodoService()
        self.running: bool = True
        self.command_history: List[str] = []
```

**Properties**:
- `service`: Instance of TodoService that maintains the task list for this session
- `running`: Boolean indicating if the session is still active
- `command_history`: List of commands executed in this session (optional, for debugging)

**Methods**:
- `process_command(input_line: str) -> str`: Processes a command and returns output
- `is_running() -> bool`: Checks if session is still active
- `shutdown()`: Cleans up session resources

### 3.2 CommandResult
The `CommandResult` data class represents the result of processing a command:

```python
@dataclass
class CommandResult:
    success: bool
    output: str
    error: Optional[str] = None
```

**Properties**:
- `success`: Boolean indicating if the command was processed successfully
- `output`: Output string to display to the user
- `error`: Optional error message if the command failed

### 3.3 ParsedCommand
The `ParsedCommand` data class represents a parsed command:

```python
@dataclass
class ParsedCommand:
    command: str
    args: List[str]
    raw_input: str
```

**Properties**:
- `command`: The command name (e.g., "add", "list", "complete")
- `args`: List of arguments for the command
- `raw_input`: The original raw input string

## 4. Data Flow

### 4.1 Interactive Session Flow
1. User starts interactive session
2. `InteractiveSession` is created with a new `TodoService` instance
3. REPL loop reads user input
4. Input is parsed into a `ParsedCommand`
5. Command is processed by the appropriate handler
6. Result is formatted and displayed to user
7. Loop continues until exit command is received

### 4.2 Command Processing Flow
1. User inputs command (e.g., "add Buy groceries")
2. Input is parsed into `ParsedCommand(command="add", args=["Buy", "groceries"])`
3. Command handler calls appropriate service method
4. Service method modifies the in-memory task list
5. Result is formatted into `CommandResult`
6. Output is displayed to user
7. Session continues

## 5. State Management

### 5.1 Session State
The interactive session maintains state through:
- The `TodoService` instance which contains the `TodoList`
- The `TodoList` which contains the dictionary of tasks
- All state exists only in memory during the session lifetime

### 5.2 Data Persistence
- Tasks exist only in memory during the session
- No persistence between sessions
- All data is lost when the session ends
- Each session starts with a fresh, empty task list

## 6. Error Handling Data Model

### 6.1 Error Types
The system handles several types of errors:
- **CommandError**: Invalid command name
- **ArgumentError**: Missing or invalid arguments
- **TaskNotFoundError**: Operation on non-existent task
- **ValidationError**: Invalid input data

### 6.2 Error Response Model
All errors are encapsulated in the `CommandResult` structure:
- `success = False`
- `output` contains user-friendly error message
- `error` contains technical error details (optional)

## 7. Serialization Considerations

### 7.1 No Serialization Required
The interactive session does not require serialization as:
- All data is stored in memory only
- No persistence to files or databases
- Data is not transmitted over networks
- Session state is not shared between processes

### 7.2 Data Integrity
- Input validation prevents invalid data from entering the system
- The `TodoTask` dataclass includes validation in `__post_init__`
- Service methods validate inputs before modifying state
- All operations are atomic at the service level

## 8. Memory Management

### 8.1 Memory Allocation
- Tasks are stored in memory using Python's built-in dictionary
- Each task is a lightweight dataclass instance
- Memory usage scales linearly with number of tasks
- No complex data structures that could cause memory leaks

### 8.2 Session Cleanup
- Session data is automatically garbage collected when session ends
- No manual cleanup required for task data
- Command history can be cleared if memory usage becomes a concern