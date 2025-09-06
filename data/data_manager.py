"""
Data management module for handling JSON persistence.
"""

import json
from pathlib import Path
from typing import Dict, Any

from models import User, Project, Task


class DataManager:
    """Handle data persistence using JSON files."""
    
    def __init__(self, data_dir: str = "data"):
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(exist_ok=True)
        self.users_file = self.data_dir / "users.json"
        self.projects_file = self.data_dir / "projects.json"
        self.tasks_file = self.data_dir / "tasks.json"
    
    def load_users(self) -> Dict[int, User]:
        """Load users from JSON file."""
        try:
            if self.users_file.exists():
                with open(self.users_file, 'r') as f:
                    data = json.load(f)
                return {int(k): User.from_dict(v) for k, v in data.items()}
        except (json.JSONDecodeError, FileNotFoundError) as e:
            print(f"Warning: Could not load users data: {e}")
        return {}
    
    def save_users(self, users: Dict[int, User]) -> None:
        """Save users to JSON file."""
        try:
            with open(self.users_file, 'w') as f:
                json.dump({k: v.to_dict() for k, v in users.items()}, f, indent=2)
        except Exception as e:
            print(f"Error saving users: {e}")
    
    def load_projects(self) -> Dict[int, Project]:
        """Load projects from JSON file."""
        try:
            if self.projects_file.exists():
                with open(self.projects_file, 'r') as f:
                    data = json.load(f)
                return {int(k): Project.from_dict(v) for k, v in data.items()}
        except (json.JSONDecodeError, FileNotFoundError) as e:
            print(f"Warning: Could not load projects data: {e}")
        return {}
    
    def save_projects(self, projects: Dict[int, Project]) -> None:
        """Save projects to JSON file."""
        try:
            with open(self.projects_file, 'w') as f:
                json.dump({k: v.to_dict() for k, v in projects.items()}, f, indent=2)
        except Exception as e:
            print(f"Error saving projects: {e}")
    
    def load_tasks(self) -> Dict[int, Task]:
        """Load tasks from JSON file."""
        try:
            if self.tasks_file.exists():
                with open(self.tasks_file, 'r') as f:
                    data = json.load(f)
                return {int(k): Task.from_dict(v) for k, v in data.items()}
        except (json.JSONDecodeError, FileNotFoundError) as e:
            print(f"Warning: Could not load tasks data: {e}")
        return {}
    
    def save_tasks(self, tasks: Dict[int, Task]) -> None:
        """Save tasks to JSON file."""
        try:
            with open(self.tasks_file, 'w') as f:
                json.dump({k: v.to_dict() for k, v in tasks.items()}, f, indent=2)
        except Exception as e:
            print(f"Error saving tasks: {e}")