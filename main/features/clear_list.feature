Feature: Clear To-Do List
    As a user
    I want to clear all tasks from my to-do list
    So that I can start fresh when needed

    Background:
        Given the to-do list is initialized

    Scenario: Clear list with multiple tasks
        Given the to-do list contains tasks:
            | Title        |
            | Buy groceries |
            | Pay bills     |
            | Clean house   |
        When the user clears the to-do list
        Then the to-do list should be empty
        And the task count should be 0

    Scenario: Clear empty list
        Given the to-do list is empty
        When the user clears the to-do list
        Then the to-do list should be empty

    Scenario: Clear and verify task IDs reset
        Given the to-do list contains tasks:
            | Title        |
            | Buy groceries |
            | Pay bills     |
        When the user clears the to-do list
        And the user adds a task "New task"
        Then the task should have ID 1
