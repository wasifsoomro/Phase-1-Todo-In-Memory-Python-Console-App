# Quickstart Guide: Todo Application

## Running the Application

1. Ensure Python 3.13+ is installed on your system
2. Navigate to the project root directory
3. Run the application with the command: `python src/cli/main.py`
4. The interactive menu will appear, allowing you to select options by number

## Basic Usage

### Adding a Todo
1. Select option "1" or "Add Todo" from the main menu
2. Enter the title for your new todo item
3. Optionally enter a description
4. The system will assign a unique ID and add the item to your list

### Viewing Todos
1. Select option "2" or "View Todos" from the main menu
2. All todos will be displayed with their ID, title, description, and completion status
3. Completed items will be marked with a checkmark or similar indicator

### Completing a Todo
1. Select option "3" or "Complete Todo" from the main menu
2. Enter the ID of the todo you wish to mark as complete
3. The system will update the status and confirm the change

### Deleting a Todo
1. Select option "4" or "Delete Todo" from the main menu
2. Enter the ID of the todo you wish to delete
3. The system will remove the item and confirm the deletion

### Exiting the Application
1. Select option "5" or "Exit" from the main menu
2. The application will terminate gracefully

## Error Handling

- If you enter an invalid menu option, the system will prompt you to try again
- If you enter an invalid ID for a todo operation, the system will show an error message
- If you attempt to add a todo with an empty title, the system will prompt for a valid title
- All error messages are designed to be user-friendly and informative