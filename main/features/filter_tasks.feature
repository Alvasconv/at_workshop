Feature: Filter and Retrieve Tasks
    As a user
    I want to filter tasks by status and retrieve specific tasks
    So that I can focus on what I need to do

    Background:
        Given the to-do list is initialized

    Scenario: Get pending tasks only
        Given the to-do list contains tasks:
            | Title        | Status    |
            | Buy groceries | Pending   |
            | Pay bills     | Completed |
            | Clean house   | Pending   |
        When the user lists pending tasks
        Then the result should contain 2 tasks
        And the result should contain "Buy groceries"
        And the result should contain "Clean house"
        And the result should not contain "Pay bills"

    Scenario: Get completed tasks only
        Given the to-do list contains tasks:
            | Title        | Status    |
            | Buy groceries | Pending   |
            | Pay bills     | Completed |
            | Clean house   | Completed |
        When the user lists completed tasks
        Then the result should contain 2 tasks
        And the result should contain "Pay bills"
        And the result should contain "Clean house"

    Scenario: Get task by ID
        Given the to-do list contains tasks:
            | Title        | Priority |
            | Buy groceries | High    |
            | Pay bills     | Low     |
        When the user retrieves the task with ID 1
        Then the task should have title "Buy groceries"
        And the task should have priority "High"

    Scenario: Search task by title
        Given the to-do list contains tasks:
            | Title        |
            | Buy groceries |
            | Pay bills     |
        When the user searches for task "Buy groceries"
        Then the task should be found
        And the task should have title "Buy groceries"
