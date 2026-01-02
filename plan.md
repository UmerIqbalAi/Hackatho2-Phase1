# Implementation Plan: In-Memory Python Console Todo Application (Phase I)

**Branch**: `001-console-todo-app` | **Date**: 2026-01-03 | **Spec**: [spec.md](spec.md)
**Input**: Feature specification from `/specs/001-console-todo-app/spec.md`

**Note**: This template is filled in by `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

A single-process, in-memory, command-line Todo application designed with clear separation of concerns (domain, application, and interface layers) following Phase I constitution requirements. The architecture prioritizes simplicity, correctness, and extensibility for future phases (web, AI, persistence). All code will be AI-generated using Claude Code with no manual intervention.

## Technical Context

**Language/Version**: Python 3.13
**Primary Dependencies**: Standard Python library only (no external packages required)
**Storage**: In-memory (lists, dicts, classes) - no persistence
**Testing**: N/A (unit testing optional unless explicitly requested)
**Target Platform**: Console/CLI (cross-platform)
**Project Type**: Single project (console application)
**Performance Goals**: <100ms per operation, supports 100+ tasks without degradation
**Constraints**: Single-process, synchronous, <10MB memory footprint
**Scale/Scope**: Single user, in-memory storage, 5 core operations

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### Correctness First
✅ **PASS**: All operations will be deterministic with clear error handling. Input validation will reject invalid commands and data (empty descriptions, non-numeric IDs). All functional requirements map to testable behaviors.

### Incremental Evolution
✅ **PASS**: Clean separation of concerns (models → service → CLI) enables future evolution to web and AI layers without breaking core logic. In-memory model maps cleanly to future database schema. Service layer abstracts business logic from interface.

### Simplicity Before Scale
✅ **PASS**: Using only standard Python library, simple data structures (list, dict, class), and linear command execution. No premature abstractions - single service class, simple CLI parser, straightforward I/O.

### Separation of Concerns
✅ **PASS**: Clear three-layer architecture:
- Domain Layer: Todo entity, TodoRepository (in-memory collection)
- Application Layer: TodoService (business rules and validation)
- Interface Layer: TodoCLI (command parsing, I/O formatting)

Cross-cutting concerns (error messages, validation) handled consistently at appropriate layers.

### AI-Native Design
✅ **PASS**: Service layer provides deterministic operations (add, view, update, delete, complete) that future AI interface can safely invoke without bypassing business rules. CLI is a thin wrapper around service logic.

### Reproducibility
✅ **PASS**: Single-command execution (`python main.py`), explicit in-memory behavior (no external state), standard library only (no version conflicts). README will document exact behavior and command usage.

**Constitution Check Result**: ✅ ALL GATES PASSED

## Project Structure

### Documentation (this feature)

```text
specs/001-console-todo-app/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
└── contracts/           # Phase 1 output (/sp.plan command)
    └── todo-operations.txt
```

### Source Code (repository root)

```text
todo/
├── __init__.py
├── models.py            # Todo entity, TodoRepository
├── service.py           # TodoService with business logic
└── cli.py               # TodoCLI with command parsing and I/O

main.py                  # Application entry point
README.md                # Usage instructions
```

**Structure Decision**: Flat `todo/` package structure with three modules matching constitution's separation of concerns requirement. No abstractions beyond what Phase I needs. All files at repository root for easy navigation and single-command execution.

## Complexity Tracking

> No constitution violations. Complexity tracking table not applicable.

## Design Details

### Architecture Layers

#### 1. Domain Layer (`todo/models.py`)

**Todo Entity**:
- Fields: `id` (int), `description` (str), `completed` (bool)
- Validation: `description` cannot be empty or whitespace
- Immutability: `id` assigned on creation, never changes

**TodoRepository**:
- Manages in-memory collection of Todo entities
- Operations: `add()`, `get_by_id()`, `get_all()`, `update()`, `delete()`, `mark_complete()`
- Generates sequential IDs starting from 1
- Returns None for not-found operations
- No persistence (in-memory only)

#### 2. Application Layer (`todo/service.py`)

**TodoService**:
- Wraps TodoRepository with business rules
- Validates input before operations
- Handles edge cases (duplicate IDs, invalid data)
- Returns operation results with clear status (success/failure) and messages
- All methods are synchronous and deterministic

**Operations**:
- `add_todo(description)`: Validate non-empty → repository.add() → return result
- `get_all_todos()`: repository.get_all() → return list
- `update_todo(id, description)`: Validate numeric ID and non-empty text → repository.update() → return result
- `delete_todo(id)`: Validate numeric ID → repository.delete() → return result
- `mark_complete(id)`: Validate numeric ID → repository.mark_complete() → return result

**Error Handling**:
- Empty descriptions → Return error result with message
- Non-existent ID → Return error result with message
- Invalid ID format → Return error result with message
- All errors return user-friendly messages, not exceptions

#### 3. Interface Layer (`todo/cli.py`)

**TodoCLI**:
- Command parsing: Parse user input into command + arguments
- Input validation: Check command format before invoking service
- Output formatting: Display todos with clear ID/status markers
- Help system: Show all commands with examples
- Error reporting: Convert service errors to user-friendly console messages

**Commands**:
- `add <description>` → Add new todo
- `list` → Display all todos
- `update <id> <description>` → Update todo text
- `delete <id>` → Remove todo
- `complete <id>` → Mark todo as complete
- `help` → Show command reference
- `exit` or `quit` → Exit application

**Display Format**:
```
1. [ ] Buy groceries
2. [X] Call mom
3. [ ] Write report
```
`[ ]` = pending, `[X] = completed

### Execution Flow

1. **User Input**: User types command in console
2. **CLI Parsing**: TodoCLI parses command string into components
3. **Input Validation**: CLI checks command syntax and argument types
4. **Service Invocation**: CLI calls appropriate TodoService method
5. **Business Logic**: TodoService validates data and invokes TodoRepository
6. **State Update**: TodoRepository updates in-memory collection
7. **Result Return**: Service returns success/failure with message
8. **Output Rendering**: CLI formats and displays result to user
9. **Loop**: Return to step 1 unless exit command

## Phase 0: Research Findings

**Decision**: Standard Python library only (no external dependencies)

**Rationale**:
- Phase I constitution requirement: "No external services"
- Simplicity principle: Avoid package management complexity for single-user console app
- Correctness principle: Standard library has well-tested, stable behavior
- Performance principle: Built-in data structures (list, dict) are optimal for in-memory operations

**Alternatives Considered**:
- Click/Typer: More features but introduces dependency and learning curve
- Rich/Terminal: Pretty output but adds external package requirement
- Dataclasses: Simplifies entity definition (USED - part of Python 3.7+ standard library)

**Decision**: Single-process synchronous execution

**Rationale**:
- Phase I constitution requirement: "Single-process, synchronous execution"
- Simplicity principle: No threading, async, or concurrent complexity needed
- Correctness principle: Synchronous execution is deterministic and easier to test
- Performance principle: Console apps are I/O bound; single process is sufficient for target scale (100+ tasks)

**Alternatives Considered**:
- Asyncio: Unnecessary for single-threaded console I/O
- Threading: No concurrent operations required; adds complexity
- Multiprocessing: Overkill for single-user in-memory app

## Phase 1: Design Artifacts

### Data Model ([data-model.md](data-model.md))

Todo entity with fields, validation, and repository pattern documented.

### API Contracts ([contracts/todo-operations.txt](contracts/todo-operations.txt))

Command-line interface contracts with input/output specifications.

### Quickstart ([quickstart.md](quickstart.md))

Step-by-step instructions for running and using the application.

## Non-Functional Requirements

### Performance
- Operation latency: <100ms for any single operation (add, list, update, delete, complete)
- List display: <200ms for 100 tasks
- Memory footprint: <10MB with 100 tasks in memory

### Reliability
- Deterministic behavior: Same input always produces same output
- Error recovery: All errors caught and handled gracefully; no uncaught exceptions
- Input validation: All user input validated before operations

### Security
- No code injection: All inputs treated as data, not code
- Input sanitization: Task descriptions escaped when displayed (if needed for console rendering)
- No secrets: No authentication, no credential storage (Phase I scope)

### Cost
- Zero operational cost: In-memory, local execution only
- No external services: No API calls, no database costs

## Risk Analysis and Mitigation

| Risk | Impact | Mitigation |
|-------|---------|------------|
| Edge cases in command parsing | User frustration | Comprehensive error messages with examples in help |
| Task ID confusion after deletions | User error | IDs remain stable after deletion; never renumbered |
| Very long task descriptions | Display issues | Truncate display at reasonable width (80 chars), store full text |
| Empty or whitespace-only input | Invalid state | Explicit validation before any operation |
| Unicode/special characters | Display corruption | Use standard Python string handling; test common encodings |

**Kill Switches**:
- Help command always available
- `exit` or `quit` terminates application cleanly
- Invalid commands never crash; always show error + help suggestion

## Evaluation and Validation

### Definition of Done

- ✅ All functional requirements implemented (FR-001 through FR-010)
- ✅ All acceptance scenarios pass for all 4 user stories
- ✅ Help command documents all operations
- ✅ Error messages are clear and actionable
- ✅ Application runs via `python main.py`
- ✅ Code structure matches plan (models, service, CLI separation)
- ✅ README included with usage instructions

### Output Validation

**Functional Validation**:
- Add todo → Verify task appears in list
- View todos → Verify all tasks displayed with correct status
- Update todo → Verify text changes correctly
- Delete todo → Verify task removed, other IDs stable
- Complete todo → Verify status changes from pending to completed
- Help → Verify all commands documented with examples

**Edge Case Validation**:
- Empty description → Error message
- Non-existent ID → Error message
- Invalid ID format (letters) → Error message
- Duplicate descriptions → Both stored with unique IDs
- Long descriptions (>1000 chars) → Accepted, handled correctly
- Unicode/special chars → Displayed correctly

**Performance Validation**:
- 100 tasks → List displays in <200ms
- Add operation → <100ms
- All operations → No memory leaks, constant memory growth

## Architecture Decision Records (ADR)

### ADR-001: Use Standard Python Library Only

**Status**: Accepted

**Context**: Need to build Phase I console todo app with simplicity and extensibility requirements.

**Decision**: Use only Python standard library (no external packages).

**Consequences**:
- **Positive**: Zero dependencies, simple setup, guaranteed availability, version stability
- **Negative**: Cannot use feature-rich CLI libraries (Click, Typer) or formatting libraries (Rich)
- **Mitigation**: Write clean, simple CLI code that can be enhanced in later phases if needed

### ADR-002: Three-Layer Architecture with Service Abstraction

**Status**: Accepted

**Context**: Must support Phase I console app while enabling future evolution to web and AI interfaces.

**Decision**: Separate domain, application, and interface layers with service layer providing business logic abstraction.

**Consequences**:
- **Positive**: Easy to test (mock service), easy to extend (web/AI call same service), clean separation of concerns
- **Negative**: Slightly more code than monolithic approach
- **Mitigation**: Simplicity maintained within each layer; no over-abstraction

### ADR-003: Stable Task IDs

**Status**: Accepted

**Context**: Need to handle task deletions while maintaining user reference stability.

**Decision**: Task IDs are assigned once and never renumbered, even after deletions.

**Consequences**:
- **Positive**: User references never break; predictable behavior
- **Negative**: IDs may not be contiguous (1, 2, 4 after deleting 3)
- **Mitigation**: Clear documentation; users reference by ID, not position

## Follow-up Actions

1. **ADR Creation**: Documented 3 ADRs above. No further ADRs needed unless implementation reveals significant decisions.
2. **Readme**: Create README.md in repository root with quickstart guide from quickstart.md.
3. **Testing**: Unit testing not in scope, but ensure manual testing covers all acceptance scenarios.

## Implementation Readiness

✅ **Phase 0 Complete**: Research resolved all technical unknowns
✅ **Phase 1 Complete**: Data model, contracts, quickstart documented
✅ **Constitution Validated**: All principles satisfied, no violations
✅ **Design Complete**: Architecture, layers, interfaces, error handling defined
✅ **Risks Identified**: Top 3 risks with mitigations documented
✅ **ADRs Created**: 3 architectural decisions documented

**Ready for**: `/sp.tasks` to generate actionable implementation tasks.
