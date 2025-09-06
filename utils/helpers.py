"""
Helper utility functions.
"""

from typing import List, Dict, Any
from datetime import datetime


def format_output(items: List[Any], item_type: str = "items") -> str:
    """
    Format a list of items for console output.
    
    Args:
        items: List of items to format
        item_type: Type description for the items
        
    Returns:
        Formatted string for console output
    """
    if not items:
        return f"No {item_type} found."
    
    output = [f"📋 {item_type.title()} ({len(items)}):"]
    for i, item in enumerate(items, 1):
        output.append(f"  {i}. {item}")
    
    return "\n".join(output)


def generate_report(data: Dict[str, Any]) -> str:
    """
    Generate a summary report from project data.
    
    Args:
        data: Dictionary containing users, projects, and tasks data
        
    Returns:
        Formatted report string
    """
    users = data.get('users', {})
    projects = data.get('projects', {})
    tasks = data.get('tasks', {})
    
    # Calculate statistics
    total_users = len(users)
    total_projects = len(projects)
    total_tasks = len(tasks)
    
    completed_tasks = sum(1 for task in tasks.values() if task.is_complete)
    pending_tasks = total_tasks - completed_tasks
    
    assigned_tasks = sum(1 for task in tasks.values() if task.assigned_to)
    unassigned_tasks = total_tasks - assigned_tasks
    
    # Generate report
    report = [
        "="*50,
        "PROJECT MANAGEMENT SYSTEM REPORT",
        "="*50,
        f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        "",
        "📊 SUMMARY STATISTICS",
        "-"*25,
        f"Total Users:      {total_users}",
        f"Total Projects:   {total_projects}",
        f"Total Tasks:      {total_tasks}",
        "",
        "📋 TASK BREAKDOWN",
        "-"*25,
        f"Completed Tasks:  {completed_tasks} ({(completed_tasks/total_tasks*100) if total_tasks else 0:.1f}%)",
        f"Pending Tasks:    {pending_tasks} ({(pending_tasks/total_tasks*100) if total_tasks else 0:.1f}%)",
        f"Assigned Tasks:   {assigned_tasks} ({(assigned_tasks/total_tasks*100) if total_tasks else 0:.1f}%)",
        f"Unassigned Tasks: {unassigned_tasks} ({(unassigned_tasks/total_tasks*100) if total_tasks else 0:.1f}%)",
        "",
    ]
    
    # Add user details if any exist
    if users:
        report.extend([
            "👥 USER DETAILS",
            "-"*25,
        ])
        for user in users.values():
            project_count = len(user.projects)
            user_tasks = [t for t in tasks.values() if t.assigned_to == user.user_id]
            task_count = len(user_tasks)
            completed_count = sum(1 for t in user_tasks if t.is_complete)
            
            report.append(f"• {user.name} ({user.email})")
            report.append(f"  Projects: {project_count}, Tasks: {task_count}, Completed: {completed_count}")
        report.append("")
    
    # Add project details if any exist
    if projects:
        report.extend([
            "📁 PROJECT DETAILS",
            "-"*25,
        ])
        for project in projects.values():
            task_count = len(project.tasks)
            contributor_count = len(project.contributors)
            project_tasks = [tasks[tid] for tid in project.tasks if tid in tasks]
            completed_count = sum(1 for t in project_tasks if t.is_complete)
            
            report.append(f"• {project.title} (Due: {project.due_date})")
            report.append(f"  Contributors: {contributor_count}, Tasks: {task_count}, Completed: {completed_count}")
        report.append("")
    
    report.extend([
        "="*50,
        "End of Report",
        "="*50
    ])
    
    return "\n".join(report)


def truncate_text(text: str, max_length: int = 50) -> str:
    """
    Truncate text to specified length with ellipsis.
    
    Args:
        text: Text to truncate
        max_length: Maximum length before truncation
        
    Returns:
        Truncated text with ellipsis if needed
    """
    if len(text) <= max_length:
        return text
    return text[:max_length-3] + "..."


def format_date(date_string: str, input_format: str = "%Y-%m-%d", output_format: str = "%B %d, %Y") -> str:
    """
    Format date string from one format to another.
    
    Args:
        date_string: Input date string
        input_format: Current date format
        output_format: Desired output format
        
    Returns:
        Formatted date string, or original if parsing fails
    """
    try:
        date_obj = datetime.strptime(date_string, input_format)
        return date_obj.strftime(output_format)
    except ValueError:
        return date_string


def get_progress_bar(completed: int, total: int, width: int = 20) -> str:
    """
    Generate a simple ASCII progress bar.
    
    Args:
        completed: Number of completed items
        total: Total number of items
        width: Width of the progress bar
        
    Returns:
        ASCII progress bar string
    """
    if total == 0:
        return "[" + " " * width + "] 0%"
    
    percentage = completed / total
    filled = int(percentage * width)
    bar = "█" * filled + "░" * (width - filled)
    
    return f"[{bar}] {percentage*100:.1f}%"