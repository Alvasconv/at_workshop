Feature: To-Do List Manager
    As a user
    I want to manage my tasks
    So that I can keep track of what I need to do

    Background:
        Given the to-do list is initialized

    Scenario: Add a task to the to-do list
        Given the to-do list is empty
        When the user adds a task "Buy groceries"
        Then the to-do list should contain "Buy groceries"
        And the to-do list should not be empty

    Scenario: List all tasks in the to-do list
        Given the to-do list contains tasks:
            | Title        | Priority |
            | Buy groceries | High    |
            | Pay bills     | Medium  |
        When the user lists all tasks
        Then the output should contain:
            | Title        | Status   |
            | Buy groceries | Pending  |
            | Pay bills     | Pending  |

    Scenario: Mark a task as completed
        Given the to-do list contains tasks:
            | Title        | Status   |
            | Buy groceries | Pending  |
        When the user marks task "Buy groceries" as completed
        Then the to-do list should show task "Buy groceries" as completed
        And the task "Buy groceries" should have status "Completed"

    Scenario: Clear the entire to-do list
        Given the to-do list contains tasks:
            | Title        |
            | Buy groceries |
            | Pay bills     |
        When the user clears the to-do list
        Then the to-do list should be empty

    Scenario: Get pending tasks
        Given the to-do list contains tasks:
            | Title        | Status    |
            | Buy groceries | Pending   |
            | Pay bills     | Completed |
            | Clean house   | Pending   |
        When the user lists pending tasks
        Then the result should contain 2 tasks
        And the result should contain "Buy groceries"
        And the result should contain "Clean house"

    Scenario: Get task by ID
        Given the to-do list contains tasks:
            | Title        | Priority |
            | Buy groceries | High    |
            | Pay bills     | Low     |
        When the user retrieves the task with ID 1
        Then the task should have title "Buy groceries"
        And the task should have priority "High"
