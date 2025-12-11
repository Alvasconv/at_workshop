# To-Do List Manager

A command-line application to manage tasks with multiple features and comprehensive testing.

## Features

- **Add Tasks**: Create new tasks with title, description, and priority level
- **List Tasks**: View all tasks with their current status
- **Mark Complete**: Mark tasks as completed with timestamp tracking
- **Clear All**: Remove all tasks from the list
- **Task Attributes**: Each task includes:
  - Unique ID
  - Title
  - Description
  - Priority (Low, Medium, High)
  - Status (Pending, Completed)
  - Created timestamp
  - Completed timestamp (if applicable)

## Project Structure

```
todo_list_manager/
├── todo_list.py                 # Main application logic
├── requirements.txt             # Python dependencies
├── setup.py                     # Setup configuration
├── features/
│   ├── todo_list.feature       # Behave feature specifications
│   └── steps/
│       └── todo_list_steps.py  # Behave step definitions
└── tests/
    └── test_todo_list.py       # Pytest unit and integration tests
```

## Installation

1. Create a virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

Or using setup.py:
```bash
pip install -e .
```

## Usage

### Interactive CLI Mode

Run the application in interactive mode:
```bash
python todo_list.py
```

This provides a menu-driven interface where you can:
1. Add a new task
2. List all tasks
3. Mark a task as completed
4. Clear the entire list
5. Exit

### Using as a Module

```python
from todo_list import TodoListManager

# Create manager
manager = TodoListManager()

# Add tasks
manager.add_task("Buy groceries", "Milk and bread", "High")
manager.add_task("Pay bills", "", "Medium")

# List tasks
tasks = manager.list_tasks()
manager.print_tasks()

# Mark completed
manager.mark_task_completed("Buy groceries")

# Get specific task types
pending = manager.get_pending_tasks()
completed = manager.get_completed_tasks()

# Clear all
manager.clear_all_tasks()
```

## Testing

### Run Pytest Unit Tests

```bash
# Run all tests
pytest tests/

# Run with verbose output
pytest tests/ -v

# Run specific test file
pytest tests/test_todo_list.py

# Run specific test class
pytest tests/test_todo_list.py::TestTask -v

# Run specific test function
pytest tests/test_todo_list.py::TestTodoListManager::test_add_task -v

# Run with coverage
pytest tests/ --cov=todo_list
```

### Run Behave Feature Tests

```bash
# Run all feature tests
behave features/

# Run with specific tags
behave features/ --tags=@important

# Run with verbose output
behave features/ -v

# Run specific feature file
behave features/todo_list.feature

# Run with JSON report
behave features/ --format=json --outfile=report.json
```

## Example Scenarios

### Scenario 1: Add and Complete Task
```python
manager = TodoListManager()
task = manager.add_task("Buy groceries", "Milk, bread, cheese", "High")
manager.mark_task_completed("Buy groceries")
task = manager.get_task_by_title("Buy groceries")
print(f"Status: {task.status}")  # Output: Status: Completed
```

### Scenario 2: Manage Multiple Tasks
```python
manager = TodoListManager()
manager.add_task("Task 1", "", "High")
manager.add_task("Task 2", "", "Medium")
manager.add_task("Task 3", "", "Low")

pending = manager.get_pending_tasks()
print(f"Pending tasks: {len(pending)}")  # Output: Pending tasks: 3

manager.mark_task_completed("Task 1")
print(f"Pending tasks: {len(manager.get_pending_tasks())}")  # Output: Pending tasks: 2
```

## Task Attributes Detail

Each task contains:
- **task_id** (int): Unique identifier assigned automatically
- **title** (str): Task name/description
- **description** (str): Extended details about the task
- **priority** (str): Importance level (Low, Medium, High)
- **status** (str): Current state (Pending, Completed)
- **created_at** (datetime): Creation timestamp
- **completed_at** (datetime): Completion timestamp (None if not completed)

## Testing Coverage

### Unit Tests
- Task creation and attributes
- Task completion and status
- Task string representation
- Manager initialization
- Adding single and multiple tasks
- Listing and retrieving tasks
- Marking tasks complete
- Clearing all tasks
- Filtering by status

### Integration Tests
- Complex multi-step workflows
- End-to-end user scenarios
- Data consistency across operations

### BDD Tests (Behave)
- Add task to empty list
- List all tasks
- Mark task as completed
- Clear entire list
- Retrieve pending tasks
- Retrieve task by ID

## Requirements

- Python 3.6+
- behave >= 1.2.6
- pytest >= 7.4.3

## License

MIT License
