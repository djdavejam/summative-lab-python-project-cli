"""
Project management service layer containing business logic.
"""

from typing import Dict, List, Optional

from models import User, Project, Task
from data import DataManager


class ProjectManager:
    """Main project management system."""
    
    def __init__(self, data_dir: str = "data"):
        self.data_manager = DataManager(data_dir)
        self.users = self.data_manager.load_users()
        self.projects = self.data_manager.load_projects()
        self.tasks = self.data_manager.load_tasks()
    
    def save_all(self) -> None:
        """Save all data to files."""
        self.data_manager.save_users(self.users)
        self.data_manager.save_projects(self.projects)
        self.data_manager.save_tasks(self.tasks)
    
    # User management methods
    def add_user(self, name: str, email: str) -> User:
        """Add a new user."""
        user = User(name, email)
        self.users[user.user_id] = user
        self.save_all()
        return user
    
    def get_user(self, user_id: int) -> Optional[User]:
        """Get user by ID."""
        return self.users.get(user_id)
    
    def list_users(self) -> List[User]:
        """List all users."""
        return list(self.users.values())
    
    def update_user(self, user_id: int, name: str = None, email: str = None) -> bool:
        """Update user information."""
        user = self.get_user(user_id)
        if not user:
            return False
        
        if name:
            user.name = name
        if email:
            user.email = email
        
        self.save_all()
        return True
    
    def delete_user(self, user_id: int) -> bool:
        """Delete a user."""
        if user_id not in self.users:
            return False
        
        # Remove user from all projects
        user = self.users[user_id]
        for project_id in user.projects[:]:
            self.remove_user_from_project(user_id, project_id)
        
        # Unassign user from all tasks
        for task in self.tasks.values():
            if task.assigned_to == user_id:
                task.assigned_to = None
        
        del self.users[user_id]
        self.save_all()
        return True
    
    # Project management methods
    def add_project(self, title: str, description: str, due_date: str, user_id: int) -> Optional[Project]:
        """Add a new project."""
        user = self.get_user(user_id)
        if not user:
            return None
        
        project = Project(title, description, due_date)
        self.projects[project.project_id] = project
        
        # Add user as contributor and add project to user
        project.add_contributor(user_id)
        user.add_project(project.project_id)
        
        self.save_all()
        return project
    
    def get_project(self, project_id: int) -> Optional[Project]:
        """Get project by ID."""
        return self.projects.get(project_id)
    
    def list_projects(self, user_id: Optional[int] = None) -> List[Project]:
        """List all projects or projects for a specific user."""
        if user_id:
            user = self.get_user(user_id)
            if user:
                return [self.projects[pid] for pid in user.projects if pid in self.projects]
            return []
        return list(self.projects.values())
    
    def update_project(self, project_id: int, title: str = None, description: str = None, due_date: str = None) -> bool:
        """Update project information."""
        project = self.get_project(project_id)
        if not project:
            return False
        
        if title:
            project.title = title
        if description:
            project.description = description
        if due_date:
            project.due_date = due_date
        
        self.save_all()
        return True
    
    def delete_project(self, project_id: int) -> bool:
        """Delete a project."""
        if project_id not in self.projects:
            return False
        
        project = self.projects[project_id]
        
        # Remove project from all users
        for user_id in project.contributors[:]:
            self.remove_user_from_project(user_id, project_id)
        
        # Delete all associated tasks
        for task_id in project.tasks[:]:
            self.delete_task(task_id)
        
        del self.projects[project_id]
        self.save_all()
        return True
    
    def add_user_to_project(self, user_id: int, project_id: int) -> bool:
        """Add user to project."""
        user = self.get_user(user_id)
        project = self.get_project(project_id)
        
        if not user or not project:
            return False
        
        project.add_contributor(user_id)
        user.add_project(project_id)
        self.save_all()
        return True
    
    def remove_user_from_project(self, user_id: int, project_id: int) -> bool:
        """Remove user from project."""
        user = self.get_user(user_id)
        project = self.get_project(project_id)
        
        if not user or not project:
            return False
        
        project.remove_contributor(user_id)
        user.remove_project(project_id)
        self.save_all()
        return True
    
    # Task management methods
    def add_task(self, title: str, project_id: int, assigned_to: Optional[int] = None) -> Optional[Task]:
        """Add a new task to a project."""
        project = self.get_project(project_id)
        if not project:
            return None
        
        if assigned_to and not self.get_user(assigned_to):
            return None
        
        task = Task(title, assigned_to=assigned_to)
        self.tasks[task.task_id] = task
        project.add_task(task.task_id)
        
        self.save_all()
        return task
    
    def get_task(self, task_id: int) -> Optional[Task]:
        """Get task by ID."""
        return self.tasks.get(task_id)
    
    def list_tasks(self, project_id: Optional[int] = None, user_id: Optional[int] = None) -> List[Task]:
        """List tasks by project or user."""
        if project_id:
            project = self.get_project(project_id)
            if project:
                return [self.tasks[tid] for tid in project.tasks if tid in self.tasks]
            return []
        elif user_id:
            return [task for task in self.tasks.values() if task.assigned_to == user_id]
        return list(self.tasks.values())
    
    def update_task(self, task_id: int, title: str = None, status: str = None, assigned_to: int = None) -> bool:
        """Update task information."""
        task = self.get_task(task_id)
        if not task:
            return False
        
        if title:
            task.title = title
        if status:
            task.status = status
        if assigned_to is not None:
            if assigned_to == 0:  # Unassign
                task.assigned_to = None
            elif self.get_user(assigned_to):
                task.assigned_to = assigned_to
            else:
                return False
        
        self.save_all()
        return True
    
    def complete_task(self, task_id: int) -> bool:
        """Mark a task as complete."""
        task = self.get_task(task_id)
        if not task:
            return False
        
        task.mark_complete()
        self.save_all()
        return True
    
    def delete_task(self, task_id: int) -> bool:
        """Delete a task."""
        if task_id not in self.tasks:
            return False
        
        # Remove task from project
        for project in self.projects.values():
            project.remove_task(task_id)
        
        del self.tasks[task_id]
        self.save_all()
        return True