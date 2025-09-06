"""
CLI argument parser configuration.
"""

import argparse


def create_parser() -> argparse.ArgumentParser:
    """Create and configure argument parser."""
    parser = argparse.ArgumentParser(
        description="Project Management CLI Tool",
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # User commands
    user_parser = subparsers.add_parser('user', help='User management commands')
    user_subparsers = user_parser.add_subparsers(dest='user_action')
    
    # Add user
    add_user_parser = user_subparsers.add_parser('add', help='Add a new user')
    add_user_parser.add_argument('--name', required=True, help='User name')
    add_user_parser.add_argument('--email', required=True, help='User email')
    
    # List users
    user_subparsers.add_parser('list', help='List all users')
    
    # Update user
    update_user_parser = user_subparsers.add_parser('update', help='Update user information')
    update_user_parser.add_argument('--id', type=int, required=True, help='User ID')
    update_user_parser.add_argument('--name', help='New name')
    update_user_parser.add_argument('--email', help='New email')
    
    # Delete user
    delete_user_parser = user_subparsers.add_parser('delete', help='Delete a user')
    delete_user_parser.add_argument('--id', type=int, required=True, help='User ID')
    
    # Project commands
    project_parser = subparsers.add_parser('project', help='Project management commands')
    project_subparsers = project_parser.add_subparsers(dest='project_action')
    
    # Add project
    add_project_parser = project_subparsers.add_parser('add', help='Add a new project')
    add_project_parser.add_argument('--user', type=int, required=True, help='User ID')
    add_project_parser.add_argument('--title', required=True, help='Project title')
    add_project_parser.add_argument('--description', required=True, help='Project description')
    add_project_parser.add_argument('--due-date', required=True, help='Due date (YYYY-MM-DD)')
    
    # List projects
    list_projects_parser = project_subparsers.add_parser('list', help='List projects')
    list_projects_parser.add_argument('--user', type=int, help='Filter by user ID')
    
    # Update project
    update_project_parser = project_subparsers.add_parser('update', help='Update project')
    update_project_parser.add_argument('--id', type=int, required=True, help='Project ID')
    update_project_parser.add_argument('--title', help='New title')
    update_project_parser.add_argument('--description', help='New description')
    update_project_parser.add_argument('--due-date', help='New due date')
    
    # Delete project
    delete_project_parser = project_subparsers.add_parser('delete', help='Delete a project')
    delete_project_parser.add_argument('--id', type=int, required=True, help='Project ID')
    
    # Add user to project
    add_user_to_project_parser = project_subparsers.add_parser('add-user', help='Add user to project')
    add_user_to_project_parser.add_argument('--user', type=int, required=True, help='User ID')
    add_user_to_project_parser.add_argument('--project', type=int, required=True, help='Project ID')
    
    # Task commands
    task_parser = subparsers.add_parser('task', help='Task management commands')
    task_subparsers = task_parser.add_subparsers(dest='task_action')
    
    # Add task
    add_task_parser = task_subparsers.add_parser('add', help='Add a new task')
    add_task_parser.add_argument('--project', type=int, required=True, help='Project ID')
    add_task_parser.add_argument('--title', required=True, help='Task title')
    add_task_parser.add_argument('--assigned-to', type=int, help='Assign to user ID')
    
    # List tasks
    list_tasks_parser = task_subparsers.add_parser('list', help='List tasks')
    list_tasks_parser.add_argument('--project', type=int, help='Filter by project ID')
    list_tasks_parser.add_argument('--user', type=int, help='Filter by assigned user ID')
    
    # Complete task
    complete_task_parser = task_subparsers.add_parser('complete', help='Mark task as complete')
    complete_task_parser.add_argument('--id', type=int, required=True, help='Task ID')
    
    # Update task
    update_task_parser = task_subparsers.add_parser('update', help='Update task')
    update_task_parser.add_argument('--id', type=int, required=True, help='Task ID')
    update_task_parser.add_argument('--title', help='New title')
    update_task_parser.add_argument('--status', help='New status')
    update_task_parser.add_argument('--assigned-to', type=int, help='Assign to user (0 to unassign)')
    
    # Delete task
    delete_task_parser = task_subparsers.add_parser('delete', help='Delete a task')
    delete_task_parser.add_argument('--id', type=int, required=True, help='Task ID')
    
    return parser