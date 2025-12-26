# Todo Application

A console-based todo application that allows users to add, view, update, and delete todo items through an interactive menu system.

## Features

- Add, view, update, and delete todo items
- Mark todos as complete/incomplete
- Unique ID assignment for each todo
- In-memory storage during runtime
- Interactive menu system
- Error handling for invalid operations
- Comprehensive validation and edge case handling

## Requirements

- Python 3.13 or higher

## Installation

1. Clone the repository
2. Navigate to the project directory
3. Install dependencies: `pip install -e .` (optional, for development)

## Usage

Run the application:
```bash
python src/cli/main.py
```

Or if installed in development mode:
```bash
todo
```

## Project Structure

```
src/
├── models/
│   └── todo.py          # TodoItem and TodoList data models
├── services/
│   └── todo_service.py  # Business logic for todo operations
└── cli/
    └── main.py          # Interactive console menu interface

tests/
└── unit/
    ├── test_todo.py     # Unit tests for todo functionality
    ├── test_cli.py      # Unit tests for CLI functionality
    ├── test_completion.py # Unit tests for completion tracking
    └── test_edge_cases.py # Unit tests for edge cases and validation
```

## Development

To run tests:
```bash
python -m pytest tests/
```

To run specific test file:
```bash
python -m pytest tests/unit/test_todo.py
```

## Architecture

The application follows a clean architecture pattern with clear separation of concerns:

- **Models** (`src/models/`): Data representation and validation
- **Services** (`src/services/`): Business logic and operations
- **CLI** (`src/cli/`): User interface and interaction

## Error Handling

The application provides clear error messages for various scenarios:
- Empty titles are not allowed
- Invalid IDs result in appropriate error messages
- Non-boolean completion status values are rejected
- Invalid menu options are handled gracefully

## Validation

Comprehensive validation is implemented at multiple levels:
- Input validation in the service layer
- Data integrity validation in the model layer
- User experience validation in the CLI layer