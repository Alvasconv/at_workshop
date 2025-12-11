Feature: List All Tasks
    As a user
    I want to see all my tasks
    So that I can review what I need to do

    Background:
        Given the to-do list is initialized

    Scenario: List tasks with different priorities
        Given the to-do list contains tasks:
            | Title        | Priority |
            | Buy groceries | High    |
            | Pay bills     | Medium  |
            | Watch movie   | Low     |
        When the user lists all tasks
        Then the output should contain:
            | Title        | Status   |
            | Buy groceries | Pending  |
            | Pay bills     | Pending  |
            | Watch movie   | Pending  |

    Scenario: List empty to-do list
        Given the to-do list is empty
        When the user lists all tasks
        Then the output should be empty

    Scenario: List tasks displays all attributes
        Given the to-do list contains tasks:
            | Title        | Priority |
            | Buy groceries | High    |
        When the user lists all tasks
        Then the output should contain title, priority, and status
