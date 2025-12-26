from dataclasses import dataclass
from datetime import datetime
from typing import List, Optional


@dataclass
class TodoItem:
    """
    Represents a single task in the todo list.

    Attributes:
        id (int): Unique identifier assigned automatically, positive integer
        title (str): Required title of the todo item, non-empty
        description (str): Optional description of the todo item, can be empty
        completed (bool): Status indicating if the todo is completed, defaults to false
        created_at (datetime): Timestamp when the todo was created, automatically set
    """
    id: int
    title: str
    description: str
    completed: bool
    created_at: datetime

    def __post_init__(self):
        """Validate the TodoItem after initialization."""
        if not self.title.strip():
            raise ValueError("Title cannot be empty")
        if not isinstance(self.completed, bool):
            raise ValueError("Completed must be a boolean value")


class TodoList:
    """
    Collection of Todo Items stored in memory with methods for operations.

    Attributes:
        items (list): Collection of TodoItem objects
        next_id (int): Next available ID for new todo items, starts at 1
    """

    def __init__(self):
        self.items: List[TodoItem] = []
        self.next_id: int = 1

    def add_item(self, title: str, description: str = "") -> TodoItem:
        """
        Creates new TodoItem with unique ID.

        Args:
            title: Title of the new todo item
            description: Optional description of the new todo item

        Returns:
            TodoItem: The newly created todo item

        Raises:
            ValueError: If title is empty or contains only whitespace
        """
        if not title.strip():
            raise ValueError("Title cannot be empty")

        todo_item = TodoItem(
            id=self.next_id,
            title=title.strip(),
            description=description,
            completed=False,
            created_at=datetime.now()
        )

        self.items.append(todo_item)
        self.next_id += 1

        return todo_item

    def get_all_items(self) -> List[TodoItem]:
        """
        Returns all TodoItems in the collection.

        Returns:
            List[TodoItem]: All todo items in the list
        """
        return self.items.copy()

    def get_item_by_id(self, item_id: int) -> Optional[TodoItem]:
        """
        Returns specific TodoItem or None if not found.

        Args:
            item_id: The ID of the todo item to retrieve

        Returns:
            TodoItem or None: The todo item if found, None otherwise
        """
        for item in self.items:
            if item.id == item_id:
                return item
        return None

    def update_item_status(self, item_id: int, completed: bool) -> bool:
        """
        Updates the completion status of a TodoItem.

        Args:
            item_id: The ID of the todo item to update
            completed: The new completion status

        Returns:
            bool: True if the item was found and updated, False otherwise
        """
        item = self.get_item_by_id(item_id)
        if item is None:
            return False

        if not isinstance(completed, bool):
            raise ValueError("Completed must be a boolean value")

        item.completed = completed
        return True

    def delete_item(self, item_id: int) -> bool:
        """
        Removes TodoItem from the collection.

        Args:
            item_id: The ID of the todo item to delete

        Returns:
            bool: True if the item was found and deleted, False otherwise
        """
        item = self.get_item_by_id(item_id)
        if item is None:
            return False

        self.items.remove(item)
        return True

    def count_items(self) -> int:
        """
        Returns the total number of items.

        Returns:
            int: The total number of items in the list
        """
        return len(self.items)

    def count_completed_items(self) -> int:
        """
        Returns the number of completed items.

        Returns:
            int: The number of completed items in the list
        """
        return sum(1 for item in self.items if item.completed)