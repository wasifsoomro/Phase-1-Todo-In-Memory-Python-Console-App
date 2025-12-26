---
description: "Task list for Phase I In-Memory Python Console Todo Application"
---

# Tasks: Todo Application Core Functionality

**Input**: Design documents from `/specs/001-todo-spec/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md (required), data-model.md, contracts/, quickstart.md

**Tests**: The feature specification includes requirements for error handling and validation, so unit tests will be included.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below assume single project - adjust based on plan.md structure

<!--
  ============================================================================
  IMPORTANT: The tasks below are GENERATED based on:
  - User stories from spec.md (with their priorities P1, P2, P3...)
  - Feature requirements from plan.md
  - Entities from data-model.md
  - Endpoints from contracts/

  Tasks MUST be organized by user story so each story can be:
  - Implemented independently
  - Tested independently
  - Delivered as an MVP increment

  Each task follows the checklist format: - [ ] T### [P?] [US#] Description with file path
  ============================================================================
-->

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project structure per implementation plan with src/, tests/ directories
- [X] T002 Initialize Python project with proper configuration
- [X] T003 [P] Configure basic linting and formatting tools

---
## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T004 Create TodoItem model in src/models/todo.py with id, title, description, completed, created_at fields
- [X] T005 Create TodoList model in src/models/todo.py with items list and next_id counter
- [X] T006 [P] Implement basic validation for TodoItem (title not empty, completed is boolean)
- [X] T007 Create todo service with operations in src/services/todo_service.py
- [X] T008 [P] Implement error handling infrastructure for validation errors

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---
## Phase 3: User Story 1 - Basic Todo Management (Priority: P1) 🎯 MVP

**Goal**: Allow users to add, view, update, and delete todo items with in-memory storage

**Independent Test**: Can be fully tested by adding a todo item, viewing the list, updating the status, and deleting items. The application should maintain state consistently in memory throughout the session.

### Tests for User Story 1 (OPTIONAL - included based on requirements) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [X] T009 [P] [US1] Unit test for TodoItem creation with validation in tests/unit/test_todo.py
- [X] T010 [P] [US1] Unit test for TodoList operations in tests/unit/test_todo.py
- [X] T011 [P] [US1] Unit test for adding todo items in tests/unit/test_todo.py

### Implementation for User Story 1

- [X] T012 [P] [US1] Implement TodoItem model with id, title, description, completed, created_at in src/models/todo.py
- [X] T013 [P] [US1] Implement TodoList model with add_item, get_all_items, get_item_by_id operations in src/models/todo.py
- [X] T014 [US1] Implement add_item method in src/services/todo_service.py
- [X] T015 [US1] Implement get_all_items method in src/services/todo_service.py
- [X] T016 [US1] Implement get_item_by_id method in src/services/todo_service.py
- [X] T017 [US1] Implement update_item_status method in src/services/todo_service.py
- [X] T018 [US1] Implement delete_item method in src/services/todo_service.py
- [X] T019 [US1] Add validation for non-empty title in src/services/todo_service.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---
## Phase 4: User Story 2 - Interactive Console Menu (Priority: P2)

**Goal**: Provide an intuitive menu system that allows users to select different operations using numbered options and receive clear feedback

**Independent Test**: Can be tested by launching the application and navigating through the menu options, verifying that each option performs the expected action and provides appropriate feedback.

### Tests for User Story 2 (OPTIONAL - included based on requirements) ⚠️

- [X] T020 [P] [US2] Unit test for console menu display in tests/unit/test_cli.py
- [X] T021 [P] [US2] Unit test for user input handling in tests/unit/test_cli.py

### Implementation for User Story 2

- [X] T022 [US2] Create main console application in src/cli/main.py
- [X] T023 [US2] Implement interactive menu display with numbered options in src/cli/main.py
- [X] T024 [US2] Implement user input handling for menu selection in src/cli/main.py
- [X] T025 [US2] Integrate menu options with todo service operations in src/cli/main.py
- [X] T026 [US2] Add clear feedback messages after each operation in src/cli/main.py
- [X] T027 [US2] Implement continuous loop until user selects "Exit" in src/cli/main.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---
## Phase 5: User Story 3 - Todo Completion Tracking (Priority: P3)

**Goal**: Allow users to track which tasks have been completed by marking todos as complete/incomplete and displaying status clearly

**Independent Test**: Can be tested by marking todos as complete and incomplete, verifying that the status changes persist in memory and are reflected in the display.

### Tests for User Story 3 (OPTIONAL - included based on requirements) ⚠️

- [X] T028 [P] [US3] Unit test for marking todos as complete/incomplete in tests/unit/test_todo.py
- [X] T029 [P] [US3] Unit test for status persistence in tests/unit/test_todo.py

### Implementation for User Story 3

- [X] T030 [US3] Enhance TodoItem model to support status transitions in src/models/todo.py
- [X] T031 [US3] Update TodoList model to support completion tracking in src/models/todo.py
- [X] T032 [US3] Add completion tracking methods to todo service in src/services/todo_service.py
- [X] T033 [US3] Update console interface to display completion status clearly in src/cli/main.py
- [X] T034 [US3] Add menu option for marking todos as complete/incomplete in src/cli/main.py

**Checkpoint**: All user stories should now be independently functional

---
## Phase 6: Edge Cases and Validation (Priority: P1/P2/P3)

**Goal**: Handle all edge cases identified in the specification with proper validation and error handling

**Independent Test**: Can be tested by attempting invalid operations (empty titles, invalid IDs, non-existent todos) and verifying appropriate error messages.

### Tests for Edge Cases (OPTIONAL - included based on requirements) ⚠️

- [X] T035 [P] [US1] Unit test for empty title validation in tests/unit/test_todo.py
- [X] T036 [P] [US1] Unit test for invalid todo ID handling in tests/unit/test_todo.py
- [X] T037 [P] [US1] Unit test for non-existent todo operations in tests/unit/test_todo.py

### Implementation for Edge Cases

- [X] T038 [US1] Implement validation for empty input when adding todo title in src/services/todo_service.py
- [X] T039 [US1] Implement error handling for non-existent todo operations in src/services/todo_service.py
- [X] T040 [US2] Implement validation for invalid menu options in src/cli/main.py
- [X] T041 [US1] Add proper error messages for all validation failures in src/services/todo_service.py
- [X] T042 [US2] Ensure graceful handling of invalid inputs in src/cli/main.py

**Checkpoint**: All edge cases are handled appropriately with user-friendly error messages

---
## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T043 [P] Documentation updates in README.md
- [X] T044 Code cleanup and refactoring
- [X] T045 Performance validation to ensure <1 second response time
- [X] T046 [P] Additional unit tests (if requested) in tests/unit/
- [X] T047 Security validation for input sanitization
- [X] T048 Run quickstart.md validation

---
## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Edge Cases (Phase 6)**: Depends on User Story 1 foundational work
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints/cli
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---
## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Unit test for TodoItem creation with validation in tests/unit/test_todo.py"
Task: "Unit test for TodoList operations in tests/unit/test_todo.py"
Task: "Unit test for adding todo items in tests/unit/test_todo.py"

# Launch all models for User Story 1 together:
Task: "Implement TodoItem model with id, title, description, completed, created_at in src/models/todo.py"
Task: "Implement TodoList model with add_item, get_all_items, get_item_by_id operations in src/models/todo.py"
```

---
## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add Edge Cases → Test independently → Deploy/Demo
6. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
3. Stories complete and integrate independently

---
## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence