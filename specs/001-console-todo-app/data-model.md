# Data Model: In-Memory Console Todo Application

## TodoTask Entity

**Description**: Represents a single todo item with properties for identification, content, and status.

**Fields**:
- `id` (int): Unique identifier assigned automatically when task is created
- `description` (str): Text content describing the task
- `completed` (bool): Status indicating whether the task is completed (default: False)

**Validation Rules**:
- `id` must be a positive integer
- `description` must not be empty or contain only whitespace
- `completed` must be a boolean value

**State Transitions**:
- `incomplete` → `completed` when marked as complete
- `completed` → `incomplete` when marked as incomplete

## TodoList Entity

**Description**: Collection of TodoTask objects stored in memory, supporting operations to add, remove, update, and retrieve tasks.

**Fields**:
- `tasks` (dict): Dictionary mapping task IDs to TodoTask objects
- `next_id` (int): Counter for assigning unique IDs to new tasks (default: 1)

**Operations**:
- `add_task(description: str)` → `int`: Creates new task with unique ID and returns the ID
- `get_task(task_id: int)` → `TodoTask`: Retrieves a task by its ID
- `get_all_tasks()` → `list[TodoTask]`: Returns all tasks in the list
- `update_task(task_id: int, description: str)` → `bool`: Updates task description, returns True if successful
- `complete_task(task_id: int)` → `bool`: Marks task as completed, returns True if successful
- `incomplete_task(task_id: int)` → `bool`: Marks task as incomplete, returns True if successful
- `delete_task(task_id: int)` → `bool`: Removes task from list, returns True if successful

**Validation Rules**:
- Task IDs must exist when performing operations on specific tasks
- Task descriptions must meet minimum validation requirements
- Operations must return appropriate success/failure indicators

**Constraints**:
- All data remains in memory only (no persistence)
- Task IDs are unique within the list
- Task IDs are assigned sequentially starting from 1