---
description: "Task list for Phase I In-Memory Console Todo App implementation"
---

# Tasks: Phase I – In-Memory Console Todo App

**Input**: Design documents from `/specs/001-in-memory-todo/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project directory structure: src/models/, src/services/, src/cli/
- [X] T002 Create requirements.txt file with Python version requirement
- [X] T003 [P] Create __init__.py files in src/, src/models/, src/services/, src/cli/

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T004 Create Task data model in src/models/task.py
- [X] T005 Create TaskService in src/services/task_service.py with in-memory storage
- [X] T006 Set up basic CLI menu structure in src/cli/main.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Todo Item (Priority: P1) 🎯 MVP

**Goal**: Users can add new todo items to their in-memory list via command line interface

**Independent Test**: Can be fully tested by adding a new todo item via the command line interface and verifying it appears in the list

### Implementation for User Story 1

- [X] T007 [P] [US1] Implement Task class with id, title, completed attributes in src/models/task.py
- [X] T008 [US1] Add add_task method to TaskService in src/services/task_service.py
- [X] T009 [US1] Create add todo functionality in CLI menu in src/cli/main.py
- [X] T010 [US1] Add input validation for empty todo descriptions in src/cli/main.py
- [X] T011 [US1] Add success/error messages for add operation in src/cli/main.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View Todo List (Priority: P1)

**Goal**: Users can view their current todo list with all tasks and their completion status

**Independent Test**: Can be fully tested by adding one or more tasks and then viewing the complete list to verify all items are displayed

### Implementation for User Story 2

- [X] T012 [P] [US2] Add get_all_tasks method to TaskService in src/services/task_service.py
- [X] T013 [US2] Implement view todo list functionality in CLI menu in src/cli/main.py
- [X] T014 [US2] Format display output with ID, title, and completion status in src/cli/main.py
- [X] T015 [US2] Handle empty list case with appropriate message in src/cli/main.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Mark Todo as Complete (Priority: P2)

**Goal**: Users can mark todo items as complete to track progress and distinguish completed tasks

**Independent Test**: Can be fully tested by marking an existing todo as complete and verifying its status changes in the view

### Implementation for User Story 3

- [X] T016 [P] [US3] Add mark_complete method to TaskService in src/services/task_service.py
- [X] T017 [US3] Implement mark complete functionality in CLI menu in src/cli/main.py
- [X] T018 [US3] Add validation for valid task ID in src/cli/main.py
- [X] T019 [US3] Add success/error messages for mark complete operation in src/cli/main.py

**Checkpoint**: User Stories 1, 2, and 3 should now be independently functional

---

## Phase 6: User Story 4 - Update Todo Description (Priority: P2)

**Goal**: Users can update the description of their existing todo items

**Independent Test**: Can be fully tested by updating an existing todo description and verifying the change persists in the list

### Implementation for User Story 4

- [X] T020 [P] [US4] Add update_task method to TaskService in src/services/task_service.py
- [X] T021 [US4] Implement update todo functionality in CLI menu in src/cli/main.py
- [X] T022 [US4] Add validation for valid task ID and non-empty description in src/cli/main.py
- [X] T023 [US4] Add success/error messages for update operation in src/cli/main.py

**Checkpoint**: User Stories 1, 2, 3, and 4 should now be independently functional

---

## Phase 7: User Story 5 - Delete Todo Item (Priority: P3)

**Goal**: Users can delete todo items from their list

**Independent Test**: Can be fully tested by deleting an existing todo item and verifying it no longer appears in the list

### Implementation for User Story 5

- [X] T024 [P] [US5] Add delete_task method to TaskService in src/services/task_service.py
- [X] T025 [US5] Implement delete todo functionality in CLI menu in src/cli/main.py
- [X] T026 [US5] Add validation for valid task ID in src/cli/main.py
- [X] T027 [US5] Add success/error messages for delete operation in src/cli/main.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T028 [P] Add comprehensive error handling for all operations in src/cli/main.py
- [X] T029 Add proper menu navigation and exit functionality in src/cli/main.py
- [X] T030 [P] Add input validation across all CLI functions in src/cli/main.py
- [X] T031 Add proper ID generation and management in src/services/task_service.py
- [X] T032 [P] Implement edge case handling (non-existent IDs, empty descriptions) in src/cli/main.py
- [X] T033 Run quickstart validation and fix any issues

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
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3 but should be independently testable
- **User Story 5 (P5)**: Can start after Foundational (Phase 2) - May integrate with previous stories but should be independently testable

### Within Each User Story

- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all models for User Story 1 together:
Task: "Implement Task class with id, title, completed attributes in src/models/task.py"
Task: "Add add_task method to TaskService in src/services/task_service.py"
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
5. Each story adds value without breaking previous stories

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