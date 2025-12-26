import pytest
from src.models.todo import TodoItem, TodoList
from src.services.todo_service import TodoService


class TestCompletionTracking:
    """Test cases for todo completion tracking functionality."""

    def test_todo_item_initially_incomplete(self):
        """Test that new todo items are initially marked as incomplete."""
        todo_list = TodoList()
        item = todo_list.add_item("Test Todo")

        assert item.completed is False

    def test_todo_item_completion_status_change(self):
        """Test changing the completion status of a todo item."""
        todo_list = TodoList()
        item = todo_list.add_item("Test Todo")

        # Mark as complete
        result = todo_list.update_item_status(item.id, True)
        assert result is True
        assert item.completed is True

        # Mark as incomplete again
        result = todo_list.update_item_status(item.id, False)
        assert result is True
        assert item.completed is False

    def test_todo_list_completion_counting(self):
        """Test counting completed items in the todo list."""
        todo_list = TodoList()

        # Add items
        item1 = todo_list.add_item("Todo 1")
        item2 = todo_list.add_item("Todo 2")
        item3 = todo_list.add_item("Todo 3")

        # Initially all incomplete
        assert todo_list.count_completed_items() == 0

        # Mark one as complete
        todo_list.update_item_status(item1.id, True)
        assert todo_list.count_completed_items() == 1

        # Mark another as complete
        todo_list.update_item_status(item2.id, True)
        assert todo_list.count_completed_items() == 2

        # Mark one as incomplete
        todo_list.update_item_status(item1.id, False)
        assert todo_list.count_completed_items() == 1

    def test_todo_service_completion_tracking(self):
        """Test completion tracking through the service layer."""
        service = TodoService()

        # Add items
        item1 = service.add_item("Todo 1")
        item2 = service.add_item("Todo 2")

        # Initially all incomplete
        assert service.count_completed_items() == 0

        # Mark one as complete
        service.update_item_status(item1.id, True)
        assert service.count_completed_items() == 1
        assert service.get_item_by_id(item1.id).completed is True

        # Mark the other as complete
        service.update_item_status(item2.id, True)
        assert service.count_completed_items() == 2
        assert service.get_item_by_id(item2.id).completed is True

        # Mark one as incomplete
        service.update_item_status(item1.id, False)
        assert service.count_completed_items() == 1
        assert service.get_item_by_id(item1.id).completed is False
        assert service.get_item_by_id(item2.id).completed is True

    def test_completion_persistence(self):
        """Test that completion status persists in the todo list."""
        service = TodoService()

        item = service.add_item("Test Todo")

        # Change status multiple times and verify persistence
        service.update_item_status(item.id, True)
        retrieved_item = service.get_item_by_id(item.id)
        assert retrieved_item is not None
        assert retrieved_item.completed is True

        service.update_item_status(item.id, False)
        retrieved_item = service.get_item_by_id(item.id)
        assert retrieved_item is not None
        assert retrieved_item.completed is False

        service.update_item_status(item.id, True)
        retrieved_item = service.get_item_by_id(item.id)
        assert retrieved_item is not None
        assert retrieved_item.completed is True