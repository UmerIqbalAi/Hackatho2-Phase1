"""
Todo Application - Entry Point

Phase I: In-Memory Python Console Todo Application

Usage:
    python main.py
"""

from todo.cli import TodoCLI


def main():
    """Main application entry point."""
    cli = TodoCLI()
    cli.run()


if __name__ == "__main__":
    main()
