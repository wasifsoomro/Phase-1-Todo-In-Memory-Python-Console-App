import pytest
from src.models.todo import TodoItem, TodoList
from src.services.todo_service import TodoService, ValidationError, NotFoundError


class TestEdgeCases:
    """Test cases for edge cases and validation."""

    def test_empty_title_validation(self):
        """Test validation for empty title when adding todo."""
        service = TodoService()

        with pytest.raises(ValidationError, match="Error: Title cannot be empty"):
            service.add_item("")

        with pytest.raises(ValidationError, match="Error: Title cannot be empty"):
            service.add_item("   ")  # whitespace only

        with pytest.raises(ValidationError, match="Error: Title cannot be empty"):
            service.add_item("\t\n")  # tabs and newlines only

    def test_invalid_todo_id_handling(self):
        """Test handling of invalid todo ID operations."""
        service = TodoService()

        # Add an item first
        service.add_item("Test Todo")

        # Try to get non-existent item
        item = service.get_item_by_id(999)
        assert item is None

        # Try to update non-existent item
        with pytest.raises(NotFoundError, match="Error: Todo with ID 999 not found"):
            service.update_item_status(999, True)

        # Try to delete non-existent item
        with pytest.raises(NotFoundError, match="Error: Todo with ID 999 not found"):
            service.delete_item(999)

    def test_invalid_completion_status(self):
        """Test validation for non-boolean completion status."""
        service = TodoService()

        item = service.add_item("Test Todo")

        # Try to update with non-boolean status
        with pytest.raises(ValidationError, match="Error: Completed must be a boolean value"):
            service.update_item_status(item.id, "true")

        with pytest.raises(ValidationError, match="Error: Completed must be a boolean value"):
            service.update_item_status(item.id, 1)

        with pytest.raises(ValidationError, match="Error: Completed must be a boolean value"):
            service.update_item_status(item.id, "complete")

    def test_invalid_menu_option_handling(self):
        """Test handling of invalid menu options in CLI (conceptual test)."""
        # This is tested in the CLI tests but conceptually ensures invalid input is handled
        service = TodoService()

        # Try to parse invalid ID
        with pytest.raises(ValueError):
            int("abc")

        with pytest.raises(ValueError):
            int("")

    def test_non_existent_todo_operations(self):
        """Test operations on non-existent todos."""
        service = TodoService()

        # Try operations on empty list
        items = service.get_all_items()
        assert len(items) == 0

        item = service.get_item_by_id(1)
        assert item is None

        # Add one item, then try operations on non-existent ID
        service.add_item("Test Todo")

        # Try to update non-existent ID
        with pytest.raises(NotFoundError, match="Error: Todo with ID 999 not found"):
            service.update_item_status(999, True)

        # Try to delete non-existent ID
        with pytest.raises(NotFoundError, match="Error: Todo with ID 999 not found"):
            service.delete_item(999)

    def test_large_title_handling(self):
        """Test handling of very large titles."""
        service = TodoService()

        # Very long title (1000 characters)
        long_title = "a" * 1000

        item = service.add_item(long_title)
        assert item.title == long_title

    def test_special_characters_in_title(self):
        """Test handling of special characters in titles."""
        service = TodoService()

        special_titles = [
            "Test with spaces",
            "Test with numbers 123",
            "Test with symbols !@#$%^&*()",
            "Test with unicode: café",
            "Test with 'quotes'",
            'Test with "double quotes"'
        ]

        for i, title in enumerate(special_titles):
            item = service.add_item(title)
            assert item.title == title

    def test_special_characters_in_description(self):
        """Test handling of special characters in descriptions."""
        service = TodoService()

        special_descriptions = [
            "Description with spaces",
            "Description with numbers 123",
            "Description with symbols !@#$%^&*()",
            "Description with unicode: café",
            "Description with 'quotes'",
            'Description with "double quotes"'
        ]

        for i, desc in enumerate(special_descriptions):
            item = service.add_item(f"Todo {i}", desc)
            assert item.description == desc

    def test_multiple_whitespace_handling(self):
        """Test handling of titles with multiple whitespace."""
        service = TodoService()

        # Title with leading/trailing whitespace should be stripped
        item = service.add_item("  Test Title  ")
        assert item.title == "Test Title"  # Whitespace should be stripped

        # Description with leading/trailing whitespace should be preserved as-is
        item2 = service.add_item("Test Title 2", "  Test Description  ")
        assert item2.description == "  Test Description  "  # Whitespace preserved

    def test_concurrent_operations(self):
        """Test that operations work correctly in sequence."""
        service = TodoService()

        # Add multiple items
        item1 = service.add_item("Todo 1")
        item2 = service.add_item("Todo 2")
        item3 = service.add_item("Todo 3")

        # Verify all exist
        all_items = service.get_all_items()
        assert len(all_items) == 3

        # Update some statuses
        service.update_item_status(item1.id, True)
        service.update_item_status(item3.id, True)

        # Verify counts
        assert service.count_completed_items() == 2
        assert service.count_items() == 3

        # Delete one
        service.delete_item(item2.id)

        # Verify counts after deletion
        assert service.count_items() == 2
        assert service.count_completed_items() == 2  # Still 2 completed

        # Verify remaining items
        remaining_items = service.get_all_items()
        assert len(remaining_items) == 2
        assert item1.id in [item.id for item in remaining_items]
        assert item3.id in [item.id for item in remaining_items]
        assert item2.id not in [item.id for item in remaining_items]