import pytest
from datetime import datetime
from src.models.todo import TodoItem, TodoList
from src.services.todo_service import TodoService, ValidationError, NotFoundError


class TestTodoItem:
    """Test cases for TodoItem model."""

    def test_todo_item_creation(self):
        """Test creating a TodoItem with valid data."""
        item = TodoItem(
            id=1,
            title="Test Todo",
            description="Test Description",
            completed=False,
            created_at=datetime.now()
        )

        assert item.id == 1
        assert item.title == "Test Todo"
        assert item.description == "Test Description"
        assert item.completed is False
        assert isinstance(item.created_at, datetime)

    def test_todo_item_title_validation(self):
        """Test that TodoItem raises error for empty title."""
        with pytest.raises(ValueError, match="Title cannot be empty"):
            TodoItem(
                id=1,
                title="",
                description="Test Description",
                completed=False,
                created_at=datetime.now()
            )

        with pytest.raises(ValueError, match="Title cannot be empty"):
            TodoItem(
                id=1,
                title="   ",  # whitespace only
                description="Test Description",
                completed=False,
                created_at=datetime.now()
            )

    def test_todo_item_completed_validation(self):
        """Test that TodoItem raises error for non-boolean completed value."""
        with pytest.raises(ValueError, match="Completed must be a boolean value"):
            TodoItem(
                id=1,
                title="Test Todo",
                description="Test Description",
                completed="true",  # string instead of boolean
                created_at=datetime.now()
            )


class TestTodoList:
    """Test cases for TodoList model."""

    def test_add_item(self):
        """Test adding items to TodoList."""
        todo_list = TodoList()

        item = todo_list.add_item("Test Todo", "Test Description")

        assert len(todo_list.items) == 1
        assert item.id == 1
        assert item.title == "Test Todo"
        assert item.description == "Test Description"
        assert item.completed is False
        assert isinstance(item.created_at, datetime)

    def test_add_item_with_default_description(self):
        """Test adding items with empty description."""
        todo_list = TodoList()

        item = todo_list.add_item("Test Todo")

        assert len(todo_list.items) == 1
        assert item.id == 1
        assert item.title == "Test Todo"
        assert item.description == ""
        assert item.completed is False

    def test_add_item_title_validation(self):
        """Test that TodoList validates title when adding items."""
        todo_list = TodoList()

        with pytest.raises(ValueError, match="Title cannot be empty"):
            todo_list.add_item("")

        with pytest.raises(ValueError, match="Title cannot be empty"):
            todo_list.add_item("   ")  # whitespace only

    def test_get_all_items(self):
        """Test getting all items from TodoList."""
        todo_list = TodoList()

        item1 = todo_list.add_item("Todo 1")
        item2 = todo_list.add_item("Todo 2")

        all_items = todo_list.get_all_items()

        assert len(all_items) == 2
        assert all_items[0] == item1
        assert all_items[1] == item2

    def test_get_item_by_id(self):
        """Test getting an item by ID from TodoList."""
        todo_list = TodoList()

        item1 = todo_list.add_item("Todo 1")
        item2 = todo_list.add_item("Todo 2")

        found_item = todo_list.get_item_by_id(1)
        assert found_item == item1

        found_item = todo_list.get_item_by_id(2)
        assert found_item == item2

        not_found = todo_list.get_item_by_id(999)
        assert not_found is None

    def test_update_item_status(self):
        """Test updating item completion status."""
        todo_list = TodoList()

        item = todo_list.add_item("Test Todo")

        result = todo_list.update_item_status(1, True)
        assert result is True
        assert item.completed is True

        result = todo_list.update_item_status(1, False)
        assert result is True
        assert item.completed is False

    def test_update_item_status_not_found(self):
        """Test updating status of non-existent item."""
        todo_list = TodoList()

        result = todo_list.update_item_status(999, True)
        assert result is False

    def test_update_item_status_validation(self):
        """Test validation when updating status with non-boolean."""
        todo_list = TodoList()

        item = todo_list.add_item("Test Todo")

        with pytest.raises(ValueError, match="Completed must be a boolean value"):
            todo_list.update_item_status(1, "true")

    def test_delete_item(self):
        """Test deleting an item from TodoList."""
        todo_list = TodoList()

        item = todo_list.add_item("Test Todo")

        result = todo_list.delete_item(1)
        assert result is True
        assert len(todo_list.items) == 0

    def test_delete_item_not_found(self):
        """Test deleting a non-existent item."""
        todo_list = TodoList()

        result = todo_list.delete_item(999)
        assert result is False

    def test_count_items(self):
        """Test counting items in TodoList."""
        todo_list = TodoList()

        assert todo_list.count_items() == 0

        todo_list.add_item("Todo 1")
        assert todo_list.count_items() == 1

        todo_list.add_item("Todo 2")
        assert todo_list.count_items() == 2

    def test_count_completed_items(self):
        """Test counting completed items in TodoList."""
        todo_list = TodoList()

        item1 = todo_list.add_item("Todo 1")
        item2 = todo_list.add_item("Todo 2")

        assert todo_list.count_completed_items() == 0

        todo_list.update_item_status(1, True)
        assert todo_list.count_completed_items() == 1

        todo_list.update_item_status(2, True)
        assert todo_list.count_completed_items() == 2


class TestTodoService:
    """Test cases for TodoService."""

    def test_add_item(self):
        """Test adding items via TodoService."""
        service = TodoService()

        item = service.add_item("Test Todo", "Test Description")

        assert item.id == 1
        assert item.title == "Test Todo"
        assert item.description == "Test Description"
        assert item.completed is False
        assert len(service.get_all_items()) == 1

    def test_add_item_validation_error(self):
        """Test that TodoService raises ValidationError for empty title."""
        service = TodoService()

        with pytest.raises(ValidationError, match="Error: Title cannot be empty"):
            service.add_item("")

    def test_get_all_items(self):
        """Test getting all items via TodoService."""
        service = TodoService()

        service.add_item("Todo 1")
        service.add_item("Todo 2")

        all_items = service.get_all_items()

        assert len(all_items) == 2

    def test_get_item_by_id(self):
        """Test getting an item by ID via TodoService."""
        service = TodoService()

        item = service.add_item("Test Todo")

        found_item = service.get_item_by_id(1)
        assert found_item == item

        not_found = service.get_item_by_id(999)
        assert not_found is None

    def test_update_item_status(self):
        """Test updating item status via TodoService."""
        service = TodoService()

        service.add_item("Test Todo")

        result = service.update_item_status(1, True)
        assert result is True

        item = service.get_item_by_id(1)
        assert item.completed is True

    def test_update_item_status_not_found(self):
        """Test updating status of non-existent item via TodoService."""
        service = TodoService()

        with pytest.raises(NotFoundError, match="Error: Todo with ID 999 not found"):
            service.update_item_status(999, True)

    def test_update_item_status_validation_error(self):
        """Test validation when updating status with non-boolean via TodoService."""
        service = TodoService()

        service.add_item("Test Todo")

        with pytest.raises(ValidationError, match="Error: Completed must be a boolean value"):
            service.update_item_status(1, "true")

    def test_delete_item(self):
        """Test deleting items via TodoService."""
        service = TodoService()

        service.add_item("Test Todo")

        result = service.delete_item(1)
        assert result is True
        assert len(service.get_all_items()) == 0

    def test_delete_item_not_found(self):
        """Test deleting non-existent item via TodoService."""
        service = TodoService()

        with pytest.raises(NotFoundError, match="Error: Todo with ID 999 not found"):
            service.delete_item(999)

    def test_count_items(self):
        """Test counting items via TodoService."""
        service = TodoService()

        assert service.count_items() == 0

        service.add_item("Todo 1")
        assert service.count_items() == 1

        service.add_item("Todo 2")
        assert service.count_items() == 2

    def test_count_completed_items(self):
        """Test counting completed items via TodoService."""
        service = TodoService()

        service.add_item("Todo 1")
        service.add_item("Todo 2")

        assert service.count_completed_items() == 0

        service.update_item_status(1, True)
        assert service.count_completed_items() == 1