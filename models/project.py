"""
Project model for the Project Management CLI Tool.
"""

from datetime import datetime
from typing import Dict, List, Any, Optional


class Project:
    """Project class to manage project information."""
    
    def __init__(self, title: str, description: str, due_date: str, project_id: Optional[int] = None):
        self.project_id = project_id or self._generate_id()
        self.title = title
        self.description = description
        self.due_date = due_date
        self.tasks = []
        self.contributors = []
    
    @staticmethod
    def _generate_id() -> int:
        """Generate a unique project ID."""
        return int(datetime.now().timestamp() * 1000000) % 1000000
    
    def add_task(self, task_id: int) -> None:
        """Add a task to the project."""
        if task_id not in self.tasks:
            self.tasks.append(task_id)
    
    def remove_task(self, task_id: int) -> None:
        """Remove a task from the project."""
        if task_id in self.tasks:
            self.tasks.remove(task_id)
    
    def add_contributor(self, user_id: int) -> None:
        """Add a contributor to the project."""
        if user_id not in self.contributors:
            self.contributors.append(user_id)
    
    def remove_contributor(self, user_id: int) -> None:
        """Remove a contributor from the project."""
        if user_id in self.contributors:
            self.contributors.remove(user_id)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert project to dictionary for JSON serialization."""
        return {
            'project_id': self.project_id,
            'title': self.title,
            'description': self.description,
            'due_date': self.due_date,
            'tasks': self.tasks,
            'contributors': self.contributors
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Project':
        """Create Project instance from dictionary."""
        project = cls(data['title'], data['description'], data['due_date'], data['project_id'])
        project.tasks = data.get('tasks', [])
        project.contributors = data.get('contributors', [])
        return project
    
    def __str__(self) -> str:
        return f"Project(ID: {self.project_id}, Title: {self.title}, Due: {self.due_date})"
    
    def __repr__(self) -> str:
        return self.__str__()