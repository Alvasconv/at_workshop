Feature: Mark Task as Completed
    As a user
    I want to mark tasks as completed
    So that I can track my progress

    Background:
        Given the to-do list is initialized

    Scenario: Mark single task as completed
        Given the to-do list contains tasks:
            | Title        | Status   |
            | Buy groceries | Pending  |
        When the user marks task "Buy groceries" as completed
        Then the to-do list should show task "Buy groceries" as completed
        And the task "Buy groceries" should have status "Completed"

    Scenario: Mark multiple tasks as completed
        Given the to-do list contains tasks:
            | Title        | Status   |
            | Buy groceries | Pending  |
            | Pay bills     | Pending  |
            | Clean house   | Pending  |
        When the user marks task "Buy groceries" as completed
        And the user marks task "Pay bills" as completed
        Then the task "Buy groceries" should have status "Completed"
        And the task "Pay bills" should have status "Completed"
        And the task "Clean house" should have status "Pending"

    Scenario: Mark already completed task
        Given the to-do list contains tasks:
            | Title        | Status    |
            | Buy groceries | Completed |
        When the user marks task "Buy groceries" as completed
        Then the task "Buy groceries" should have status "Completed"
