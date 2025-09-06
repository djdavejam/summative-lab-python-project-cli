"""
Unit tests for data models.
"""

import unittest
import sys
import os

# Add the parent directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from models import User, Project, Task


class TestUser(unittest.TestCase):
    """Test cases for User class."""
    
    def test_user_creation(self):
        """Test user creation with valid data."""
        user = User("John Doe", "john@example.com")
        self.assertEqual(user.name, "John Doe")
        self.assertEqual(user.email, "john@example.com")
        self.assertIsInstance(user.user_id, int)
        self.assertEqual(user.projects, [])
    
    def test_user_creation_with_id(self):
        """Test user creation with specific ID."""
        user = User("Jane Doe", "jane@example.com", 12345)
        self.assertEqual(user.user_id, 12345)
    
    def test_add_project(self):
        """Test adding project to user."""
        user = User("John Doe", "john@example.com")
        user.add_project(100)
        self.assertIn(100, user.projects)
        # Test adding duplicate project
        user.add_project(100)
        self.assertEqual(user.projects.count(100), 1)
    
    def test_remove_project(self):
        """Test removing project from user."""
        user = User("John Doe", "john@example.com")
        user.add_project(100)
        user.remove_project(100)
        self.assertNotIn(100, user.projects)
        # Test removing non-existent project
        user.remove_project(200)  # Should not raise error
    
    def test_to_dict_and_from_dict(self):
        """Test serialization and deserialization."""
        user = User("John Doe", "john@example.com", 12345)
        user.add_project(100)
        
        user_dict = user.to_dict()
        reconstructed_user = User.from_dict(user_dict)
        
        self.assertEqual(user.user_id, reconstructed_user.user_id)
        self.assertEqual(user.name, reconstructed_user.name)
        self.assertEqual(user.email, reconstructed_user.email)
        self.assertEqual(user.projects, reconstructed_user.projects)
    
    def test_str_representation(self):
        """Test string representation."""
        user = User("John Doe", "john@example.com", 12345)
        expected = "User(ID: 12345, Name: John Doe, Email: john@example.com)"
        self.assertEqual(str(user), expected)


class TestProject(unittest.TestCase):
    """Test cases for Project class."""
    
    def test_project_creation(self):
        """Test project creation with valid data."""
        project = Project("Test Project", "A test project", "2024-12-31")
        self.assertEqual(project.title, "Test Project")
        self.assertEqual(project.description, "A test project")
        self.assertEqual(project.due_date, "2024-12-31")
        self.assertIsInstance(project.project_id, int)
        self.assertEqual(project.tasks, [])
        self.assertEqual(project.contributors, [])
    
    def test_project_creation_with_id(self):
        """Test project creation with specific ID."""
        project = Project("Test Project", "A test project", "2024-12-31", 54321)
        self.assertEqual(project.project_id, 54321)
    
    def test_add_task(self):
        """Test adding task to project."""
        project = Project("Test Project", "A test project", "2024-12-31")
        project.add_task(200)
        self.assertIn(200, project.tasks)
        # Test adding duplicate task
        project.add_task(200)
        self.assertEqual(project.tasks.count(200), 1)
    
    def test_remove_task(self):
        """Test removing task from project."""
        project = Project("Test Project", "A test project", "2024-12-31")
        project.add_task(200)
        project.remove_task(200)
        self.assertNotIn(200, project.tasks)
    
    def test_add_contributor(self):
        """Test adding contributor to project."""
        project = Project("Test Project", "A test project", "2024-12-31")
        project.add_contributor(100)
        self.assertIn(100, project.contributors)
        # Test adding duplicate contributor
        project.add_contributor(100)
        self.assertEqual(project.contributors.count(100), 1)
    
    def test_remove_contributor(self):
        """Test removing contributor from project."""
        project = Project("Test Project", "A test project", "2024-12-31")
        project.add_contributor(100)
        project.remove_contributor(100)
        self.assertNotIn(100, project.contributors)
    
    def test_to_dict_and_from_dict(self):
        """Test serialization and deserialization."""
        project = Project("Test Project", "A test project", "2024-12-31", 54321)
        project.add_task(200)
        project.add_contributor(100)
        
        project_dict = project.to_dict()
        reconstructed_project = Project.from_dict(project_dict)
        
        self.assertEqual(project.project_id, reconstructed_project.project_id)
        self.assertEqual(project.title, reconstructed_project.title)
        self.assertEqual(project.description, reconstructed_project.description)
        self.assertEqual(project.due_date, reconstructed_project.due_date)
        self.assertEqual(project.tasks, reconstructed_project.tasks)
        self.assertEqual(project.contributors, reconstructed_project.contributors)


class TestTask(unittest.TestCase):
    """Test cases for Task class."""
    
    def test_task_creation(self):
        """Test task creation with valid data."""
        task = Task("Test Task")
        self.assertEqual(task.title, "Test Task")
        self.assertEqual(task.status, "pending")
        self.assertIsNone(task.assigned_to)
        self.assertIsInstance(task.task_id, int)
        self.assertIsInstance(task.created_at, str)
    
    def test_task_creation_with_assignment(self):
        """Test task creation with assignment."""
        task = Task("Test Task", "in-progress", 100, 67890)
        self.assertEqual(task.status, "in-progress")
        self.assertEqual(task.assigned_to, 100)
        self.assertEqual(task.task_id, 67890)
    
    def test_is_complete_property(self):
        """Test is_complete property."""
        task1 = Task("Task 1", "pending")
        task2 = Task("Task 2", "complete")
        task3 = Task("Task 3", "done")
        task4 = Task("Task 4", "completed")
        
        self.assertFalse(task1.is_complete)
        self.assertTrue(task2.is_complete)
        self.assertTrue(task3.is_complete)
        self.assertTrue(task4.is_complete)
    
    def test_mark_complete(self):
        """Test marking task as complete."""
        task = Task("Test Task", "pending")
        self.assertFalse(task.is_complete)
        task.mark_complete()
        self.assertTrue(task.is_complete)
        self.assertEqual(task.status, "complete")
    
    def test_to_dict_and_from_dict(self):
        """Test serialization and deserialization."""
        task = Task("Test Task", "in-progress", 100, 67890)
        
        task_dict = task.to_dict()
        reconstructed_task = Task.from_dict(task_dict)
        
        self.assertEqual(task.task_id, reconstructed_task.task_id)
        self.assertEqual(task.title, reconstructed_task.title)
        self.assertEqual(task.status, reconstructed_task.status)
        self.assertEqual(task.assigned_to, reconstructed_task.assigned_to)
        self.assertEqual(task.created_at, reconstructed_task.created_at)


if __name__ == '__main__':
    unittest.main(verbosity=2)