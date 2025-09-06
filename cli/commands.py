"""
CLI command handlers for the Project Management CLI Tool.
"""

import argparse
from services import ProjectManager


class CommandHandler:
    """Handle CLI command execution."""
    
    def __init__(self, project_manager: ProjectManager):
        self.pm = project_manager
    
    def handle_user_commands(self, args: argparse.Namespace, parser: argparse.ArgumentParser) -> None:
        """Handle user-related commands."""
        if args.user_action == 'add':
            user = self.pm.add_user(args.name, args.email)
            print(f"✅ User created successfully: {user}")
        
        elif args.user_action == 'list':
            users = self.pm.list_users()
            if users:
                print("📋 Users:")
                for user in users:
                    print(f"  {user}")
            else:
                print("No users found.")
        
        elif args.user_action == 'update':
            if self.pm.update_user(args.id, args.name, args.email):
                print(f"✅ User {args.id} updated successfully.")
            else:
                print(f"❌ User {args.id} not found.")
        
        elif args.user_action == 'delete':
            if self.pm.delete_user(args.id):
                print(f"✅ User {args.id} deleted successfully.")
            else:
                print(f"❌ User {args.id} not found.")
        
        else:
            parser.print_help()
    
    def handle_project_commands(self, args: argparse.Namespace, parser: argparse.ArgumentParser) -> None:
        """Handle project-related commands."""
        if args.project_action == 'add':
            project = self.pm.add_project(args.title, args.description, args.due_date, args.user)
            if project:
                print(f"✅ Project created successfully: {project}")
            else:
                print(f"❌ User {args.user} not found.")
        
        elif args.project_action == 'list':
            projects = self.pm.list_projects(args.user)
            if projects:
                user_text = f" for user {args.user}" if args.user else ""
                print(f"📋 Projects{user_text}:")
                for project in projects:
                    print(f"  {project}")
            else:
                print("No projects found.")
        
        elif args.project_action == 'update':
            if self.pm.update_project(args.id, args.title, args.description, args.due_date):
                print(f"✅ Project {args.id} updated successfully.")
            else:
                print(f"❌ Project {args.id} not found.")
        
        elif args.project_action == 'delete':
            if self.pm.delete_project(args.id):
                print(f"✅ Project {args.id} deleted successfully.")
            else:
                print(f"❌ Project {args.id} not found.")
        
        elif args.project_action == 'add-user':
            if self.pm.add_user_to_project(args.user, args.project):
                print(f"✅ User {args.user} added to project {args.project}.")
            else:
                print(f"❌ User {args.user} or project {args.project} not found.")
        
        else:
            parser.print_help()
    
    def handle_task_commands(self, args: argparse.Namespace, parser: argparse.ArgumentParser) -> None:
        """Handle task-related commands."""
        if args.task_action == 'add':
            task = self.pm.add_task(args.title, args.project, args.assigned_to)
            if task:
                print(f"✅ Task created successfully: {task}")
            else:
                print(f"❌ Project {args.project} not found or invalid user assignment.")
        
        elif args.task_action == 'list':
            tasks = self.pm.list_tasks(args.project, args.user)
            if tasks:
                filter_text = ""
                if args.project:
                    filter_text = f" for project {args.project}"
                elif args.user:
                    filter_text = f" assigned to user {args.user}"
                print(f"📋 Tasks{filter_text}:")
                for task in tasks:
                    print(f"  {task}")
            else:
                print("No tasks found.")
        
        elif args.task_action == 'complete':
            if self.pm.complete_task(args.id):
                print(f"✅ Task {args.id} marked as complete.")
            else:
                print(f"❌ Task {args.id} not found.")
        
        elif args.task_action == 'update':
            if self.pm.update_task(args.id, args.title, args.status, args.assigned_to):
                print(f"✅ Task {args.id} updated successfully.")
            else:
                print(f"❌ Task {args.id} not found or invalid update parameters.")
        
        elif args.task_action == 'delete':
            if self.pm.delete_task(args.id):
                print(f"✅ Task {args.id} deleted successfully.")
            else:
                print(f"❌ Task {args.id} not found.")
        
        else:
            parser.print_help()