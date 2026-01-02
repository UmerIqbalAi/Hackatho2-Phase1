"""
Todo Domain Layer

Phase I: In-Memory Python Console Todo Application
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class Todo:
    """Represents a single todo item.

    Attributes:
        id (int): Unique identifier (immutable)
        description (str): Task text description (mutable)
        completed (bool): Completion status (mutable)
    """
    id: int
    description: str
    completed: bool = False

    def __post_init__(self):
        """Validate todo after initialization."""
        if not self.description or self.description.isspace():
            raise ValueError("Description cannot be empty")


class TodoRepository:
    """Manages in-memory collection of Todo entities.

    Provides CRUD operations with sequential ID generation.
    No persistence - all data lost when application exits.
    """

    def __init__(self):
        """Initialize repository with empty in-memory storage."""
        self._todos: dict[int, Todo] = {}
        self._next_id: int = 1

    def add(self, description: str) -> Todo:
        """Add a new todo item.

        Args:
            description: Task description (validated non-empty)

        Returns:
            Created Todo instance with generated ID

        Raises:
            ValueError: If description is empty or whitespace
        """
        todo = Todo(id=self._next_id, description=description)
        self._todos[self._next_id] = todo
        self._next_id += 1
        return todo

    def get_by_id(self, id: int) -> Optional[Todo]:
        """Get a todo by its unique identifier.

        Args:
            id: Task ID to look up

        Returns:
            Todo instance if found, None otherwise
        """
        return self._todos.get(id)

    def get_all(self) -> list[Todo]:
        """Get all todos sorted by ID.

        Returns:
            List of all Todo instances in ascending ID order
        """
        return sorted(self._todos.values(), key=lambda t: t.id)

    def update(self, id: int, description: str) -> Optional[Todo]:
        """Update a todo's description.

        Args:
            id: Task ID to update
            description: New description (validated non-empty)

        Returns:
            Updated Todo instance if found, None otherwise

        Raises:
            ValueError: If description is empty or whitespace
        """
        todo = self.get_by_id(id)
        if todo:
            todo.description = description
        return todo

    def delete(self, id: int) -> Optional[Todo]:
        """Delete a todo by ID.

        Args:
            id: Task ID to delete

        Returns:
            Deleted Todo instance if found, None otherwise

        Note:
            ID counter is NOT adjusted - task IDs remain stable
        """
        return self._todos.pop(id, None)

    def mark_complete(self, id: int) -> Optional[Todo]:
        """Mark a todo as completed.

        Args:
            id: Task ID to mark complete

        Returns:
            Updated Todo instance if found, None otherwise

        Note:
            Idempotent - calling on already-completed todo is safe
        """
        todo = self.get_by_id(id)
        if todo:
            todo.completed = True
        return todo
