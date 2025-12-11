"""
To-Do List Manager - Main Application Logic
A command-line application to manage tasks with add, list, complete, and clear functionality.
"""

from datetime import datetime
from typing import List, Dict, Optional


class Task:
    """Represents a single task with multiple attributes."""
    
    def __init__(self, task_id: int, title: str, description: str = "", priority: str = "Medium"):
        """
        Initialize a task with required attributes.
        
        Args:
            task_id: Unique identifier for the task
            title: Task title/name
            description: Task description
            priority: Task priority (Low, Medium, High)
        """
        self.task_id = task_id
        self.title = title
        self.description = description
        self.priority = priority
        self.status = "Pending"
        self.created_at = datetime.now()
        self.completed_at: Optional[datetime] = None
    
    def mark_completed(self):
        """Mark the task as completed."""
        self.status = "Completed"
        self.completed_at = datetime.now()
    
    def __str__(self) -> str:
        """Return string representation of the task."""
        status_indicator = "✓" if self.status == "Completed" else "○"
        return f"{status_indicator} [{self.task_id}] {self.title} (Priority: {self.priority}) - {self.status}"
    
    def to_dict(self) -> Dict:
        """Convert task to dictionary for storage."""
        return {
            "task_id": self.task_id,
            "title": self.title,
            "description": self.description,
            "priority": self.priority,
            "status": self.status,
            "created_at": self.created_at.isoformat(),
            "completed_at": self.completed_at.isoformat() if self.completed_at else None
        }


class TodoListManager:
    """Main application class for managing the to-do list."""
    
    def __init__(self):
        """Initialize the to-do list manager."""
        self.tasks: List[Task] = []
        self.next_id = 1
    
    def add_task(self, title: str, description: str = "", priority: str = "Medium") -> Task:
        """
        Add a new task to the to-do list.
        
        Args:
            title: Task title
            description: Task description
            priority: Task priority (Low, Medium, High)
            
        Returns:
            The created Task object
        """
        task = Task(self.next_id, title, description, priority)
        self.tasks.append(task)
        self.next_id += 1
        return task
    
    def list_tasks(self) -> List[Task]:
        """
        List all tasks in the to-do list.
        
        Returns:
            List of all tasks
        """
        return self.tasks
    
    def get_task_by_title(self, title: str) -> Optional[Task]:
        """
        Get a task by its title.
        
        Args:
            title: The title of the task to find
            
        Returns:
            Task object if found, None otherwise
        """
        for task in self.tasks:
            if task.title.lower() == title.lower():
                return task
        return None
    
    def get_task_by_id(self, task_id: int) -> Optional[Task]:
        """
        Get a task by its ID.
        
        Args:
            task_id: The ID of the task to find
            
        Returns:
            Task object if found, None otherwise
        """
        for task in self.tasks:
            if task.task_id == task_id:
                return task
        return None
    
    def mark_task_completed(self, title: str) -> bool:
        """
        Mark a task as completed by its title.
        
        Args:
            title: The title of the task to mark as completed
            
        Returns:
            True if task was marked as completed, False otherwise
        """
        task = self.get_task_by_title(title)
        if task:
            task.mark_completed()
            return True
        return False
    
    def clear_all_tasks(self):
        """Clear all tasks from the to-do list."""
        self.tasks.clear()
        self.next_id = 1
    
    def is_empty(self) -> bool:
        """Check if the to-do list is empty."""
        return len(self.tasks) == 0
    
    def get_completed_tasks(self) -> List[Task]:
        """Get all completed tasks."""
        return [task for task in self.tasks if task.status == "Completed"]
    
    def get_pending_tasks(self) -> List[Task]:
        """Get all pending tasks."""
        return [task for task in self.tasks if task.status == "Pending"]
    
    def print_tasks(self):
        """Print all tasks in a formatted manner."""
        if self.is_empty():
            print("Tasks:")
            print("(empty)")
        else:
            print("Tasks:")
            for task in self.tasks:
                print(f"- {task}")


def main():
    """Main function for command-line interface."""
    manager = TodoListManager()
    
    while True:
        print("\n========== TO-DO LIST MANAGER ==========")
        print("1. Add a task")
        print("2. List all tasks")
        print("3. Mark a task as completed")
        print("4. Clear all tasks")
        print("5. Get task by ID")
        print("6. Search task by title")
        print("7. Exit")
        print("========================================")
        
        choice = input("Enter your choice (1-7): ").strip()
        
        if choice == "1":
            title = input("Enter task title: ").strip()
            description = input("Enter task description (optional): ").strip()
            priority = input("Enter priority (Low/Medium/High) [Medium]: ").strip() or "Medium"
            
            if title:
                task = manager.add_task(title, description, priority)
                print(f"✓ Task added successfully: {task}")
            else:
                print("✗ Task title cannot be empty.")
        
        elif choice == "2":
            manager.print_tasks()
        
        elif choice == "3":
            title = input("Enter the task title to mark as completed: ").strip()
            if manager.mark_task_completed(title):
                print(f"✓ Task '{title}' marked as completed.")
            else:
                print(f"✗ Task '{title}' not found.")
        
        elif choice == "4":
            confirm = input("Are you sure you want to clear all tasks? (yes/no): ").strip().lower()
            if confirm == "yes":
                manager.clear_all_tasks()
                print("✓ All tasks cleared.")
            else:
                print("✗ Operation cancelled.")
        
        elif choice == "5":
            try:
                task_id = int(input("Enter the task ID: ").strip())
                task = manager.get_task_by_id(task_id)
                if task:
                    print(f"\n✓ Task found:")
                    print(f"  ID: {task.task_id}")
                    print(f"  Title: {task.title}")
                    print(f"  Description: {task.description}")
                    print(f"  Priority: {task.priority}")
                    print(f"  Status: {task.status}")
                    print(f"  Created: {task.created_at.strftime('%Y-%m-%d %H:%M:%S')}")
                    if task.completed_at:
                        print(f"  Completed: {task.completed_at.strftime('%Y-%m-%d %H:%M:%S')}")
                else:
                    print(f"✗ Task with ID {task_id} not found.")
            except ValueError:
                print("✗ Invalid ID. Please enter a number.")
        
        elif choice == "6":
            title = input("Enter the task title to search: ").strip()
            task = manager.get_task_by_title(title)
            if task:
                print(f"\n✓ Task found:")
                print(f"  ID: {task.task_id}")
                print(f"  Title: {task.title}")
                print(f"  Description: {task.description}")
                print(f"  Priority: {task.priority}")
                print(f"  Status: {task.status}")
                print(f"  Created: {task.created_at.strftime('%Y-%m-%d %H:%M:%S')}")
                if task.completed_at:
                    print(f"  Completed: {task.completed_at.strftime('%Y-%m-%d %H:%M:%S')}")
            else:
                print(f"✗ Task '{title}' not found.")
        
        elif choice == "7":
            print("Goodbye!")
            break
        
        else:
            print("✗ Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
