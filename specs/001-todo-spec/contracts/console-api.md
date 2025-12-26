# API Contracts: Todo Application

## Console Interface Contracts

### Add Todo Operation
- **Command**: User selects "Add Todo" option (typically option 1)
- **Input**: Title (required string), Description (optional string)
- **Output**: Success message with assigned ID, or error message if validation fails
- **Success Response**: "Todo added successfully with ID: {id}"
- **Error Response**: "Error: Title cannot be empty" or similar validation message

### View Todos Operation
- **Command**: User selects "View Todos" option (typically option 2)
- **Input**: None required
- **Output**: List of all todos with ID, title, description, and completion status
- **Success Response**: Formatted list of todos, or "No todos found" if list is empty
- **Error Response**: N/A (should not fail)

### Complete Todo Operation
- **Command**: User selects "Complete Todo" option (typically option 3)
- **Input**: Todo ID (required integer)
- **Output**: Success message confirming status change, or error if ID not found
- **Success Response**: "Todo {id} marked as complete"
- **Error Response**: "Error: Todo with ID {id} not found"

### Delete Todo Operation
- **Command**: User selects "Delete Todo" option (typically option 4)
- **Input**: Todo ID (required integer)
- **Output**: Success message confirming deletion, or error if ID not found
- **Success Response**: "Todo {id} deleted successfully"
- **Error Response**: "Error: Todo with ID {id} not found"

### Exit Operation
- **Command**: User selects "Exit" option (typically option 5)
- **Input**: None required
- **Output**: Application terminates gracefully
- **Success Response**: Application closes without errors
- **Error Response**: N/A

## Data Contracts

### Todo Item Format
- **id**: Positive integer, unique within session
- **title**: Non-empty string
- **description**: String (can be empty)
- **completed**: Boolean value (true/false)
- **created_at**: ISO format timestamp

### Error Message Format
- **Format**: "Error: {descriptive message}"
- **Purpose**: Clear communication of validation failures or invalid operations