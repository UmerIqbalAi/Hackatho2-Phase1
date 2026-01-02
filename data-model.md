# Data Model: Todo Application

**Feature**: In-Memory Python Console Todo Application (Phase I)
**Date**: 2026-01-03

## Todo Entity

### Fields

| Field | Type | Mutability | Validation |
|-------|------|-------------|-------------|
| `id` | `int` | Immutable (assigned on creation) | Auto-generated, sequential, starts at 1 |
| `description` | `str` | Mutable (updatable) | Must not be empty or whitespace-only |
| `completed` | `bool` | Mutable (updatable) | Default `False` on creation |

### Validation Rules

1. **Description Validation**
   - Cannot be empty string (`""`)
   - Cannot be whitespace-only (`"   "`, `"\t"`, `"\n"`)
   - Maximum length: 1000 characters (configurable in future phases)
   - Must be valid UTF-8 string (Unicode supported)

2. **ID Validation**
   - Must be positive integer (>= 1)
   - Must be unique across all Todo instances
   - Never reused after deletion (stable IDs)

3. **Completed Status**
   - Boolean value: `True` (completed) or `False` (pending)
   - Default to `False` when Todo is created
   - Can be toggled from pending to completed (one-way operation)

### State Transitions

```
Created → (add operation)
  ↓
Pending (completed=False)
  ↓
Completed (completed=True)  ← (mark_complete operation)
```

**Notes**:
- Once completed, status can remain completed (idempotent operation)
- Deleting a Todo removes it entirely; cannot be restored
- ID is assigned once and never changes

## TodoRepository

### Responsibility

Manages in-memory collection of Todo entities with CRUD operations. Provides sequential ID generation.

### Data Structure

- Internal storage: Python `dict` mapping `id` → `Todo` instance
- ID counter: `int` incremented on each new Todo creation
- Thread safety: Not required (Phase I: single-process, synchronous)

### Operations

#### `add(description: str) -> Todo`

**Input**: Task description string

**Validation**:
- Description not empty or whitespace-only

**Behavior**:
- Increment internal ID counter
- Create new Todo instance with generated `id`
- Add to internal dictionary
- Return created Todo instance

**Error Cases**: None (validation catches invalid input before call)

---

#### `get_by_id(id: int) -> Optional[Todo]`

**Input**: Task ID

**Validation**: None (handled by caller - TodoService)

**Behavior**:
- Lookup Todo in internal dictionary by `id`
- Return Todo if found
- Return `None` if not found

**Error Cases**: Returns `None` for non-existent ID

---

#### `get_all() -> List[Todo]`

**Input**: None

**Validation**: None

**Behavior**:
- Return all Todo instances from internal dictionary
- Sorted by `id` in ascending order
- Returns empty list `[]` if no todos exist

**Error Cases**: None

---

#### `update(id: int, description: str) -> Optional[Todo]`

**Input**: Task ID and new description

**Validation**:
- `id` is positive integer
- `description` not empty or whitespace-only

**Behavior**:
- Lookup Todo by `id`
- If found: update `description` field
- Return updated Todo if found
- Return `None` if not found

**Error Cases**: Returns `None` for non-existent ID

---

#### `delete(id: int) -> Optional[Todo]`

**Input**: Task ID

**Validation**:
- `id` is positive integer

**Behavior**:
- Lookup Todo by `id`
- If found: remove from internal dictionary
- Return deleted Todo if found
- Return `None` if not found
- ID counter **not** adjusted (IDs remain stable)

**Error Cases**: Returns `None` for non-existent ID

---

#### `mark_complete(id: int) -> Optional[Todo]`

**Input**: Task ID

**Validation**:
- `id` is positive integer

**Behavior**:
- Lookup Todo by `id`
- If found: set `completed` to `True`
- Return updated Todo if found
- Return `None` if not found
- Idempotent: calling on already-completed Todo returns same result

**Error Cases**: Returns `None` for non-existent ID

---

### Invariants

1. **ID Uniqueness**: All Todo instances have unique `id` values
2. **ID Sequentiality**: IDs are assigned sequentially without gaps in generation (but gaps can exist after deletions)
3. **Description Validity**: No Todo in repository has empty or whitespace-only description
4. **Persistence**: No persistence - all data lost when application exits

## Relationships

**Todo entities have no relationships** - this is Phase I scope. Future phases may add:
- Categories or tags (Phase II+)
- Priorities (Phase II+)
- Due dates (Phase II+)
- User associations (Phase II+)

## Schema Evolution (Future Phases)

### Phase II: Full-Stack Web Application

**Database Schema**:
```sql
CREATE TABLE todos (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  description TEXT NOT NULL CHECK (description <> ''),
  completed BOOLEAN NOT NULL DEFAULT FALSE,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

**Migration Strategy**:
- In-memory `Todo` fields map 1:1 to database columns
- Add `created_at` timestamp (not in Phase I)
- Maintain stable IDs (Phase I behavior preserved)

### Phase III: AI-Powered Todo Chatbot

**Schema Additions**:
- `natural_language_input`: Store original user query (for analytics)
- `ai_confidence`: AI confidence score for classification

**Migration Strategy**:
- Add nullable columns to existing schema
- Backward compatible with Phase I core fields

### Phase IV/V: Cloud Deployment

**Schema Additions**:
- `user_id`: Foreign key to users table
- `tenant_id`: Multi-tenancy support
- `version`: Optimistic locking for concurrent updates

**Migration Strategy**:
- Add indexes for multi-user queries
- Phase I single-user model remains as special case
