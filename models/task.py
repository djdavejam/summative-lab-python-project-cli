"""
Task model for the Project Management CLI Tool.
"""

from datetime import datetime
from typing import Dict, Any, Optional


class Task:
    """Task class to manage task information."""
    
    def __init__(self, title: str, status: str = "pending", assigned_to: Optional[int] = None, task_id: Optional[int] = None):
        self.task_id = task_id or self._generate_id()
        self.title = title
        self.status = status
        self.assigned_to = assigned_to
        self.created_at = datetime.now().isoformat()
    
    @staticmethod
    def _generate_id() -> int:
        """Generate a unique task ID."""
        return int(datetime.now().timestamp() * 1000000) % 1000000
    
    @property
    def is_complete(self) -> bool:
        """Check if task is complete."""
        return self.status.lower() in ['complete', 'completed', 'done']
    
    def mark_complete(self) -> None:
        """Mark task as complete."""
        self.status = "complete"
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert task to dictionary for JSON serialization."""
        return {
            'task_id': self.task_id,
            'title': self.title,
            'status': self.status,
            'assigned_to': self.assigned_to,
            'created_at': self.created_at
        }
    
    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Task':
        """Create Task instance from dictionary."""
        task = cls(data['title'], data['status'], data['assigned_to'], data['task_id'])
        task.created_at = data.get('created_at', datetime.now().isoformat())
        return task
    
    def __str__(self) -> str:
        assigned = f", Assigned to: {self.assigned_to}" if self.assigned_to else ""
        return f"Task(ID: {self.task_id}, Title: {self.title}, Status: {self.status}{assigned})"
    
    def __repr__(self) -> str:
        return self.__str__()