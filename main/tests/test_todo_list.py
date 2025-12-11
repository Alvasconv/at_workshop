"""
Pytest unit tests for the To-Do List Manager
"""

import pytest
import sys
from pathlib import Path

# Add parent directory to path to import todo_list
sys.path.insert(0, str(Path(__file__).parent.parent))

from todo_list import Task, TodoListManager


class TestTask:
    """Test cases for the Task class."""
    
    def test_task_creation(self):
        """Test task creation with all required attributes."""
        task = Task(1, "Buy groceries", "Buy milk and bread", "High")
        assert task.task_id == 1
        assert task.title == "Buy groceries"
        assert task.description == "Buy milk and bread"
        assert task.priority == "High"
        assert task.status == "Pending"
        assert task.created_at is not None
        assert task.completed_at is None
    
    def test_task_with_default_values(self):
        """Test task creation with default values."""
        task = Task(1, "Test task")
        assert task.title == "Test task"
        assert task.description == ""
        assert task.priority == "Medium"
        assert task.status == "Pending"
    
    def test_mark_task_completed(self):
        """Test marking a task as completed."""
        task = Task(1, "Test task")
        assert task.status == "Pending"
        assert task.completed_at is None
        
        task.mark_completed()
        assert task.status == "Completed"
        assert task.completed_at is not None
    
    def test_task_string_representation(self):
        """Test string representation of a task."""
        task = Task(1, "Buy groceries", "", "High")
        task_str = str(task)
        assert "Buy groceries" in task_str
        assert "High" in task_str
        assert "Pending" in task_str
        assert "○" in task_str  # Pending indicator
        
        task.mark_completed()
        task_str = str(task)
        assert "✓" in task_str  # Completed indicator
    
    def test_task_to_dict(self):
        """Test converting task to dictionary."""
        task = Task(1, "Test task", "Description", "Low")
        task_dict = task.to_dict()
        
        assert task_dict["task_id"] == 1
        assert task_dict["title"] == "Test task"
        assert task_dict["description"] == "Description"
        assert task_dict["priority"] == "Low"
        assert task_dict["status"] == "Pending"
        assert task_dict["created_at"] is not None
        assert task_dict["completed_at"] is None


class TestTodoListManager:
    """Test cases for the TodoListManager class."""
    
    @pytest.fixture
    def manager(self):
        """Fixture to provide a fresh TodoListManager for each test."""
        return TodoListManager()
    
    def test_manager_initialization(self, manager):
        """Test manager initialization."""
        assert manager.tasks == []
        assert manager.next_id == 1
        assert manager.is_empty()
    
    def test_add_task(self, manager):
        """Test adding a task to the manager."""
        task = manager.add_task("Buy groceries")
        assert len(manager.tasks) == 1
        assert task.task_id == 1
        assert task.title == "Buy groceries"
        assert not manager.is_empty()
    
    def test_add_multiple_tasks(self, manager):
        """Test adding multiple tasks."""
        task1 = manager.add_task("Task 1", "Desc 1", "High")
        task2 = manager.add_task("Task 2", "Desc 2", "Low")
        task3 = manager.add_task("Task 3", "Desc 3", "Medium")
        
        assert len(manager.tasks) == 3
        assert task1.task_id == 1
        assert task2.task_id == 2
        assert task3.task_id == 3
        assert manager.next_id == 4
    
    def test_list_tasks(self, manager):
        """Test listing all tasks."""
        manager.add_task("Task 1")
        manager.add_task("Task 2")
        manager.add_task("Task 3")
        
        tasks = manager.list_tasks()
        assert len(tasks) == 3
        assert all(isinstance(task, Task) for task in tasks)
    
    def test_get_task_by_title(self, manager):
        """Test retrieving a task by title."""
        manager.add_task("Buy groceries")
        manager.add_task("Pay bills")
        
        task = manager.get_task_by_title("Buy groceries")
        assert task is not None
        assert task.title == "Buy groceries"
        
        task = manager.get_task_by_title("nonexistent")
        assert task is None
    
    def test_get_task_by_title_case_insensitive(self, manager):
        """Test that title search is case-insensitive."""
        manager.add_task("Buy Groceries")
        
        task = manager.get_task_by_title("buy groceries")
        assert task is not None
        assert task.title == "Buy Groceries"
    
    def test_get_task_by_id(self, manager):
        """Test retrieving a task by ID."""
        task1 = manager.add_task("Task 1")
        task2 = manager.add_task("Task 2")
        
        retrieved = manager.get_task_by_id(1)
        assert retrieved is not None
        assert retrieved.task_id == 1
        assert retrieved.title == "Task 1"
        
        retrieved = manager.get_task_by_id(999)
        assert retrieved is None
    
    def test_mark_task_completed(self, manager):
        """Test marking a task as completed."""
        manager.add_task("Buy groceries")
        
        result = manager.mark_task_completed("Buy groceries")
        assert result is True
        
        task = manager.get_task_by_title("Buy groceries")
        assert task.status == "Completed"
        assert task.completed_at is not None
    
    def test_mark_nonexistent_task_completed(self, manager):
        """Test marking a non-existent task as completed."""
        result = manager.mark_task_completed("nonexistent")
        assert result is False
    
    def test_clear_all_tasks(self, manager):
        """Test clearing all tasks."""
        manager.add_task("Task 1")
        manager.add_task("Task 2")
        manager.add_task("Task 3")
        
        assert not manager.is_empty()
        manager.clear_all_tasks()
        assert manager.is_empty()
        assert len(manager.tasks) == 0
        assert manager.next_id == 1
    
    def test_get_completed_tasks(self, manager):
        """Test getting completed tasks."""
        manager.add_task("Task 1")
        manager.add_task("Task 2")
        manager.add_task("Task 3")
        
        manager.mark_task_completed("Task 1")
        manager.mark_task_completed("Task 3")
        
        completed = manager.get_completed_tasks()
        assert len(completed) == 2
        assert all(task.status == "Completed" for task in completed)
    
    def test_get_pending_tasks(self, manager):
        """Test getting pending tasks."""
        manager.add_task("Task 1")
        manager.add_task("Task 2")
        manager.add_task("Task 3")
        
        manager.mark_task_completed("Task 1")
        
        pending = manager.get_pending_tasks()
        assert len(pending) == 2
        assert all(task.status == "Pending" for task in pending)
    
    def test_task_priorities(self, manager):
        """Test adding tasks with different priorities."""
        task_high = manager.add_task("Urgent", "Fix bug", "High")
        task_medium = manager.add_task("Regular", "Review PR", "Medium")
        task_low = manager.add_task("Backlog", "Plan feature", "Low")
        
        assert task_high.priority == "High"
        assert task_medium.priority == "Medium"
        assert task_low.priority == "Low"
    
    def test_complex_workflow(self, manager):
        """Test a complex workflow with multiple operations."""
        # Add initial tasks
        manager.add_task("Buy groceries", "Milk, bread, cheese", "High")
        manager.add_task("Pay bills", "Electric and water", "High")
        manager.add_task("Clean house", "", "Low")
        
        # Verify count
        assert len(manager.list_tasks()) == 3
        
        # Mark some as completed
        manager.mark_task_completed("Buy groceries")
        manager.mark_task_completed("Pay bills")
        
        # Check counts
        assert len(manager.get_completed_tasks()) == 2
        assert len(manager.get_pending_tasks()) == 1
        
        # Add another task
        manager.add_task("Go to gym", "45 minutes", "Medium")
        
        # Final check
        assert len(manager.list_tasks()) == 4
        assert len(manager.get_pending_tasks()) == 2


class TestIntegration:
    """Integration tests for the To-Do List Manager."""
    
    def test_full_user_workflow(self):
        """Test a complete user workflow."""
        manager = TodoListManager()
        
        # Start with empty list
        assert manager.is_empty()
        
        # Add tasks
        manager.add_task("Prepare presentation", "For Friday meeting", "High")
        manager.add_task("Review code", "Pull request #123", "High")
        manager.add_task("Update documentation", "API docs", "Medium")
        manager.add_task("Plan vacation", "", "Low")
        
        # Verify all tasks added
        assert len(manager.list_tasks()) == 4
        assert not manager.is_empty()
        
        # Complete some tasks
        assert manager.mark_task_completed("Prepare presentation")
        assert manager.mark_task_completed("Review code")
        
        # Check completion
        assert len(manager.get_completed_tasks()) == 2
        assert len(manager.get_pending_tasks()) == 2
        
        # Clear all
        manager.clear_all_tasks()
        assert manager.is_empty()
        assert len(manager.list_tasks()) == 0
