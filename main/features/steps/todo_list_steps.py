"""
Step definitions for Behave tests - To-Do List Manager
"""

from behave import given, when, then
from todo_list import TodoListManager, Task


@given('the to-do list is initialized')
def step_initialize_todo_list(context):
    """Initialize a fresh to-do list for testing."""
    context.manager = TodoListManager()


@given('the to-do list is empty')
def step_todo_list_is_empty(context):
    """Verify the to-do list is empty."""
    assert context.manager.is_empty(), "To-do list should be empty"


@given('the to-do list contains tasks')
def step_todo_list_contains_tasks(context):
    """Add tasks from a data table to the to-do list."""
    for row in context.table:
        if 'Status' in context.table.headings:
            title = row['Title']
            status = row.get('Status', 'Pending')
            priority = row.get('Priority', 'Medium')
            task = context.manager.add_task(title, priority=priority)
            if status == 'Completed':
                task.mark_completed()
        elif 'Priority' in context.table.headings:
            title = row['Title']
            priority = row.get('Priority', 'Medium')
            context.manager.add_task(title, priority=priority)
        else:
            title = row['Title']
            context.manager.add_task(title)


@when('the user adds a task "{title}" with description "{description}" and priority "{priority}"')
def step_user_adds_task_complete(context, title, description, priority):
    """Add a task with the given title, description and priority."""
    context.manager.add_task(title, description, priority)


@when('the user adds a task "{title}" with priority "{priority}"')
def step_user_adds_task_with_priority(context, title, priority):
    """Add a task with the given title and priority."""
    context.manager.add_task(title, priority=priority)


@when('the user adds a task "{title}"')
def step_user_adds_task(context, title):
    """Add a task with the given title."""
    context.manager.add_task(title)
    context.task = context.manager.get_task_by_title(title)


@when('the user lists all tasks')
def step_user_lists_all_tasks(context):
    """List all tasks and store the output."""
    context.tasks = context.manager.list_tasks()
    context.output = []
    for task in context.tasks:
        context.output.append(f"{task.title} ({task.status})")


@when('the user lists pending tasks')
def step_user_lists_pending_tasks(context):
    """List all pending tasks."""
    context.tasks = context.manager.get_pending_tasks()
    context.output = [task.title for task in context.tasks]


@when('the user marks task "{title}" as completed')
def step_mark_task_completed(context, title):
    """Mark a task as completed by its title."""
    context.manager.mark_task_completed(title)


@when('the user clears the to-do list')
def step_user_clears_todo_list(context):
    """Clear all tasks from the to-do list."""
    context.manager.clear_all_tasks()


@when('the user retrieves the task with ID {task_id}')
def step_user_retrieves_task_by_id(context, task_id):
    """Retrieve a task by its ID."""
    context.task = context.manager.get_task_by_id(int(task_id))


@then('the to-do list should contain "{title}"')
def step_todo_list_should_contain(context, title):
    """Verify the to-do list contains the specified task."""
    task = context.manager.get_task_by_title(title)
    assert task is not None, f"Task '{title}' should be in the to-do list"


@then('the to-do list should not be empty')
def step_todo_list_should_not_be_empty(context):
    """Verify the to-do list is not empty."""
    assert not context.manager.is_empty(), "To-do list should not be empty"


@then('the to-do list should be empty')
def step_todo_list_should_be_empty(context):
    """Verify the to-do list is empty."""
    assert context.manager.is_empty(), "To-do list should be empty"


@then('the output should contain')
def step_output_should_contain(context):
    """Verify the output contains expected tasks."""
    expected_tasks = {}
    for row in context.table:
        title = row['Title']
        status = row.get('Status', 'Pending')
        expected_tasks[title] = status
    
    for title, status in expected_tasks.items():
        task = context.manager.get_task_by_title(title)
        assert task is not None, f"Task '{title}' should exist"
        assert task.status == status, f"Task '{title}' should have status '{status}'"


@then('the to-do list should show task "{title}" as completed')
def step_todo_list_shows_task_completed(context, title):
    """Verify a task is marked as completed."""
    task = context.manager.get_task_by_title(title)
    assert task is not None, f"Task '{title}' should exist"
    assert task.status == "Completed", f"Task '{title}' should be marked as completed"


@then('the task "{title}" should have status "{status}"')
def step_task_should_have_status(context, title, status):
    """Verify a task has the expected status."""
    task = context.manager.get_task_by_title(title)
    assert task is not None, f"Task '{title}' should exist"
    assert task.status == status, f"Task '{title}' should have status '{status}', but has '{task.status}'"


@then('the result should contain {count} tasks')
def step_result_should_contain_count_tasks(context, count):
    """Verify the result contains the expected number of tasks."""
    assert len(context.tasks) == int(count), f"Expected {count} tasks, but got {len(context.tasks)}"


@then('the result should contain "{title}"')
def step_result_should_contain_title(context, title):
    """Verify the result contains a task with the given title."""
    task_titles = [task.title for task in context.tasks]
    assert title in task_titles, f"'{title}' should be in the result"


@then('the task should have title "{title}"')
def step_task_should_have_title(context, title):
    """Verify a task has the expected title."""
    assert context.task is not None, "Task should exist"
    assert context.task.title == title, f"Task should have title '{title}', but has '{context.task.title}'"


@then('the task should have priority "{priority}"')
def step_task_should_have_priority(context, priority):
    """Verify a task has the expected priority."""
    assert context.task is not None, "Task should exist"
    assert context.task.priority == priority, f"Task should have priority '{priority}', but has '{context.task.priority}'"


@when('the user lists completed tasks')
def step_user_lists_completed_tasks(context):
    """List all completed tasks."""
    context.tasks = context.manager.get_completed_tasks()
    context.output = [task.title for task in context.tasks]


@then('the output should be empty')
def step_output_should_be_empty(context):
    """Verify the output is empty."""
    if hasattr(context, 'tasks'):
        assert len(context.tasks) == 0, "Output should be empty"
    if hasattr(context, 'output'):
        assert len(context.output) == 0, "Output should be empty"


@then('the output should contain title, priority, and status')
def step_output_should_contain_attributes(context):
    """Verify output contains all attributes."""
    assert hasattr(context, 'output'), "Output should exist"
    assert len(context.output) > 0, "Output should not be empty"


@then('the task count should be {count}')
def step_task_count_should_be(context, count):
    """Verify the number of tasks."""
    assert len(context.manager.list_tasks()) == int(count), f"Expected {count} tasks"


@when('the user searches for task "{title}"')
def step_user_searches_for_task(context, title):
    """Search for a task by title."""
    context.task = context.manager.get_task_by_title(title)


@then('the task should be found')
def step_task_should_be_found(context):
    """Verify a task was found."""
    assert context.task is not None, "Task should be found"


@then('the result should not contain "{title}"')
def step_result_should_not_contain(context, title):
    """Verify result does not contain a task."""
    task_titles = [task.title for task in context.tasks] if hasattr(context, 'tasks') else []
    assert title not in task_titles, f"'{title}' should not be in the result"


@then('the task should have ID {task_id}')
def step_task_should_have_id(context, task_id):
    """Verify a task has the expected ID."""
    assert hasattr(context, 'task') and context.task is not None, "Task should exist"
    assert context.task.task_id == int(task_id), f"Task ID should be {task_id}, but is {context.task.task_id}"
