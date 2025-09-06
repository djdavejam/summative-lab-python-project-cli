"""
User model for the Project Management CLI Tool.
"""

from datetime import datetime
from typing import Dict, List, Any, Optional


class User:
    """User class to manage user information."""
    
    def __init__(self, name: str, email: str, user_id: Optional[int] = None):
        self.user_id = user_id or self._generate_id()
        self.name = name
        self.email = email
        self.projects = []
    
    @staticmethod
    def _generate_id() -> int:
        """Generate a unique user ID."""
        return int(datetime.now().timestamp() * 1000000) % 1000000
    
    def add_project(self, project_id: int) -> None:
        """Add a project to the user's project list."""
        if project_id not in self.projects:
            self.projects.append(project_id)
    
    def remove_project(self, project_id: int) -> None:
        """Remove a project from the user's project list."""
        if project_id in self.projects:
            self.projects.remove(project_id)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert user to dictionary for JSON serialization."""
        return {
            'user_id': self.user_id,
            'name': self.name,
            'email': self.email,
            'projects': self.projects
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'User':
        """Create User instance from dictionary."""
        user = cls(data['name'], data['email'], data['user_id'])
        user.projects = data.get('projects', [])
        return user
    
    def __str__(self) -> str:
        return f"User(ID: {self.user_id}, Name: {self.name}, Email: {self.email})"
    
    def __repr__(self) -> str:
        return self.__str__()