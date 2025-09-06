"""
Validation utility functions.
"""

import re
from datetime import datetime
from typing import Optional


def validate_email(email: str) -> bool:
    """
    Validate email address format.
    
    Args:
        email: Email address to validate
        
    Returns:
        True if email format is valid, False otherwise
    """
    if not email:
        return False
    
    # Basic email regex pattern
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))


def validate_date(date_string: str, format_string: str = "%Y-%m-%d") -> bool:
    """
    Validate date string format.
    
    Args:
        date_string: Date string to validate
        format_string: Expected date format (default: YYYY-MM-DD)
        
    Returns:
        True if date format is valid, False otherwise
    """
    if not date_string:
        return False
    
    try:
        datetime.strptime(date_string, format_string)
        return True
    except ValueError:
        return False


def validate_user_name(name: str) -> Optional[str]:
    """
    Validate and sanitize user name.
    
    Args:
        name: User name to validate
        
    Returns:
        Sanitized name if valid, None if invalid
    """
    if not name or not name.strip():
        return None
    
    # Remove extra whitespace and validate length
    sanitized = name.strip()
    if len(sanitized) < 2 or len(sanitized) > 100:
        return None
    
    # Check for valid characters (letters, spaces, common punctuation)
    if not re.match(r'^[a-zA-Z\s\.\-\']+$', sanitized):
        return None
    
    return sanitized


def validate_project_title(title: str) -> Optional[str]:
    """
    Validate and sanitize project title.
    
    Args:
        title: Project title to validate
        
    Returns:
        Sanitized title if valid, None if invalid
    """
    if not title or not title.strip():
        return None
    
    # Remove extra whitespace and validate length
    sanitized = title.strip()
    if len(sanitized) < 3 or len(sanitized) > 200:
        return None
    
    return sanitized


def validate_task_title(title: str) -> Optional[str]:
    """
    Validate and sanitize task title.
    
    Args:
        title: Task title to validate
        
    Returns:
        Sanitized title if valid, None if invalid
    """
    if not title or not title.strip():
        return None
    
    # Remove extra whitespace and validate length
    sanitized = title.strip()
    if len(sanitized) < 2 or len(sanitized) > 150:
        return None
    
    return sanitized


def validate_task_status(status: str) -> Optional[str]:
    """
    Validate task status value.
    
    Args:
        status: Task status to validate
        
    Returns:
        Valid status if acceptable, None if invalid
    """
    if not status:
        return None
    
    valid_statuses = {
        'pending', 'in-progress', 'in_progress', 'complete', 
        'completed', 'done', 'cancelled', 'canceled', 'blocked'
    }
    
    normalized = status.lower().strip()
    return normalized if normalized in valid_statuses else None