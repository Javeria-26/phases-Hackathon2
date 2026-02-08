# Tasks: Python Console Todo App (Phase I)

**Input**: Design documents from `/specs/001-python-console-todo/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Manual console testing only - no automated test tasks included per specification

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3, US4)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below use single project structure per plan.md

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Initialize Python 3.13+ project with uv in repository root
- [x] T002 [P] Create src/ directory structure with models/, services/, ui/ subdirectories
- [x] T003 [P] Create tests/ directory structure with contract/, integration/, unit/ subdirectories
- [x] T004 [P] Create pyproject.toml with project metadata and Python 3.13+ requirement
- [x] T005 [P] Create README.md with project overview and Phase I scope

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T006 Create Todo dataclass in src/models/todo.py with id, title, description, status, created_at attributes
- [x] T007 Create TodoService class in src/services/todo_service.py with empty todos list and next_id counter
- [x] T008 [P] Create Console class in src/ui/console.py with display_menu method showing 6 options
- [x] T009 [P] Create main.py entry point in src/ with basic application loop and menu routing
- [x] T010 Add input validation helper methods to Console class in src/ui/console.py for numeric input and non-empty strings

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Create and View Todos (Priority: P1) 🎯 MVP

**Goal**: Users can add new todos with title and optional description, and view all todos with their details

**Independent Test**: Launch app, add several todos with different titles and descriptions, view the list, verify all todos appear with correct ID, title, description, and status

### Implementation for User Story 1

- [x] T011 [P] [US1] Implement add_todo method in src/services/todo_service.py that validates title, creates Todo with next_id, appends to list, increments counter
- [x] T012 [P] [US1] Implement get_all_todos method in src/services/todo_service.py that returns the todos list
- [x] T013 [US1] Implement handle_add_todo method in src/ui/console.py that prompts for title and description, validates title non-empty, calls service
- [x] T014 [US1] Implement handle_view_todos method in src/ui/console.py that retrieves all todos and displays formatted list with ID, title, description, status
- [x] T015 [US1] Connect add_todo and view_todos menu options to handlers in src/main.py application loop
- [x] T016 [US1] Add empty list message in handle_view_todos in src/ui/console.py when no todos exist

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Mark Todos Complete (Priority: P2)

**Goal**: Users can mark any todo as complete by its ID to track progress

**Independent Test**: Create several todos, mark some as complete by ID, view the list, verify completed todos show "complete" status while others remain "pending"

### Implementation for User Story 2

- [x] T017 [P] [US2] Implement find_todo_by_id helper method in src/services/todo_service.py that searches todos list and returns todo or None
- [x] T018 [US2] Implement mark_complete method in src/services/todo_service.py that finds todo by ID and sets status to "complete"
- [x] T019 [US2] Implement handle_mark_complete method in src/ui/console.py that prompts for ID, validates numeric input, calls service, displays result
- [x] T020 [US2] Connect mark_complete menu option to handler in src/main.py application loop
- [x] T021 [US2] Add idempotent handling in mark_complete in src/services/todo_service.py to acknowledge already-complete todos

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Update Todo Details (Priority: P3)

**Goal**: Users can edit todo titles and descriptions by ID to correct mistakes or update task details

**Independent Test**: Create todos, update their titles and descriptions by ID, view the list, verify changes are reflected correctly

### Implementation for User Story 3

- [x] T022 [US3] Implement update_todo method in src/services/todo_service.py that finds todo by ID and updates title and/or description if provided
- [x] T023 [US3] Implement handle_update_todo method in src/ui/console.py that prompts for ID, new title (optional), new description (optional), calls service
- [x] T024 [US3] Add logic in handle_update_todo in src/ui/console.py to keep current values when user presses Enter without input
- [x] T025 [US3] Connect update_todo menu option to handler in src/main.py application loop

**Checkpoint**: At this point, User Stories 1, 2, AND 3 should all work independently

---

## Phase 6: User Story 4 - Delete Todos (Priority: P4)

**Goal**: Users can remove todos by ID that are no longer relevant or were created by mistake

**Independent Test**: Create several todos, delete specific ones by ID, view the list, verify deleted todos no longer appear

### Implementation for User Story 4

- [x] T026 [US4] Implement delete_todo method in src/services/todo_service.py that finds todo by ID and removes it from the list
- [x] T027 [US4] Implement handle_delete_todo method in src/ui/console.py that prompts for ID, validates numeric input, calls service, displays confirmation
- [x] T028 [US4] Connect delete_todo menu option to handler in src/main.py application loop

**Checkpoint**: All user stories should now be independently functional

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T029 [P] Add comprehensive error handling for non-existent IDs across all operations in src/services/todo_service.py
- [x] T030 [P] Add error messages for invalid input (non-numeric IDs, empty titles) in src/ui/console.py
- [x] T031 [P] Add success messages with checkmarks (✓) for all operations in src/ui/console.py per CLI contract
- [x] T032 [P] Add error messages with cross marks (✗) for all error cases in src/ui/console.py per CLI contract
- [x] T033 Implement exit option (menu choice 6) in src/main.py that displays thank you message and terminates cleanly
- [x] T034 Update README.md with installation instructions, usage examples, and Phase I limitations (no persistence)
- [x] T035 Manual validation: Test all 5 features sequentially (Add → View → Mark Complete → Update → Delete) and verify success criteria SC-001 through SC-010

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-6)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3 → P4)
- **Polish (Phase 7)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - Uses find_todo_by_id helper but independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - Uses find_todo_by_id helper but independently testable
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - Uses find_todo_by_id helper but independently testable

### Within Each User Story

- Service layer methods before UI handlers
- UI handlers before main.py routing
- Core implementation before edge case handling
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- Service and UI tasks within a story marked [P] can run in parallel if they don't depend on each other
- All Polish tasks marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch service and UI tasks together for User Story 1:
Task T011: "Implement add_todo method in src/services/todo_service.py"
Task T012: "Implement get_all_todos method in src/services/todo_service.py"

# Then connect them:
Task T013: "Implement handle_add_todo method in src/ui/console.py"
Task T014: "Implement handle_view_todos method in src/ui/console.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1 (Create and View Todos)
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Verify SC-001, SC-002, SC-006 (partial), SC-008, SC-009, SC-010

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → MVP complete! ✅
3. Add User Story 2 → Test independently → Progress tracking added
4. Add User Story 3 → Test independently → Editing capability added
5. Add User Story 4 → Test independently → Full CRUD complete
6. Complete Polish → All success criteria met
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1 (T011-T016)
   - Developer B: User Story 2 (T017-T021)
   - Developer C: User Story 3 (T022-T025)
   - Developer D: User Story 4 (T026-T028)
3. Stories complete and integrate independently
4. Team completes Polish together

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- No automated tests in Phase I per specification (manual testing only)
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
- All file paths are relative to repository root
- Python 3.13+ required per constitution
- No external dependencies beyond Python standard library
