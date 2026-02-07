---
description: "Task list for In-Memory Console Todo Application implementation"
---

# Tasks: In-Memory Console Todo Application

**Input**: Design documents from `/specs/001-console-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Tests are included as required by the constitution's Test-First approach.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure per implementation plan in src/ and tests/
- [x] T002 Initialize Python 3.13+ project with basic configuration
- [x] T003 [P] Configure linting and formatting tools (pylint, black, flake8)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T004 Create TodoTask data model in src/models/todo.py
- [x] T005 Create TodoList collection model in src/models/todo.py
- [x] T006 [P] Create validation utilities in src/lib/validators.py
- [x] T007 Create todo service interface in src/services/todo_service.py
- [x] T008 Create basic CLI structure in src/cli/todo_cli.py
- [x] T009 Configure pytest testing framework and basic test structure

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Todo Task (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new todo tasks with unique IDs and store them in memory

**Independent Test**: Can be fully tested by running the add command with a task description and verifying that a unique ID is assigned and the task appears in the list.

### Tests for User Story 1 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T010 [P] [US1] Unit test for TodoTask model creation in tests/unit/test_models.py
- [x] T011 [P] [US1] Unit test for TodoList add_task functionality in tests/unit/test_models.py
- [x] T012 [P] [US1] Unit test for todo service add_task in tests/unit/test_services.py
- [x] T013 [P] [US1] Integration test for add command in tests/integration/test_end_to_end.py

### Implementation for User Story 1

- [x] T014 [P] [US1] Implement TodoTask dataclass in src/models/todo.py
- [x] T015 [US1] Implement TodoList add_task method in src/models/todo.py
- [x] T016 [US1] Implement todo service add_task method in src/services/todo_service.py
- [x] T017 [US1] Implement add command in CLI interface in src/cli/todo_cli.py
- [x] T018 [US1] Add validation for task descriptions in src/lib/validators.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View All Todo Tasks (Priority: P1)

**Goal**: Enable users to view all their todo tasks with IDs, descriptions, and completion status

**Independent Test**: Can be fully tested by adding tasks and then viewing the list to confirm all tasks are displayed with correct information.

### Tests for User Story 2 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T019 [P] [US2] Unit test for TodoList get_all_tasks functionality in tests/unit/test_models.py
- [x] T020 [P] [US2] Unit test for todo service list_tasks in tests/unit/test_services.py
- [x] T021 [P] [US2] Integration test for list command in tests/integration/test_end_to_end.py

### Implementation for User Story 2

- [x] T022 [US2] Implement TodoList get_all_tasks method in src/models/todo.py
- [x] T023 [US2] Implement todo service list_tasks method in src/services/todo_service.py
- [x] T024 [US2] Implement list command in CLI interface in src/cli/todo_cli.py
- [x] T025 [US2] Add formatting for task display in src/cli/todo_cli.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Mark Task as Complete/Incomplete (Priority: P1)

**Goal**: Enable users to mark tasks as complete or incomplete by their ID

**Independent Test**: Can be fully tested by marking a task as complete and then viewing the task list to confirm the status has changed.

### Tests for User Story 3 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T026 [P] [US3] Unit test for TodoList complete_task functionality in tests/unit/test_models.py
- [x] T027 [P] [US3] Unit test for TodoList incomplete_task functionality in tests/unit/test_models.py
- [x] T028 [P] [US3] Unit test for todo service complete_task in tests/unit/test_services.py
- [x] T029 [P] [US3] Unit test for todo service incomplete_task in tests/unit/test_services.py
- [x] T030 [P] [US3] Integration test for complete/incomplete commands in tests/integration/test_end_to_end.py

### Implementation for User Story 3

- [x] T031 [US3] Implement TodoList complete_task method in src/models/todo.py
- [x] T032 [US3] Implement TodoList incomplete_task method in src/models/todo.py
- [x] T033 [US3] Implement todo service complete_task method in src/services/todo_service.py
- [x] T034 [US3] Implement todo service incomplete_task method in src/services/todo_service.py
- [x] T035 [US3] Implement complete command in CLI interface in src/cli/todo_cli.py
- [x] T036 [US3] Implement incomplete command in CLI interface in src/cli/todo_cli.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: User Story 4 - Update Task Description (Priority: P2)

**Goal**: Enable users to update the description of an existing task by its ID

**Independent Test**: Can be fully tested by updating a task description and then viewing the task to confirm the change was applied.

### Tests for User Story 4 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T037 [P] [US4] Unit test for TodoList update_task functionality in tests/unit/test_models.py
- [x] T038 [P] [US4] Unit test for todo service update_task in tests/unit/test_services.py
- [x] T039 [P] [US4] Integration test for update command in tests/integration/test_end_to_end.py

### Implementation for User Story 4

- [x] T040 [US4] Implement TodoList update_task method in src/models/todo.py
- [x] T041 [US4] Implement todo service update_task method in src/services/todo_service.py
- [x] T042 [US4] Implement update command in CLI interface in src/cli/todo_cli.py

**Checkpoint**: User Stories 1, 2, 3, and 4 should all work independently

---

## Phase 7: User Story 5 - Delete Task (Priority: P2)

**Goal**: Enable users to delete tasks by their ID

**Independent Test**: Can be fully tested by deleting a task and then viewing the list to confirm the task is no longer present.

### Tests for User Story 5 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [x] T043 [P] [US5] Unit test for TodoList delete_task functionality in tests/unit/test_models.py
- [x] T044 [P] [US5] Unit test for todo service delete_task in tests/unit/test_services.py
- [x] T045 [P] [US5] Integration test for delete command in tests/integration/test_end_to_end.py

### Implementation for User Story 5

- [x] T046 [US5] Implement TodoList delete_task method in src/models/todo.py
- [x] T047 [US5] Implement todo service delete_task method in src/services/todo_service.py
- [x] T048 [US5] Implement delete command in CLI interface in src/cli/todo_cli.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T049 [P] Add comprehensive error handling and user-friendly messages across all commands in src/cli/todo_cli.py
- [x] T050 [P] Add input validation for all commands in src/lib/validators.py
- [x] T051 [P] Add help documentation and usage instructions to CLI in src/cli/todo_cli.py
- [x] T052 [P] Add edge case handling for invalid task IDs and commands in src/services/todo_service.py
- [x] T053 [P] Additional unit tests for edge cases in tests/unit/test_models.py and tests/unit/test_services.py
- [x] T054 Run quickstart validation and end-to-end testing in tests/integration/test_end_to_end.py

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 3 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 4 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 5 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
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
# Launch all tests for User Story 1 together:
Task: "Unit test for TodoTask model creation in tests/unit/test_models.py"
Task: "Unit test for TodoList add_task functionality in tests/unit/test_models.py"
Task: "Unit test for todo service add_task in tests/unit/test_services.py"
Task: "Integration test for add command in tests/integration/test_end_to_end.py"

# Launch all models for User Story 1 together:
Task: "Implement TodoTask dataclass in src/models/todo.py"
Task: "Implement TodoList add_task method in src/models/todo.py"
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
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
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