"""
Todo Application Layer

Phase I: In-Memory Python Console Todo Application
"""

from typing import Tuple
from .models import Todo, TodoRepository


class TodoService:
    """Business logic layer wrapping TodoRepository.

    Validates input, handles edge cases, and returns
    structured operation results with clear status and messages.
    """

    def __init__(self):
        """Initialize service with new repository."""
        self.repository = TodoRepository()

    def add_todo(self, description: str) -> Tuple[bool, str]:
        """Add a new todo.

        Args:
            description: Task description

        Returns:
            Tuple of (success: bool, message: str)
        """
        try:
            todo = self.repository.add(description)
            return (True, f"Added: {todo.description}")
        except ValueError as e:
            return (False, str(e))

    def get_all_todos(self) -> list[Todo]:
        """Get all todos.

        Returns:
            List of all Todo instances sorted by ID
        """
        return self.repository.get_all()

    def update_todo(self, id: int, description: str) -> Tuple[bool, str]:
        """Update a todo's description.

        Args:
            id: Task ID
            description: New description

        Returns:
            Tuple of (success: bool, message: str)
        """
        try:
            todo = self.repository.update(id, description)
            if todo:
                return (True, f"Updated task #{id}: {description}")
            return (False, f"Task #{id} not found")
        except ValueError as e:
            return (False, str(e))

    def delete_todo(self, id: int) -> Tuple[bool, str]:
        """Delete a todo.

        Args:
            id: Task ID

        Returns:
            Tuple of (success: bool, message: str)
        """
        todo = self.repository.delete(id)
        if todo:
            return (True, f"Deleted task #{id}: {todo.description}")
        return (False, f"Task #{id} not found")

    def mark_complete(self, id: int) -> Tuple[bool, str]:
        """Mark a todo as completed.

        Args:
            id: Task ID

        Returns:
            Tuple of (success: bool, message: str)
        """
        todo = self.repository.mark_complete(id)
        if todo:
            return (True, f"Completed task #{id}: {todo.description}")
        return (False, f"Task #{id} not found")
