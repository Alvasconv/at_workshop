Feature: Add Task to To-Do List
    As a user
    I want to add tasks to my to-do list
    So that I can track what I need to do

    Background:
        Given the to-do list is initialized

    Scenario: Add a single task to empty list
        Given the to-do list is empty
        When the user adds a task "Buy groceries"
        Then the to-do list should contain "Buy groceries"
        And the to-do list should not be empty

    Scenario: Add multiple tasks
        Given the to-do list is empty
        When the user adds a task "Buy groceries"
        And the user adds a task "Pay bills"
        And the user adds a task "Clean house"
        Then the to-do list should contain "Buy groceries"
        And the to-do list should contain "Pay bills"
        And the to-do list should contain "Clean house"

    Scenario: Add task with priority
        Given the to-do list is empty
        When the user adds a task "Fix bug" with priority "High"
        Then the to-do list should contain "Fix bug"
