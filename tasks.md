# Tasks: In-Memory Python Console Todo Application (Phase I)

**Input**: Design documents from `/specs/001-console-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Not explicitly requested - manual testing covers all acceptance scenarios.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story?] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3, US4)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `todo/`, `main.py` at repository root
- Paths shown follow project structure from plan.md

<!--
  ============================================================================
  IMPORTANT: Tasks below are organized by user story for independent implementation.
  Each user story can be developed, tested, and delivered independently.
  ============================================================================
-->

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create todo/ package directory in todo/
- [X] T002 Create __init__.py in todo/
- [X] T003 [P] Create Todo dataclass in todo/models.py with fields (id, description, completed) and validation in __post_init__
- [X] T004 [P] Create TodoRepository class in todo/models.py with dict storage, ID counter, and 6 methods (add, get_by_id, get_all, update, delete, mark_complete)
- [X] T005 [P] Create TodoService class in todo/service.py with 5 operations (add_todo, get_all_todos, update_todo, delete_todo, mark_complete) and result tuple returns (success, message)
- [X] T006 [P] Create TodoCLI class structure in todo/cli.py with run() method and placeholder command handlers
- [X] T007 [P] Create main.py entry point in main.py with TodoCLI instantiation and if __name__ == "__main__" guard

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T008 [US1] Implement Todo dataclass in todo/models.py with fields (id, description, completed) and validation in __post_init__
- [X] T009 [US1] Implement TodoRepository class in todo/models.py with dict storage, ID counter, and 6 methods (add, get_by_id, get_all, update, delete, mark_complete)
- [X] T010 [US1] Implement TodoService class in todo/service.py with 5 operations (add_todo, get_all_todos, update_todo, delete_todo, mark_complete) and result tuple returns (success, message)
- [X] T011 [US1] Implement TodoCLI class structure in todo/cli.py with run() method and command handlers
- [X] T012 [US1] Implement command parsing in todo/cli.py with parse_command() method and shlex support for quoted strings
- [X] T013 [US1] Implement main.py entry point in main.py with TodoCLI instantiation and if __name__ == "__main__" guard

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add and View Tasks (Priority: P1) 🎯 MVP

**Goal**: Enable users to create tasks and view their task list

**Independent Test**: User can add tasks and immediately see them displayed in the list

### Implementation for User Story 1

- [ ] T014 [US1] Implement add command handler in todo/cli.py with validation (non-empty description) and service call
- [ ] T015 [US1] Implement list command handler in todo/cli.py that calls service and formats display with [ ]/[X] markers and status summary
- [ ] T016 [US1] Add display formatting in todo/cli.py with _display_todos() helper method showing ID, status marker, truncated description (80 chars)
- [ ] T017 [US1] Add help command in todo/cli.py with _show_help() method displaying all 7 commands with descriptions and examples
- [ ] T018 [US1] Add exit/quit command handling in todo/cli.py with clean termination and "Goodbye!" message
- [ ] T019 [US1] Add error formatting in todo/cli.py with _display_error() helper method for ✗ Error prefix and help suggestions

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Complete Tasks (Priority: P2)

**Goal**: Enable users to mark tasks as complete with visual status distinction

**Independent Test**: User can add a task, mark it complete, and verify it shows [X] marker in list

### Implementation for User Story 2

- [ ] T020 [US2] Implement complete command handler in todo/cli.py with ID validation (numeric) and service call to mark_complete()

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Update and Delete Tasks (Priority: P3)

**Goal**: Enable users to modify task descriptions and remove unwanted tasks

**Independent Test**: User can change task text and delete tasks while other functionality continues to work correctly

### Implementation for User Story 3

- [ ] T021 [P] [US3] Implement update command handler in todo/cli.py with ID and description validation and service call
- [ ] T022 [P] [US3] Implement delete command handler in todo/cli.py with ID validation and service call

**Checkpoint**: At this point, User Stories 1, 2, AND 3 should all work independently

---

## Phase 6: User Story 4 - Help and Navigation (Priority: P4)

**Goal**: Provide discoverability and command reference for new users

**Independent Test**: Users can type "help" and understand all commands without external documentation

**Note**: Most help functionality already implemented in Phase 3 (T017, T018, T019). This phase ensures completeness.

### Implementation for User Story 4

- [ ] T023 [US4] Verify help command includes all 7 commands (add, list, update, delete, complete, help, exit/quit) in todo/cli.py
- [ ] T024 [US4] Verify unknown command handling suggests "help" with error message in todo/cli.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories and final validation

- [ ] T025 [P] Create comprehensive README.md in repository root with quickstart guide, examples, and troubleshooting based on quickstart.md
- [ ] T026 [P] Add application start banner in todo/cli.py showing "Todo Application (Phase I)" and initial help prompt
- [ ] T027 Manual validation: Run `python main.py` and test all 4 user stories independently per quickstart.md scenarios
- [ ] T028 Manual validation: Test edge cases (empty description, invalid ID, non-existent ID, long descriptions, Unicode characters, duplicate descriptions)
- [ ] T029 Manual validation: Verify application runs via single command (`python main.py`) and all commands behave predictably
- [ ] T030 Manual validation: Verify code structure matches plan (models.py, service.py, cli.py separation) and is beginner-readable

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-6)**: All depend on Foundational phase completion
  - User stories must proceed in priority order (P1 → P2 → P3 → P4)
  - Story independence: Each story can be tested independently, but must build on foundation
- **Polish (Phase 7)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - Depends on US1 for list command foundation
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - Help command primarily complete from US1; verification only

### Within Each User Story

- Foundation complete before user story work begins
- Command handlers in order: add → list → complete → update → delete → help → exit
- Service layer methods before CLI handlers that call them
- Repository layer methods before service layer methods that call them
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel (T001-T007)
- T021 and T022 (update and delete handlers) can run in parallel
- T025 and T026 (README and banner) can run in parallel

---

## Parallel Example: Phase 3 (User Story 1)

```bash
# Launch all command handlers together:
Task: "Implement add command handler in todo/cli.py with validation (non-empty description) and service call"
Task: "Implement list command handler in todo/cli.py that calls service and formats display with [ ]/[X] markers and status summary"
Task: "Add display formatting in todo/cli.py with _display_todos() helper method"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1 (add, list, help, exit commands)
4. **STOP and VALIDATE**: Test User Story 1 independently per quickstart.md
5. Demo if ready - users can add tasks and view their list

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Demo (MVP!)
3. Add User Story 2 → Test independently → Demo
4. Add User Story 3 → Test independently → Demo
5. Add User Story 4 → Test independently → Demo
6. Each story adds value without breaking previous stories

### Sequential Single-Developer Strategy

With single developer (agentic AI):

1. Team completes Setup + Foundational together (Phases 1-2)
2. Once Foundational is done:
   - Implement User Story 1 (add, list, help, exit) → Test independently
   - Implement User Story 2 (complete) → Test independently
   - Implement User Story 3 (update, delete) → Test independently
   - Implement User Story 4 (help verification) → Test independently
3. Stories complete and integrate independently

---

## Acceptance Criteria per User Story

### User Story 1 (Add and View Tasks) - MVP

**Independent Test**: User can launch app, add tasks, and immediately see them in list

**Validation**:
- [ ] App starts with banner and prompt
- [ ] `add <description>` creates task and confirms "✓ Added: <description>"
- [ ] `list` displays tasks with ID, [ ]/[X] marker, and status summary
- [ ] `list` with no tasks shows "No tasks. Use 'add <description>' to create one."
- [ ] Tasks appear at end of list when added
- [ ] Multiple tasks all display correctly

### User Story 2 (Complete Tasks)

**Independent Test**: User can mark task as complete and verify visual status change

**Validation**:
- [ ] `complete <id>` marks task with ID as completed and confirms "✓ Completed task #<id>: <description>"
- [ ] `list` shows completed tasks with [X] marker
- [ ] Completed tasks clearly distinguished from pending tasks
- [ ] Completing non-existent ID shows error "✗ Error: Task #<id> not found"
- [ ] Completing already-completed task remains complete without error

### User Story 3 (Update and Delete Tasks)

**Independent Test**: User can modify and remove tasks while other features work

**Validation**:
- [ ] `update <id> <description>` changes text and confirms "✓ Updated task #<id>: <new_description>"
- [ ] Updating non-existent ID shows error "✗ Error: Task #<id> not found"
- [ ] `delete <id>` removes task and confirms "✓ Deleted task #<id>: <description>"
- [ ] Deleting non-existent ID shows error "✗ Error: Task #<id> not found"
- [ ] Remaining tasks maintain original IDs after deletion (no renumbering)
- [ ] `update` and `delete` work with tasks from US1/US2

### User Story 4 (Help and Navigation)

**Independent Test**: Users can discover commands without external documentation

**Validation**:
- [ ] `help` displays all 7 commands with descriptions and examples
- [ ] Unknown command shows error with "Type 'help' for available commands" suggestion
- [ ] Help displays cleanly without interfering with previous output
- [ ] `exit` and `quit` both terminate application with "Goodbye!" message

---

## Manual Testing Checklist (No Automated Tests)

### Core Features (FR-001 through FR-010)

- [ ] FR-001: Users can add tasks with text description
- [ ] FR-002: System displays tasks with unique IDs and completion status
- [ ] FR-003: Users can mark specific tasks as complete
- [ ] FR-004: Users can update task descriptions by ID
- [ ] FR-005: Users can delete tasks by ID
- [ ] FR-006: System displays help information showing all commands
- [ ] FR-007: System provides clear error messages for invalid commands or non-existent IDs
- [ ] FR-008: System validates task descriptions are not empty
- [ ] FR-009: System validates task IDs are numeric
- [ ] FR-010: System handles updates/deletions without renumbering remaining tasks

### Edge Cases

- [ ] Empty description rejected with helpful error
- [ ] Whitespace-only description rejected
- [ ] Very long description (>1000 chars) handled correctly
- [ ] Unicode and special characters display correctly
- [ ] Duplicate descriptions both stored with unique IDs
- [ ] Invalid ID format (letters) rejected
- [ ] Non-existent ID shows clear error
- [ ] Gaps after deletion handled correctly (IDs remain stable)

### Success Criteria (SC-001 through SC-006)

- [ ] SC-001: User can complete full workflow within 2 minutes
- [ ] SC-002: Application handles 100 tasks without degradation
- [ ] SC-003: 100% of core features work for all acceptance scenarios
- [ ] SC-004: New users can use all features with help command only
- [ ] SC-005: Code structure demonstrates clean separation (models, service, CLI)
- [ ] SC-006: Application runs via single command (`python main.py`)

---

## Notes

- [P] tasks = different files, no dependencies (can run in parallel)
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Manual testing required per quickstart.md (no automated tests specified)
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
- All tasks follow strict checklist format: `- [ ] [ID] [P?] [Story?] Description with file path`
