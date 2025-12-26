#!/usr/bin/env python3
"""
Interactive console application for the todo list.
Provides an intuitive menu system that allows users to select different operations
using numbered options and receive clear feedback.
"""

import sys
import os
from typing import Optional

# Add the src directory to the path to allow imports
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..'))

from src.services.todo_service import TodoService, ValidationError, NotFoundError


class TodoConsoleApp:
    """Main console application for the todo list."""

    def __init__(self):
        self.service = TodoService()
        self.running = True

    def display_menu(self):
        """Display the interactive menu with numbered options."""
        print("\n" + "="*50)
        print("TODO APPLICATION")
        print("="*50)
        print("1. Add Todo")
        print("2. View Todos")
        print("3. Complete Todo")
        print("4. Delete Todo")
        print("5. Exit")
        print("="*50)

    def get_user_input(self, prompt: str) -> str:
        """
        Get user input with proper error handling.

        Args:
            prompt: The prompt to display to the user

        Returns:
            str: The user's input
        """
        try:
            return input(prompt).strip()
        except (EOFError, KeyboardInterrupt):
            print("\n\nApplication interrupted. Goodbye!")
            sys.exit(0)

    def handle_add_todo(self):
        """Handle adding a new todo item."""
        print("\n--- Add New Todo ---")

        title = self.get_user_input("Enter todo title: ")
        if not title:
            print("Error: Title cannot be empty")
            return

        description = self.get_user_input("Enter description (optional, press Enter to skip): ")

        try:
            item = self.service.add_item(title, description)
            print(f"Todo added successfully with ID: {item.id}")
        except ValidationError as e:
            print(str(e))

    def handle_view_todos(self):
        """Handle viewing all todo items."""
        print("\n--- All Todos ---")

        items = self.service.get_all_items()

        if not items:
            print("No todos found")
            return

        for item in items:
            status = "✓" if item.completed else "○"
            print(f"ID: {item.id} | [{status}] {item.title}")
            if item.description:
                print(f"     Description: {item.description}")
            print(f"     Created: {item.created_at.strftime('%Y-%m-%d %H:%M:%S')}")
            print("-" * 40)

    def handle_complete_todo(self):
        """Handle marking a todo as complete/incomplete."""
        print("\n--- Complete Todo ---")

        if not self.service.get_all_items():
            print("No todos available to complete")
            return

        try:
            item_id_str = self.get_user_input("Enter the ID of the todo to mark as complete: ")
            if not item_id_str:
                print("Error: ID cannot be empty")
                return

            item_id = int(item_id_str)
        except ValueError:
            print("Error: Please enter a valid numeric ID")
            return

        try:
            # Ask if user wants to mark as complete or incomplete
            action = self.get_user_input("Mark as complete (c) or incomplete (i)? [c/i]: ").lower()
            if action in ['i', 'incomplete', 'false']:
                completed = False
            else:
                completed = True  # Default to complete if user enters 'c', 'complete', or anything else

            self.service.update_item_status(item_id, completed)
            status = "complete" if completed else "incomplete"
            print(f"Todo {item_id} marked as {status}")
        except NotFoundError as e:
            print(str(e))
        except ValidationError as e:
            print(str(e))

    def handle_delete_todo(self):
        """Handle deleting a todo item."""
        print("\n--- Delete Todo ---")

        if not self.service.get_all_items():
            print("No todos available to delete")
            return

        try:
            item_id_str = self.get_user_input("Enter the ID of the todo to delete: ")
            if not item_id_str:
                print("Error: ID cannot be empty")
                return

            item_id = int(item_id_str)
        except ValueError:
            print("Error: Please enter a valid numeric ID")
            return

        try:
            self.service.delete_item(item_id)
            print(f"Todo {item_id} deleted successfully")
        except NotFoundError as e:
            print(str(e))

    def handle_exit(self):
        """Handle exiting the application."""
        print("Thank you for using the Todo Application. Goodbye!")
        self.running = False

    def handle_invalid_menu_option(self):
        """Handle invalid menu options."""
        print("Error: Invalid menu option. Please select a number between 1-5.")

    def run(self):
        """Run the main application loop."""
        print("Welcome to the Todo Application!")

        while self.running:
            self.display_menu()

            choice = self.get_user_input("\nSelect an option (1-5): ")

            if choice == "1":
                self.handle_add_todo()
            elif choice == "2":
                self.handle_view_todos()
            elif choice == "3":
                self.handle_complete_todo()
            elif choice == "4":
                self.handle_delete_todo()
            elif choice == "5":
                self.handle_exit()
            else:
                self.handle_invalid_menu_option()


def main():
    """Main entry point for the application."""
    app = TodoConsoleApp()
    app.run()


if __name__ == "__main__":
    main()