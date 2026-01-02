# Quickstart: Todo Application (Phase I)

**Feature**: In-Memory Python Console Todo Application
**Phase**: I (Console Application)
**Date**: 2026-01-03

## Prerequisites

- Python 3.13 or later installed
- Basic command-line terminal knowledge
- No external dependencies required

## Installation

### 1. Navigate to Project Directory

```bash
cd /path/to/todo_python
```

### 2. Verify Python Version

```bash
python --version
# Expected output: Python 3.13.x
```

### 3. (Optional) Create Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

**Note**: Virtual environment is optional since Phase I uses only standard Python library.

## Running the Application

### Start Application

```bash
python main.py
```

You should see:

```
Todo Application (Phase I)
Type 'help' for available commands.
> _
```

The `>` prompt indicates the application is waiting for your command.

---

## Basic Usage

### Example Workflow

This is a typical session using all core features:

```bash
# Start the application
python main.py

# Add your first task
> add Buy groceries
✓ Added: Buy groceries

# Add another task
> add Call mom
✓ Added: Call mom

# View all tasks
> list
1. [ ] Buy groceries
2. [ ] Call mom

Total: 2 tasks (0 completed, 2 pending)

# Complete a task
> complete 1
✓ Completed task #1: Buy groceries

# View updated list
> list
1. [X] Buy groceries
2. [ ] Call mom

Total: 2 tasks (1 completed, 1 pending)

# Update a task description
> update 2 Call mom about weekend plans
✓ Updated task #2: Call mom about weekend plans

# Add another task
> add Write project report
✓ Added: Write project report

# View all tasks
> list
1. [X] Buy groceries
2. [ ] Call mom about weekend plans
3. [ ] Write project report

Total: 3 tasks (1 completed, 2 pending)

# Delete a task
> delete 1
✓ Deleted task #1: Buy groceries

# View final list
> list
2. [ ] Call mom about weekend plans
3. [ ] Write project report

Total: 2 tasks (0 completed, 2 pending)

# Exit the application
> exit
Goodbye!
```

---

## Command Reference

### Add a Task

Create a new todo item.

```bash
add <description>
```

**Examples**:
```bash
> add Buy groceries
> add Submit expense report by Friday
> add Schedule dentist appointment
```

---

### View All Tasks

Display your complete task list.

```bash
list
```

**Output**:
```bash
> list
1. [X] Buy groceries
2. [ ] Call mom
3. [ ] Write report

Total: 3 tasks (1 completed, 2 pending)
```

**Legend**:
- `[ ]` = Pending task
- `[X]` = Completed task

---

### Update a Task

Change the description of an existing task.

```bash
update <id> <new_description>
```

**Examples**:
```bash
> update 2 Buy groceries and milk
> update 3 Finish documentation for Phase I
```

**Note**: You can find task IDs using the `list` command.

---

### Delete a Task

Remove a task permanently.

```bash
delete <id>
```

**Examples**:
```bash
> delete 2
> delete 5
```

**Note**: Deleting a task cannot be undone. Task IDs are never renumbered.

---

### Complete a Task

Mark a task as completed.

```bash
complete <id>
```

**Examples**:
```bash
> complete 1
> complete 3
```

**Note**: Completed tasks show `[X]` in the task list. You can mark a task as complete multiple times (idempotent).

---

### Get Help

Display all available commands with examples.

```bash
help
```

**Output**:
```bash
> help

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

  exit or quit           Exit the application
                         Example: exit

Type a command to get started.
```

---

### Exit the Application

Terminate the application.

```bash
exit
# or
quit
```

**Output**:
```bash
> exit
Goodbye!
```

**Note**: All tasks are in-memory only. Exiting the application loses all data (Phase I limitation).

---

## Common Scenarios

### Scenario 1: Creating Your First Tasks

```bash
python main.py

> add Wake up at 7am
✓ Added: Wake up at 7am

> add Make coffee
✓ Added: Make coffee

> add Review daily goals
✓ Added: Review daily goals

> list
1. [ ] Wake up at 7am
2. [ ] Make coffee
3. [ ] Review daily goals

Total: 3 tasks (0 completed, 3 pending)
```

---

### Scenario 2: Managing a Daily To-Do List

```bash
# Start day with tasks
> add Morning standup meeting
✓ Added: Morning standup meeting

> add Code review PR #42
✓ Added: Code review PR #42

> add Deploy to staging
✓ Added: Deploy to staging

# Work through tasks
> list
1. [ ] Morning standup meeting
2. [ ] Code review PR #42
3. [ ] Deploy to staging

> complete 1
✓ Completed task #1: Morning standup meeting

> complete 2
✓ Completed task #2: Code review PR #42

# Check progress
> list
1. [X] Morning standup meeting
2. [X] Code review PR #42
3. [ ] Deploy to staging

Total: 3 tasks (2 completed, 1 pending)

# Finish last task
> complete 3
✓ Completed task #3: Deploy to staging

> list
1. [X] Morning standup meeting
2. [X] Code review PR #42
3. [X] Deploy to staging

Total: 3 tasks (3 completed, 0 pending)

> exit
Goodbye!
```

---

### Scenario 3: Correcting Mistakes

```bash
# Add tasks
> add Call dentist
✓ Added: Call dentist

> add Buy birthday gift
✓ Added: Buy birthday gift

> add Schedule car maintenance
✓ Added: Schedule car maintenance

# Oops - wrong gift
> list
1. [ ] Call dentist
2. [ ] Buy birthday gift
3. [ ] Schedule car maintenance

> update 2 Buy anniversary gift
✓ Updated task #2: Buy anniversary gift

# Wrong task ID
> update 5 Buy flowers
✗ Error: Task #5 not found

# Try again with correct ID
> list
1. [ ] Call dentist
2. [ ] Buy anniversary gift
3. [ ] Schedule car maintenance

> update 2 Buy anniversary card instead of gift
✓ Updated task #2: Buy anniversary card instead of gift
```

---

## Troubleshooting

### Error: "Invalid task ID: must be a number"

**Cause**: You provided letters instead of a number for the task ID.

**Example**:
```bash
> update one Buy groceries
✗ Error: Invalid task ID: must be a number

Example: update 1 Buy groceries
```

**Solution**: Use numeric IDs (1, 2, 3, ...) as shown in the `list` output.

---

### Error: "Task #<id> not found"

**Cause**: You referenced a task ID that doesn't exist.

**Example**:
```bash
> delete 10
✗ Error: Task #10 not found
```

**Solution**:
1. Type `list` to see all valid task IDs
2. Use a valid ID from the list

---

### Error: "Description cannot be empty"

**Cause**: You tried to add or update a task without providing text.

**Example**:
```bash
> add
✗ Error: Description cannot be empty

Example: add Buy groceries

> update 1
✗ Error: Description cannot be empty

Example: update 1 Buy groceries and milk
```

**Solution**: Provide a text description after the command.

---

### Error: "Unknown command: <command>"

**Cause**: You entered an invalid command.

**Example**:
```bash
> create Buy groceries
✗ Error: Unknown command: create

Type 'help' for available commands.
```

**Solution**:
1. Type `help` to see all available commands
2. Use one of the valid commands

---

## Tips and Best Practices

### 1. Keep Task IDs Visible

Always run `list` before updating, completing, or deleting tasks to ensure you have the correct ID.

```bash
> list
1. [ ] Task A
2. [ ] Task B
3. [ ] Task C

> complete 2  # You know task #2 is "Task B"
```

---

### 2. Use Clear, Actionable Descriptions

Describe tasks as specific actions you can complete.

**Good examples**:
```bash
add Call mom about weekend plans
add Review pull request #42
add Submit expense report to finance
```

**Vague examples**:
```bash
add Mom
add PR
add Report
```

---

### 3. Handle Non-Contiguous IDs

After deleting tasks, IDs will have gaps. This is expected behavior.

```bash
> list
1. [ ] Task A
2. [ ] Task B
3. [ ] Task C

> delete 2
✓ Deleted task #2: Task B

> list
1. [ ] Task A
3. [ ] Task C  ← Note gap where task #2 was deleted
```

**Tip**: Always reference the actual ID shown in the `list` output, not the position.

---

### 4. Use Descriptive Language in Tasks

Since Phase I doesn't support priorities or due dates, use language to indicate urgency.

```bash
add URGENT: Submit budget report by EOD
add ASAP: Respond to client email
add Today: Schedule dentist appointment
```

---

### 5. Plan for Data Loss

Phase I stores all tasks in-memory. When you exit the application, all tasks are lost.

**Strategies**:
- Use the application for short-term, temporary task lists
- Take screenshots of important task lists before exiting
- Copy task descriptions to another tool (notepad, document editor) before exiting
- Consider this limitation when choosing Phase I for your use case

**Future phases** will add persistence (database storage).

---

## Limitations (Phase I)

### In-Memory Only
- No data persistence
- Tasks lost when application exits
- No save/load functionality

### No Advanced Features
- No task priorities
- No due dates
- No categories or tags
- No search or filtering
- No sorting options
- No undo/redo
- No task history

### Single User
- No user accounts
- No authentication
- No multi-user support

### Basic CLI
- No command history
- No tab completion
- No command aliases
- No keyboard shortcuts

---

## Next Steps

After mastering Phase I, you can look forward to:

### Phase II: Full-Stack Web Application
- Persistent storage (database)
- Web-based UI
- RESTful API
- Multi-user support

### Phase III: AI-Powered Chatbot
- Natural language task creation
- AI-powered task management
- Conversational interface

### Phase IV: Local Kubernetes Deployment
- Containerized services
- Local deployment
- Scalable architecture

### Phase V: Advanced Cloud Deployment
- Production-ready infrastructure
- Event-driven architecture
- Cloud-native features

---

## Need Help?

If you encounter issues not covered in this guide:

1. Type `help` in the application for command reference
2. Review the command examples in this quickstart
3. Check the feature specification at `specs/001-console-todo-app/spec.md`
4. Review the implementation plan at `specs/001-console-todo-app/plan.md`

---

**Ready to start?** Run `python main.py` and type your first command!
