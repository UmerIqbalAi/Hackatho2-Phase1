# Research Findings: Todo Application (Phase I)

**Feature**: In-Memory Python Console Todo Application
**Date**: 2026-01-03

## Research Topics

### Topic 1: Standard Python Library vs External CLI Frameworks

**Question**: Should Phase I use external CLI libraries (Click, Typer, argparse) or standard Python library only?

**Research Findings**:
- **Click**: Feature-rich, robust, but requires external dependency (`pip install click`)
- **Typer**: Modern, type-based CLI framework with automatic help generation, but external dependency
- **argparse**: Part of standard library, but verbose and complex for simple use cases
- **Standard library (`input()`, `print()`**: Minimal, zero dependencies, beginner-friendly

**Decision**: Standard Python library only

**Rationale**:
- Constitution requirement: "No external services" for Phase I
- Simplicity principle: Avoid package management complexity for single-user console app
- Correctness principle: Standard library has well-tested, stable behavior
- Performance principle: Built-in data structures are optimal for in-memory operations
- Beginner-readability: `input()` and `print()` are fundamental Python concepts
- Future extensibility: Can refactor to Click/Typer in later phases if needed

**Alternatives Considered**:
1. **Click**: Rich features (subcommands, options, validation), but adds dependency and learning curve
2. **Typer**: Type hints integration, automatic help, but external package
3. **argparse**: Built-in, but complex API and overkill for simple CLI

---

### Topic 2: Data Structures for In-Memory Storage

**Question**: What data structures should TodoRepository use for optimal in-memory operations?

**Research Findings**:
- **List with linear search**: Simple but O(n) lookup by ID
- **Dict (hash map)**: O(1) lookup by ID, Python built-in, memory-efficient
- **Dataclass with list**: Type-safe, clear structure, but still O(n) lookup
- **Custom class with dict**: Encapsulated, can combine benefits

**Decision**: Dict mapping `id` → `Todo` instance

**Rationale**:
- Performance: O(1) lookup by ID critical for operations like `get_by_id()`, `update()`, `delete()`, `mark_complete()`
- Simplicity: Built-in Python dict is beginner-friendly and well-understood
- Correctness: Deterministic behavior, no complex iteration logic
- Memory efficiency: Dict is optimized for hash-based lookups

**Implementation**:
```python
# Internal storage
self._todos: dict[int, Todo] = {}
self._next_id: int = 1

# Add operation
def add(self, description: str) -> Todo:
    todo = Todo(id=self._next_id, description=description)
    self._todos[self._next_id] = todo
    self._next_id += 1
    return todo

# Get by ID - O(1) lookup
def get_by_id(self, id: int) -> Optional[Todo]:
    return self._todos.get(id)
```

**Alternatives Considered**:
1. **List with linear search**: Simpler but O(n) lookup unacceptable for 100+ tasks
2. **OrderedDict**: Preserves insertion order, but dict already maintains insertion order in Python 3.7+

---

### Topic 3: Dataclass vs Plain Class for Todo Entity

**Question**: Should Todo entity use dataclass or plain Python class?

**Research Findings**:
- **Dataclass** (Python 3.7+): Automatic `__init__`, `__eq__`, `__repr__`, type hints, concise
- **Plain class**: Full control, familiar to all Python developers, verbose but explicit
- **Namedtuple**: Immutable (can't update description), lightweight

**Decision**: Dataclass for Todo entity

**Rationale**:
- Python 3.13 requirement: Dataclass is standard library (Python 3.7+)
- Simplicity: Reduces boilerplate code (no manual `__init__`, `__repr__`)
- Correctness: Automatic equality comparison helps testing
- Type safety: Type hints are part of dataclass definition
- Extensibility: Can add methods to dataclass if needed

**Implementation**:
```python
from dataclasses import dataclass

@dataclass
class Todo:
    id: int
    description: str
    completed: bool = False  # Default value

    def __post_init__(self):
        """Validate after initialization."""
        if not self.description or self.description.isspace():
            raise ValueError("Description cannot be empty")
```

**Alternatives Considered**:
1. **Plain class**: More verbose, no automatic equality/repr, but more familiar to beginners
2. **Namedtuple**: Immutable (can't update todo), so rejected

---

### Topic 4: Error Handling Strategy

**Question**: Should application use exceptions or return result objects for error handling?

**Research Findings**:
- **Exceptions**: Pythonic, explicit error handling with try/except, but can propagate if uncaught
- **Result objects**: Explicit, no uncaught exceptions, but verbose for simple CLI app
- **String returns**: Simple but no structured information, ambiguous (empty string vs error?)
- **Boolean + message**: Return success/failure with message, simple but limited

**Decision**: Mixed approach: Validation exceptions in domain layer, caught and converted to user messages in CLI layer

**Rationale**:
- **Domain layer**: Use exceptions for validation (clear, Pythonic, cannot be ignored)
- **Service layer**: Catch domain exceptions and convert to structured results
- **CLI layer**: Never crashes; always catches and displays user-friendly messages
- Correctness: Ensures validation cannot be bypassed or ignored
- Simplicity: Keeps service layer clean without complex result objects

**Implementation**:
```python
# Domain layer - Todo entity
@dataclass
class Todo:
    def __post_init__(self):
        if not self.description or self.description.isspace():
            raise ValueError("Description cannot be empty")

# Service layer - TodoService
def add_todo(self, description: str) -> tuple[bool, str]:
    try:
        todo = self.repository.add(description)
        return (True, f"Added: {todo.description}")
    except ValueError as e:
        return (False, str(e))

# CLI layer - TodoCLI
def _handle_add(self, args):
    if not args or not args[0]:
        print("✗ Error: Description cannot be empty")
        return

    success, message = self.service.add_todo(args[0])
    if success:
        print(f"✓ {message}")
    else:
        print(f"✗ Error: {message}")
```

**Alternatives Considered**:
1. **Result objects everywhere**: More structured, but overkill for simple CLI
2. **String returns only**: No way to distinguish success from error without parsing

---

### Topic 5: Console Display Format

**Question**: How should tasks be displayed for optimal readability?

**Research Findings**:
- **Plain text with markers**: `[ ]` and `[X]` are universally understood (checkbox metaphor)
- **Colors/ANSI codes**: Visual but can break in some terminals, adds complexity
- **Unicode checkboxes**: ☐ / ☑ are clear but may have encoding issues
- **Table format**: Aligned columns, clear but complex to implement without external library

**Decision**: Plain text with ASCII checkbox markers `[ ]` and `[X]`

**Rationale**:
- Simplicity principle: No external libraries, no ANSI code complexity
- Cross-platform compatibility: Works in all terminals, no encoding issues
- Universally understood: ASCII checkboxes are clear metaphor for completion status
- Beginner-readability: Simple string formatting
- Constitution compliance: Phase I "No external services" constraint

**Display Format**:
```
<ID>. [<status>] <description>
```

**Examples**:
```
1. [ ] Buy groceries
2. [X] Call mom
3. [ ] Write report
```

**Status Summary Line**:
```
Total: <count> tasks (<completed> completed, <pending> pending)
```

**Alternatives Considered**:
1. **ANSI colors**: More visual but requires colorama/termcolor for Windows compatibility
2. **Unicode checkboxes**: ☐ / ☑ are prettier but encoding issues possible
3. **Rich library formatting**: Beautiful tables but external dependency rejected

---

### Topic 6: Command Parsing Strategy

**Question**: How should CLI parse user input into commands and arguments?

**Research Findings**:
- **`input().split()`**: Simple, handles basic space-separated commands, breaks on quoted strings
- **`shlex.split()`**: Handles quoted strings properly, part of standard library
- **Click/Typer parsing**: Full-featured but external dependency
- **Manual parsing**: Full control, can handle edge cases, but verbose

**Decision**: Simple `split()` with special handling for quoted strings

**Rationale**:
- Simplicity: `split()` covers 95% of use cases for simple commands
- Correctness: Add shlex for quoted strings (e.g., `add "call mom"`)
- Beginner-readability: Easy to understand parsing logic
- Edge case handling: Simple logic for missing/extra arguments

**Implementation**:
```python
import shlex

def parse_command(user_input: str) -> tuple[str, list[str]]:
    """Parse user input into command and arguments."""
    # Strip whitespace
    user_input = user_input.strip()
    if not user_input:
        return ("", [])

    # Handle quoted strings properly
    try:
        parts = shlex.split(user_input)
    except ValueError:
        # Handle unmatched quotes
        return ("invalid", [])

    command = parts[0].lower() if parts else ""
    args = parts[1:]
    return (command, args)
```

**Alternatives Considered**:
1. **Click/Typer**: Full-featured but external dependency
2. **shlex only**: More robust but overkill for simple cases

---

### Topic 7: Application Entry Point Design

**Question**: How should `main.py` structure the application lifecycle?

**Research Findings**:
- **Function-based**: `def main():` with if __name__ == "__main__" guard, standard Python practice
- **Class-based**: Encapsulated state in class, can be extended
- **Script-style**: Top-level code without function, but harder to test

**Decision**: Function-based with TodoCLI class instantiation

**Rationale**:
- **Correctness**: Standard Python entry point pattern, easy to test
- **Simplicity**: Clear separation between entry point and CLI logic
- **Testability**: Can import `main()` and test CLI behavior
- **Extensibility**: TodoCLI class encapsulates state for future enhancement

**Implementation**:
```python
def main():
    """Application entry point."""
    cli = TodoCLI()
    cli.run()

if __name__ == "__main__":
    main()
```

**Alternatives Considered**:
1. **Script-style**: Not testable, not extensible
2. **Class-based entry**: Overkill for simple CLI app

---

## Summary of Decisions

| Topic | Decision | Key Rationale |
|-------|----------|----------------|
| CLI Framework | Standard library only | No dependencies, simple, constitution-compliant |
| Data Structure | Dict mapping | O(1) lookup, simple, memory-efficient |
| Entity Definition | Dataclass | Concise, type-safe, standard library (3.7+) |
| Error Handling | Exceptions in domain, results in service, caught in CLI | Explicit validation, never crashes |
| Display Format | ASCII checkbox markers `[ ]`/`[X]` | Cross-platform, universally understood, simple |
| Command Parsing | `split()` with shlex for quotes | Simple, handles quoted strings |
| Entry Point | Function-based with CLI class | Testable, standard Python pattern, extensible |

## Architecture Justification

All decisions align with Phase I constitution principles:

1. **Correctness First**: Deterministic behavior, explicit validation, no ambiguous states
2. **Simplicity Before Scale**: No premature abstractions, only what's needed
3. **Separation of Concerns**: Clear layers (domain → service → CLI)
4. **Reproducibility**: Zero dependencies, single-command execution, standard library
5. **Incremental Evolution**: Clean architecture supports future web/AI layers

## Technology Rationale Summary

**Why Standard Python Library Only?**
- Zero dependencies = no version conflicts, no installation issues
- Consistent behavior across Python 3.7+ installations
- Beginner-readability: Uses fundamental Python concepts
- Performance: Built-in data structures are optimized

**Why Dataclass for Todo?**
- Reduced boilerplate (no manual `__init__`, `__repr__`)
- Type hints built-in (supports static analysis tools)
- Automatic equality (helps testing)
- Standard library (Python 3.7+, we have 3.13)

**Why Dict for TodoRepository?**
- O(1) lookup by ID (critical for update/delete/complete operations)
- Simple API (get, set, del operations)
- Memory-efficient hash table implementation
- Maintains insertion order (Python 3.7+)

**Why Exception-Based Validation?**
- Explicit: Cannot ignore validation errors
- Pythonic: Standard error handling pattern
- Clean separation: Domain validates, service catches, CLI displays

**Why ASCII Display Format?**
- Universal: Works in all terminals, no encoding issues
- Simple: No ANSI code complexity, no external libraries
- Clear: `[ ]`/`[X]` metaphor universally understood

## Alternatives Rejected

| Alternative | Rejected Because | Considered For |
|-------------|------------------|----------------|
| Click/Typer CLI | External dependency, overkill | Phase II (web app may use FastAPI) |
| List for storage | O(n) lookup unacceptable | N/A |
| Plain class entity | Verbose, boilerplate | N/A |
| String-only error handling | Ambiguous, no structure | N/A |
| ANSI/Unicode display | Complexity, encoding issues | Phase II (web UI) |
| shlex-only parsing | Overkill for simple cases | N/A |

## Future Considerations

### Phase II: Full-Stack Web Application
- Replace CLI with REST API (FastAPI)
- Replace dict with database (SQLModel + Neon DB)
- Dataclass maps cleanly to database model
- Exceptions can use FastAPI HTTPException handling

### Phase III: AI-Powered Chatbot
- Service layer remains stable (business rules unchanged)
- CLI replaced with AI interface (natural language parsing)
- TodoRepository may need query/search operations
- Validation exceptions become helpful AI error messages

### Phase IV/V: Cloud Deployment
- Service layer scales to microservice
- Dict replaced with database
- Dataclass evolves with additional fields (timestamps, user_id)
- Exception handling adapts to distributed system errors

---

**Research Complete**: All technical decisions made and documented.
**Next Step**: Proceed to Phase 1 design artifacts (data model, contracts, quickstart).
