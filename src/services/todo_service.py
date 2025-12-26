from typing import List, Optional
from ..models.todo import TodoItem, TodoList


class TodoServiceError(Exception):
    """Base exception for todo service errors."""
    pass


class ValidationError(TodoServiceError):
    """Exception raised for validation errors."""
    pass


class NotFoundError(TodoServiceError):
    """Exception raised when a todo item is not found."""
    pass


class TodoService:
    """
    Business logic for todo operations.
    """

    def __init__(self):
        self.todo_list = TodoList()

    def add_item(self, title: str, description: str = "") -> TodoItem:
        """
        Add a new todo item to the list.

        Args:
            title: Title of the new todo item (must not be empty)
            description: Optional description of the new todo item

        Returns:
            TodoItem: The newly created todo item

        Raises:
            ValidationError: If title is empty or invalid
        """
        # Additional validation at service level
        if not title or not title.strip():
            raise ValidationError("Error: Title cannot be empty")

        try:
            return self.todo_list.add_item(title, description)
        except ValueError as e:
            raise ValidationError(f"Error: {str(e)}")

    def get_all_items(self) -> List[TodoItem]:
        """
        Get all todo items from the list.

        Returns:
            List[TodoItem]: All todo items in the list
        """
        return self.todo_list.get_all_items()

    def get_item_by_id(self, item_id: int) -> Optional[TodoItem]:
        """
        Get a specific todo item by its ID.

        Args:
            item_id: The ID of the todo item to retrieve

        Returns:
            TodoItem or None: The todo item if found, None otherwise
        """
        return self.todo_list.get_item_by_id(item_id)

    def update_item_status(self, item_id: int, completed: bool) -> bool:
        """
        Update the completion status of a todo item.

        Args:
            item_id: The ID of the todo item to update
            completed: The new completion status

        Returns:
            bool: True if the item was found and updated, False otherwise

        Raises:
            ValidationError: If completed parameter is not a boolean
            NotFoundError: If the item with the given ID is not found
        """
        try:
            result = self.todo_list.update_item_status(item_id, completed)
            if not result:
                raise NotFoundError(f"Error: Todo with ID {item_id} not found")
            return result
        except ValueError as e:
            raise ValidationError(f"Error: {str(e)}")

    def delete_item(self, item_id: int) -> bool:
        """
        Delete a todo item by its ID.

        Args:
            item_id: The ID of the todo item to delete

        Returns:
            bool: True if the item was found and deleted, False otherwise

        Raises:
            NotFoundError: If the item with the given ID is not found
        """
        result = self.todo_list.delete_item(item_id)
        if not result:
            raise NotFoundError(f"Error: Todo with ID {item_id} not found")
        return result

    def count_items(self) -> int:
        """
        Get the total number of items.

        Returns:
            int: The total number of items in the list
        """
        return self.todo_list.count_items()

    def count_completed_items(self) -> int:
        """
        Get the number of completed items.

        Returns:
            int: The number of completed items in the list
        """
        return self.todo_list.count_completed_items()