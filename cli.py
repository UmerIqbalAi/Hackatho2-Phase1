"""
Todo Interface Layer

Phase I: In-Memory Python Console Todo Application
"""

import shlex
from typing import Tuple
from .service import TodoService
from .models import Todo


class TodoCLI:
    """Command-line interface for Todo application.

    Parses user commands, validates input, calls service,
    and formats output for display.
    """

    def __init__(self):
        """Initialize CLI with new TodoService instance."""
        self.service = TodoService()

    def run(self):
        """Main application loop.

        Continually prompts user for commands, parses them,
        executes appropriate service methods, and displays results
        until user enters exit command.
        """
        # Display application banner and initial help
        self._show_banner()

        while True:
            # Prompt for user input
            user_input = input("> ").strip()

            # Skip empty input
            if not user_input:
                continue

            # Parse command and arguments
            command, args = self._parse_command(user_input)

            # Handle command
            if not command:
                self._display_error("Unknown command")
                self._show_help_prompt()
                continue

            # Execute command
            if command == "add":
                self._handle_add(args)
            elif command == "list":
                self._handle_list()
            elif command == "update":
                self._handle_update(args)
            elif command == "delete":
                self._handle_delete(args)
            elif command == "complete":
                self._handle_complete(args)
            elif command == "help":
                self._handle_help()
            elif command in ["exit", "quit"]:
                self._handle_exit()
                break
            else:
                self._display_error("Unknown command")
                self._show_help_prompt()

    def _parse_command(self, user_input: str) -> Tuple[str, list]:
        """Parse user input into command and arguments.

        Uses shlex for handling quoted strings properly.

        Args:
            user_input: Raw user input string

        Returns:
            Tuple of (command: str, args: list[str])
        """
        # Handle quoted strings properly
        try:
            parts = shlex.split(user_input)
        except ValueError:
            # Handle unmatched quotes
            return ("", [])

        if not parts:
            return ("", [])

        command = parts[0].lower()
        args = parts[1:]
        return (command, args)

    def _handle_add(self, args: list) -> None:
        """Handle 'add' command.

        Args:
            args: List of arguments after command

        Validation:
            - Description provided and not empty
        """
        if not args or not args[0]:
            self._display_error("Description cannot be empty")
            self._show_example("add Buy groceries")
            return

        description = args[0]
        success, message = self.service.add_todo(description)

        if success:
            print(f"✓ {message}")
        else:
            self._display_error(message)

    def _handle_list(self) -> None:
        """Handle 'list' command.

        Displays all todos with ID, status marker, and description.
        Shows summary line with total, completed, and pending counts.
        """
        todos = self.service.get_all_todos()

        if not todos:
            print("No tasks. Use 'add <description>' to create one.")
            return

        # Display each todo
        for todo in todos:
            status_marker = "[X]" if todo.completed else "[ ]"
            # Truncate long descriptions for display (80 chars max)
            display_desc = todo.description[:77] + "..." if len(todo.description) > 80 else todo.description
            print(f"{todo.id}. {status_marker} {display_desc}")

        # Display summary line
        completed_count = sum(1 for todo in todos if todo.completed)
        pending_count = len(todos) - completed_count
        print(f"\nTotal: {len(todos)} tasks ({completed_count} completed, {pending_count} pending)")

    def _handle_update(self, args: list) -> None:
        """Handle 'update' command.

        Args:
            args: [id, description] - task ID and new description

        Validation:
            - ID provided and numeric
            - Description provided and not empty
        """
        if len(args) < 2:
            self._display_error("Invalid task ID: must be a number")
            self._show_example("update 1 Buy groceries and milk")
            return

        # Parse task ID
        try:
            task_id = int(args[0])
        except ValueError:
            self._display_error("Invalid task ID: must be a number")
            self._show_example("update 1 Buy groceries and milk")
            return

        # Validate description not empty
        if not args[1] or not args[1].strip():
            self._display_error("Description cannot be empty")
            self._show_example("update 1 Buy groceries and milk")
            return

        new_description = args[1].strip()
        success, message = self.service.update_todo(task_id, new_description)

        if success:
            print(f"✓ {message}")
        else:
            self._display_error(message)

    def _handle_delete(self, args: list) -> None:
        """Handle 'delete' command.

        Args:
            args: [id] - task ID to delete

        Validation:
            - ID provided and numeric
        """
        if not args:
            self._display_error("Invalid task ID: must be a number")
            self._show_example("delete 2")
            return

        # Parse task ID
        try:
            task_id = int(args[0])
        except ValueError:
            self._display_error("Invalid task ID: must be a number")
            self._show_example("delete 2")
            return

        success, message = self.service.delete_todo(task_id)

        if success:
            print(f"✓ {message}")
        else:
            self._display_error(message)

    def _handle_complete(self, args: list) -> None:
        """Handle 'complete' command.

        Args:
            args: [id] - task ID to mark complete

        Validation:
            - ID provided and numeric
        """
        if not args:
            self._display_error("Invalid task ID: must be a number")
            self._show_example("complete 1")
            return

        # Parse task ID
        try:
            task_id = int(args[0])
        except ValueError:
            self._display_error("Invalid task ID: must be a number")
            self._show_example("complete 1")
            return

        success, message = self.service.mark_complete(task_id)

        if success:
            print(f"✓ {message}")
        else:
            self._display_error(message)

    def _handle_help(self) -> None:
        """Handle 'help' command.

        Displays all available commands with descriptions and examples.
        """
        self._show_help_content()

    def _handle_exit(self) -> None:
        """Handle 'exit' or 'quit' command.

        Terminates application with goodbye message.
        No data is saved (in-memory only).
        """
        print("\nGoodbye!")

    def _display_error(self, message: str) -> None:
        """Display error message with prefix.

        Args:
            message: Error message to display
        """
        print(f"✗ Error: {message}")
        self._show_help_prompt()

    def _show_help_prompt(self) -> None:
        """Show help suggestion after error."""
        print("Type 'help' for available commands.")

    def _show_example(self, example: str) -> None:
        """Show example usage for a command.

        Args:
            example: Example command string
        """
        print(f"\nExample: {example}")

    def _show_banner(self) -> None:
        """Display application start banner."""
        print("\nTodo Application (Phase I)")
        print("Type 'help' for available commands.\n")

    def _show_help_prompt(self) -> None:
        """Show help suggestion after error."""
        print("Type 'help' for available commands.")

    def _show_help_content(self) -> None:
        """Display comprehensive help information."""
        help_text = """
Available Commands:
  add <description>     Create a new todo
                         Example: add Buy groceries

  list                    Display all todos
                         Example: list

  update <id> <desc>     Update a todo's description
                         Example: update 1 Buy groceries and milk

  delete <id>             Remove a todo
                         Example: delete 2

  complete <id>           Mark a todo as completed
                         Example: complete 1

  help                    Show this help message
                         Example: help

  exit or quit           Exit application
                         Example: exit

Type a command to get started.
"""
        print(help_text)
