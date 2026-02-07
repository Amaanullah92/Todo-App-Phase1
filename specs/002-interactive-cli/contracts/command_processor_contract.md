# API Contract: CommandProcessor

## 1. Overview

The `CommandProcessor` functionality (integrated into the CLI layer) handles parsing and processing of user commands in the interactive session. It translates user input into appropriate service calls and formats the results for display.

## 2. Interface Definition

### 2.1 Component Definition
The command processing functionality is integrated into the existing CLI module with these key functions:

```python
def parse_command(input_line: str) -> ParsedCommand:
    """
    Parse a line of user input into a structured command.

    Args:
        input_line: Raw input from the user (e.g., "add Buy groceries")

    Returns:
        ParsedCommand: Structured representation of the command
    """

def execute_command(parsed_command: ParsedCommand, service: TodoService) -> str:
    """
    Execute a parsed command against the todo service and return formatted output.

    Args:
        parsed_command: The parsed command to execute
        service: The todo service instance to operate on

    Returns:
        str: Formatted output to display to the user
    """
```

## 3. Command Parsing Contract

### 3.1 `parse_command(input_line: str)` Function
- **Purpose**: Convert raw user input into structured command representation
- **Input**: String containing user command and arguments
- **Output**: `ParsedCommand` object with command name and arguments
- **Pre-conditions**: None
- **Post-conditions**: Command is parsed into structured format
- **Error Handling**: Invalid syntax returns appropriate ParsedCommand for error handling

### 3.2 Parsing Rules
- First word is treated as the command name
- Remaining words are treated as arguments
- Whitespace separates command from arguments and arguments from each other
- Arguments containing spaces must be handled appropriately (or error if not supported)

## 4. Command Execution Contract

### 4.1 `execute_command(parsed_command, service)` Function
- **Purpose**: Execute a parsed command against the service and return formatted output
- **Input**: Parsed command and service instance
- **Output**: Formatted string for user display
- **Pre-conditions**: Service instance is valid and initialized
- **Side Effects**: May modify service state based on command
- **Error Handling**: All errors are caught and converted to user-friendly messages

## 5. Supported Commands

### 5.1 Add Command
- **Syntax**: `add <description>`
- **Arguments**: Single argument containing the task description
- **Validation**: Description must not be empty
- **Service Call**: `service.add_task(description)`
- **Output**: `"Added task with ID: <id>"` or error message

### 5.2 List Command
- **Syntax**: `list`
- **Arguments**: None
- **Service Call**: `service.list_tasks()`
- **Output**: Formatted list of tasks or "No tasks found."

### 5.3 Complete Command
- **Syntax**: `complete <id>`
- **Arguments**: Single argument containing the task ID (integer)
- **Validation**: ID must be a valid integer
- **Service Call**: `service.complete_task(id)`
- **Output**: `"Task <id> marked as complete"` or error message

### 5.4 Incomplete Command
- **Syntax**: `incomplete <id>`
- **Arguments**: Single argument containing the task ID (integer)
- **Validation**: ID must be a valid integer
- **Service Call**: `service.incomplete_task(id)`
- **Output**: `"Task <id> marked as incomplete"` or error message

### 5.5 Update Command
- **Syntax**: `update <id> <description>`
- **Arguments**: Two arguments: ID (integer) and description (string)
- **Validation**: ID must be valid integer, description must not be empty
- **Service Call**: `service.update_task(id, description)`
- **Output**: `"Task <id> updated"` or error message

### 5.6 Delete Command
- **Syntax**: `delete <id>`
- **Arguments**: Single argument containing the task ID (integer)
- **Validation**: ID must be a valid integer
- **Service Call**: `service.delete_task(id)`
- **Output**: `"Task <id> deleted"` or error message

### 5.7 Exit/Quit Commands
- **Syntax**: `exit` or `quit`
- **Arguments**: None
- **Special Handling**: Marks session as no longer running
- **Output**: Appropriate farewell message or empty

## 6. Error Handling Contract

### 6.1 Invalid Command
- **Input**: Command not in the supported list
- **Output**: `"Error: Unknown command '<command>'. Available commands: add, list, complete, incomplete, update, delete, exit, quit"`
- **Session Impact**: Continues running

### 6.2 Missing Arguments
- **Input**: Command with insufficient arguments
- **Output**: `"Error: <command> requires <n> argument(s)"`
- **Session Impact**: Continues running

### 6.3 Invalid Arguments
- **Input**: Command with invalid argument format (e.g., non-integer ID)
- **Output**: `"Error: Invalid argument format"`
- **Session Impact**: Continues running

### 6.4 Business Logic Errors
- **Input**: Valid command syntax but invalid business logic (e.g., non-existent task ID)
- **Output**: Appropriate error message (e.g., `"Error: Task with ID <id> not found"`)
- **Session Impact**: Continues running

## 7. Output Formatting Contract

### 7.1 Success Messages
- Follow consistent format: `"<Action> <entity> <result>"`
- Include relevant identifiers (task IDs) when appropriate
- Use clear, user-friendly language

### 7.2 Error Messages
- Start with "Error:" prefix
- Include specific information about what went wrong
- Provide guidance when possible
- Never terminate the session

### 7.3 List Output
- Format each task as: `"[<status>] <id>: <description>"`
- Where status is "✓" for complete and "○" for incomplete
- Show "No tasks found." when list is empty

## 8. Validation Contract

### 8.1 Input Validation
- Validate command syntax before attempting execution
- Validate argument types (e.g., convert strings to integers for IDs)
- Validate argument values (e.g., positive IDs, non-empty descriptions)

### 8.2 Service Validation
- Allow service-level validation to occur
- Properly handle validation errors from service layer
- Propagate validation error messages to user appropriately

## 9. Integration Contract

### 9.1 With InteractiveSession
- Works with the InteractiveSession class to process commands
- Receives service instance from session
- Returns formatted output to session for display

### 9.2 With TodoService
- Uses existing service methods without modification
- Maps command arguments to service method parameters
- Handles service method return values appropriately

### 9.3 With CLI Layer
- Integrated into the REPL loop in the CLI
- Receives raw input from user
- Returns formatted output for display
- Handles special commands like exit/quit that affect session state

## 10. Performance Contract

### 10.1 Response Time
- Command parsing should be near-instantaneous (sub-millisecond)
- Command execution should be fast (under 100ms for typical operations)
- No blocking operations that would delay user interaction

### 10.2 Resource Usage
- Minimal memory overhead for parsing and processing
- No resource leaks during extended command processing sessions
- Efficient string handling for command arguments and output