---
description: "Task list for Interactive CLI Mode Update implementation"
---

# Tasks: Interactive CLI Mode Update

**Input**: Design documents from `/specs/002-interactive-cli/`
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

- [ ] T001 [P] [Setup] Create interactive session service file in src/services/interactive_session.py
- [ ] T002 [P] [Setup] Update CLI module to support interactive mode in src/cli/todo_cli.py
- [ ] T003 [P] [Setup] Create unit test file for interactive session in tests/unit/test_interactive.py

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T004 [P] [Foundation] Implement InteractiveSession class with basic structure in src/services/interactive_session.py
- [ ] T005 [P] [Foundation] Add command processing functionality to InteractiveSession in src/services/interactive_session.py
- [ ] T006 [P] [Foundation] Implement basic REPL loop in CLI module in src/cli/todo_cli.py
- [ ] T007 [P] [Foundation] Add command-line flag for interactive mode in src/cli/todo_cli.py
- [ ] T008 [P] [Foundation] Create basic unit tests for InteractiveSession in tests/unit/test_interactive.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Interactive Session Mode (Priority: P1) 🎯 MVP

**Goal**: Enable interactive mode that runs in a single session, accepting multiple commands without restarting Python

**Independent Test**: Can be fully tested by starting the interactive mode, adding a task, listing tasks, and confirming the task persists in memory across commands within the same session.

### Tests for User Story 1 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T009 [P] [US1] Unit test for InteractiveSession initialization in tests/unit/test_interactive.py
- [ ] T010 [P] [US1] Unit test for basic command processing in tests/unit/test_interactive.py
- [ ] T011 [P] [US1] Integration test for interactive session persistence in tests/integration/test_interactive_cli.py
- [ ] T012 [P] [US1] Test for REPL loop functionality in tests/unit/test_interactive.py

### Implementation for User Story 1

- [ ] T013 [US1] Implement basic InteractiveSession with TodoService instance in src/services/interactive_session.py
- [ ] T014 [US1] Add process_command method to handle basic commands in src/services/interactive_session.py
- [ ] T015 [US1] Implement is_running and shutdown methods in src/services/interactive_session.py
- [ ] T016 [US1] Add REPL loop implementation in src/cli/todo_cli.py
- [ ] T017 [US1] Connect InteractiveSession to REPL loop in src/cli/todo_cli.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Add Tasks in Interactive Session (Priority: P1)

**Goal**: Enable users to add tasks in the interactive session so that they can build up their todo list without restarting the application between each task addition

**Independent Test**: Can be fully tested by entering multiple "add" commands in the same session and verifying all tasks are stored in memory.

### Tests for User Story 2 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T018 [P] [US2] Unit test for add command processing in tests/unit/test_interactive.py
- [ ] T019 [P] [US2] Test for multiple add commands in same session in tests/unit/test_interactive.py
- [ ] T020 [P] [US2] Integration test for add command in interactive session in tests/integration/test_interactive_cli.py
- [ ] T021 [P] [US2] Test for add command validation in tests/unit/test_interactive.py

### Implementation for User Story 2

- [ ] T022 [US2] Implement add command handler in InteractiveSession in src/services/interactive_session.py
- [ ] T023 [US2] Add command parsing for add command in src/services/interactive_session.py
- [ ] T024 [US2] Test integration with existing add_task service method in src/services/interactive_session.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - View Tasks in Interactive Session (Priority: P1)

**Goal**: Enable users to view all tasks in the interactive session so that they can see their current todo list without losing the session state

**Independent Test**: Can be fully tested by adding tasks and then using the list command to verify all tasks are displayed from memory.

### Tests for User Story 3 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T025 [P] [US3] Unit test for list command processing in tests/unit/test_interactive.py
- [ ] T026 [P] [US3] Test for list command with multiple tasks in tests/unit/test_interactive.py
- [ ] T027 [P] [US3] Integration test for list command in interactive session in tests/integration/test_interactive_cli.py
- [ ] T028 [P] [US3] Test for list command with no tasks in tests/unit/test_interactive.py

### Implementation for User Story 3

- [ ] T029 [US3] Implement list command handler in InteractiveSession in src/services/interactive_session.py
- [ ] T030 [US3] Add command parsing for list command in src/services/interactive_session.py
- [ ] T031 [US3] Test integration with existing list_tasks service method in src/services/interactive_session.py

**Checkpoint**: User Stories 1, 2, and 3 should all work independently

---

## Phase 6: User Story 4 - Complete/Incomplete Tasks in Interactive Session (Priority: P2)

**Goal**: Enable users to mark tasks as complete or incomplete in the interactive session so that they can track their progress without losing the session state

**Independent Test**: Can be fully tested by marking a task as complete and then viewing the task list to confirm the status has changed within the same session.

### Tests for User Story 4 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T032 [P] [US4] Unit test for complete command processing in tests/unit/test_interactive.py
- [ ] T033 [P] [US4] Unit test for incomplete command processing in tests/unit/test_interactive.py
- [ ] T034 [P] [US4] Integration test for complete/incomplete commands in tests/integration/test_interactive_cli.py
- [ ] T035 [P] [US4] Test for complete/incomplete validation in tests/unit/test_interactive.py

### Implementation for User Story 4

- [ ] T036 [US4] Implement complete command handler in InteractiveSession in src/services/interactive_session.py
- [ ] T037 [US4] Implement incomplete command handler in InteractiveSession in src/services/interactive_session.py
- [ ] T038 [US4] Add command parsing for complete/incomplete commands in src/services/interactive_session.py
- [ ] T039 [US4] Test integration with existing complete_task/incomplete_task service methods in src/services/interactive_session.py

**Checkpoint**: User Stories 1, 2, 3, and 4 should all work independently

---

## Phase 7: User Story 5 - Update and Delete Tasks in Interactive Session (Priority: P2)

**Goal**: Enable users to update and delete tasks in the interactive session so that they can modify their todo list without losing the session state

**Independent Test**: Can be fully tested by updating and deleting tasks within the same session and verifying the changes persist.

### Tests for User Story 5 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T040 [P] [US5] Unit test for update command processing in tests/unit/test_interactive.py
- [ ] T041 [P] [US5] Unit test for delete command processing in tests/unit/test_interactive.py
- [ ] T042 [P] [US5] Integration test for update/delete commands in tests/integration/test_interactive_cli.py
- [ ] T043 [P] [US5] Test for update/delete validation in tests/unit/test_interactive.py

### Implementation for User Story 5

- [ ] T044 [US5] Implement update command handler in InteractiveSession in src/services/interactive_session.py
- [ ] T045 [US5] Implement delete command handler in InteractiveSession in src/services/interactive_session.py
- [ ] T046 [US5] Add command parsing for update/delete commands in src/services/interactive_session.py
- [ ] T047 [US5] Test integration with existing update_task/delete_task service methods in src/services/interactive_session.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: User Story 6 - Session Management (Priority: P2)

**Goal**: Enable users to exit the interactive session gracefully so that the application terminates properly when they're done

**Independent Test**: Can be fully tested by entering "exit" or "quit" and verifying the application terminates cleanly.

### Tests for User Story 6 ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T048 [P] [US6] Unit test for exit command processing in tests/unit/test_interactive.py
- [ ] T049 [P] [US6] Unit test for quit command processing in tests/unit/test_interactive.py
- [ ] T050 [P] [US6] Integration test for session termination in tests/integration/test_interactive_cli.py
- [ ] T051 [P] [US6] Test for graceful shutdown in tests/unit/test_interactive.py

### Implementation for User Story 6

- [ ] T052 [US6] Implement exit command handler in InteractiveSession in src/services/interactive_session.py
- [ ] T053 [US6] Implement quit command handler in InteractiveSession in src/services/interactive_session.py
- [ ] T054 [US6] Add command parsing for exit/quit commands in src/services/interactive_session.py
- [ ] T055 [US6] Test session termination functionality in src/services/interactive_session.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 9: Error Handling & Validation (Cross-cutting)

**Purpose**: Implement comprehensive error handling that continues the session

- [ ] T056 [P] [Error] Add error handling for invalid commands in src/services/interactive_session.py
- [ ] T057 [P] [Error] Add error handling for invalid task IDs in src/services/interactive_session.py
- [ ] T058 [P] [Error] Add error handling for malformed commands in src/services/interactive_session.py
- [ ] T059 [P] [Error] Add error handling for empty input in src/cli/todo_cli.py
- [ ] T060 [P] [Error] Add unit tests for all error scenarios in tests/unit/test_interactive.py
- [ ] T061 [P] [Error] Add integration tests for error scenarios in tests/integration/test_interactive_cli.py

---

## Phase 10: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T062 [P] Add proper prompt display ("todo> ") in src/cli/todo_cli.py
- [ ] T063 [P] Add help command functionality in src/services/interactive_session.py
- [ ] T064 [P] Add command history (optional) in src/services/interactive_session.py
- [ ] T065 [P] Add comprehensive integration tests in tests/integration/test_interactive_cli.py
- [ ] T066 [P] Add edge case handling for all commands in src/services/interactive_session.py
- [ ] T067 [P] Add documentation comments to new methods in src/services/interactive_session.py
- [ ] T068 [P] Run end-to-end validation tests in tests/integration/test_interactive_cli.py

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Error Handling (Phase 9)**: Can be implemented in parallel with user stories or after
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 3 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 4 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 5 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 6 (P2)**: Can start after Foundational (Phase 2) - No dependencies on other stories

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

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
7. Add User Story 6 → Test independently → Deploy/Demo
8. Add Error Handling → Test → Deploy/Demo
9. Add Polish → Test → Deploy/Demo
10. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
   - Developer F: User Story 6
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