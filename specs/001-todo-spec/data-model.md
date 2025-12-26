# Data Model: Todo Application

## Todo Item Entity

**Description**: Represents a single task in the todo list

**Fields**:
- `id` (integer): Unique identifier assigned automatically, positive integer
- `title` (string): Required title of the todo item, non-empty
- `description` (string): Optional description of the todo item, can be empty
- `completed` (boolean): Status indicating if the todo is completed, defaults to false
- `created_at` (datetime): Timestamp when the todo was created, automatically set

**Validation Rules**:
- `id` must be unique within the current session
- `title` must not be empty or null
- `completed` must be a boolean value
- `created_at` is set automatically when the item is created

**State Transitions**:
- `incomplete` → `complete`: When user marks todo as completed
- `complete` → `incomplete`: When user marks todo as incomplete

## Todo List Entity

**Description**: Collection of Todo Items stored in memory with methods for operations

**Attributes**:
- `items` (list): Collection of TodoItem objects
- `next_id` (integer): Next available ID for new todo items, starts at 1

**Operations**:
- `add_item(title, description)`: Creates new TodoItem with unique ID
- `get_all_items()`: Returns all TodoItems in the collection
- `get_item_by_id(id)`: Returns specific TodoItem or null if not found
- `update_item_status(id, completed)`: Updates the completion status of a TodoItem
- `delete_item(id)`: Removes TodoItem from the collection
- `count_items()`: Returns the total number of items
- `count_completed_items()`: Returns the number of completed items

**Validation Rules**:
- All operations must maintain data integrity
- Operations on non-existent items must return appropriate error responses
- Duplicate IDs must not be allowed