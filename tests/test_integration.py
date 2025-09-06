"""
Integration tests for the Project Management CLI Tool.
"""

import unittest
import tempfile
import shutil
import sys
import os

# Add the parent directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from services import ProjectManager
from data import DataManager


class TestProjectManagerIntegration(unittest.TestCase):
    """Integration test cases for ProjectManager."""
    
    def setUp(self):
        """Set up test environment."""
        self.temp_dir = tempfile.mkdtemp()
        self.pm = ProjectManager(self.temp_dir)
    
    def tearDown(self):
        """Clean up test environment."""
        shutil.rmtree(self.temp_dir)
    
    def test_complete_workflow(self):
        """Test a complete user workflow."""
        # Create users
        user1 = self.pm.add_user("Alice Johnson", "alice@company.com")
        user2 = self.pm.add_user("Bob Smith", "bob@company.com")
        
        self.assertEqual(len(self.pm.users), 2)
        
        # Create a project
        project = self.pm.add_project(
            "Website Redesign", 
            "Complete redesign of company website", 
            "2024-12-31", 
            user1.user_id
        )
        
        self.assertIsNotNone(project)
        self.assertIn(user1.user_id, project.contributors)
        self.assertIn(project.project_id, user1.projects)
        
        # Add second user to project
        result = self.pm.add_user_to_project(user2.user_id, project.project_id)
        self.assertTrue(result)
        self.assertIn(user2.user_id, project.contributors)
        self.assertIn(project.project_id, user2.projects)
        
        # Create tasks
        task1 = self.pm.add_task("Design homepage", project.project_id, user1.user_id)
        task2 = self.pm.add_task("Implement navigation", project.project_id, user2.user_id)
        task3 = self.pm.add_task("Testing", project.project_id)
        
        self.assertEqual(len(project.tasks), 3)
        self.assertEqual(task1.assigned_to, user1.user_id)
        self.assertEqual(task2.assigned_to, user2.user_id)
        self.assertIsNone(task3.assigned_to)
        
        # Complete a task
        result = self.pm.complete_task(task1.task_id)
        self.assertTrue(result)
        self.assertTrue(task1.is_complete)
        
        # List tasks by project
        project_tasks = self.pm.list_tasks(project_id=project.project_id)
        self.assertEqual(len(project_tasks), 3)
        
        # List tasks by user
        user1_tasks = self.pm.list_tasks(user_id=user1.user_id)
        self.assertEqual(len(user1_tasks), 1)
        self.assertEqual(user1_tasks[0].task_id, task1.task_id)
        
        # Update project
        result = self.pm.update_project(project.project_id, title="New Website Design")
        self.assertTrue(result)
        self.assertEqual(project.title, "New Website Design")
        
        # Delete a task
        result = self.pm.delete_task(task3.task_id)
        self.assertTrue(result)
        self.assertEqual(len(project.tasks), 2)
        self.assertNotIn(task3.task_id, self.pm.tasks)
    
    def test_data_persistence_across_sessions(self):
        """Test that data persists across different ProjectManager instances."""
        # Create data with first instance
        user = self.pm.add_user("Test User", "test@example.com")
        project = self.pm.add_project("Test Project", "Description", "2024-12-31", user.user_id)
        task = self.pm.add_task("Test Task", project.project_id, user.user_id)
        
        # Create new instance with same data directory
        pm2 = ProjectManager(self.temp_dir)
        
        # Verify data was loaded
        self.assertEqual(len(pm2.users), 1)
        self.assertEqual(len(pm2.projects), 1)
        self.assertEqual(len(pm2.tasks), 1)
        
        loaded_user = pm2.get_user(user.user_id)
        self.assertEqual(loaded_user.name, "Test User")
        
        loaded_project = pm2.get_project(project.project_id)
        self.assertEqual(loaded_project.title, "Test Project")
        
        loaded_task = pm2.get_task(task.task_id)
        self.assertEqual(loaded_task.title, "Test Task")
    
    def test_cascade_delete_operations(self):
        """Test cascade delete operations maintain data integrity."""
        # Setup data
        user = self.pm.add_user("Test User", "test@example.com")
        project = self.pm.add_project("Test Project", "Description", "2024-12-31", user.user_id)
        task = self.pm.add_task("Test Task", project.project_id, user.user_id)
        
        project_id = project.project_id
        task_id = task.task_id
        
        # Delete project - should cascade to tasks and user relationships
        result = self.pm.delete_project(project_id)
        self.assertTrue(result)
        
        # Verify cascade effects
        self.assertNotIn(project_id, self.pm.projects)
        self.assertNotIn(task_id, self.pm.tasks)
        self.assertNotIn(project_id, user.projects)
        
        # Create new data for user deletion test
        project2 = self.pm.add_project("Project 2", "Description", "2024-12-31", user.user_id)
        task2 = self.pm.add_task("Task 2", project2.project_id, user.user_id)
        
        user_id = user.user_id
        
        # Delete user - should remove from projects and unassign tasks
        result = self.pm.delete_user(user_id)
        self.assertTrue(result)
        
        # Verify cascade effects
        self.assertNotIn(user_id, self.pm.users)
        self.assertNotIn(user_id, project2.contributors)
        self.assertIsNone(task2.assigned_to)
    
    def test_error_handling(self):
        """Test error handling for invalid operations."""
        # Test operations with non-existent IDs
        self.assertIsNone(self.pm.get_user(99999))
        self.assertIsNone(self.pm.get_project(99999))
        self.assertIsNone(self.pm.get_task(99999))
        
        self.assertFalse(self.pm.update_user(99999, "New Name"))
        self.assertFalse(self.pm.update_project(99999, "New Title"))
        self.assertFalse(self.pm.update_task(99999, "New Title"))
        
        self.assertFalse(self.pm.delete_user(99999))
        self.assertFalse(self.pm.delete_project(99999))
        self.assertFalse(self.pm.delete_task(99999))
        
        # Test creating project with non-existent user
        project = self.pm.add_project("Test", "Test", "2024-12-31", 99999)
        self.assertIsNone(project)
        
        # Test creating task with non-existent project
        task = self.pm.add_task("Test Task", 99999)
        self.assertIsNone(task)
        
        # Test creating task with non-existent user assignment
        user = self.pm.add_user("Test User", "test@example.com")
        project = self.pm.add_project("Test Project", "Description", "2024-12-31", user.user_id)
        task = self.pm.add_task("Test Task", project.project_id, 99999)
        self.assertIsNone(task)


class TestDataManager(unittest.TestCase):
    """Test cases for DataManager class."""
    
    def setUp(self):
        """Set up test environment."""
        self.temp_dir = tempfile.mkdtemp()
        self.data_manager = DataManager(self.temp_dir)
    
    def tearDown(self):
        """Clean up test environment."""
        shutil.rmtree(self.temp_dir)
    
    def test_json_serialization(self):
        """Test JSON serialization and deserialization."""
        from models import User, Project, Task
        
        # Create test data
        users = {
            123: User("John Doe", "john@example.com", 123),
            456: User("Jane Doe", "jane@example.com", 456)
        }
        
        projects = {
            789: Project("Test Project", "Description", "2024-12-31", 789)
        }
        
        tasks = {
            101: Task("Test Task", "pending", 123, 101)
        }
        
        # Save data
        self.data_manager.save_users(users)
        self.data_manager.save_projects(projects)
        self.data_manager.save_tasks(tasks)
        
        # Load data
        loaded_users = self.data_manager.load_users()
        loaded_projects = self.data_manager.load_projects()
        loaded_tasks = self.data_manager.load_tasks()
        
        # Verify data integrity
        self.assertEqual(len(loaded_users), 2)
        self.assertEqual(loaded_users[123].name, "John Doe")
        self.assertEqual(loaded_users[456].email, "jane@example.com")
        
        self.assertEqual(len(loaded_projects), 1)
        self.assertEqual(loaded_projects[789].title, "Test Project")
        
        self.assertEqual(len(loaded_tasks), 1)
        self.assertEqual(loaded_tasks[101].title, "Test Task")
        self.assertEqual(loaded_tasks[101].assigned_to, 123)
    
    def test_empty_data_loading(self):
        """Test loading when no data files exist."""
        users = self.data_manager.load_users()
        projects = self.data_manager.load_projects()
        tasks = self.data_manager.load_tasks()
        
        self.assertEqual(users, {})
        self.assertEqual(projects, {})
        self.assertEqual(tasks, {})


if __name__ == '__main__':
    unittest.main(verbosity=2)