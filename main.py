"""
Project Management CLI Tool - Main Entry Point
A command-line interface for managing users, projects, and tasks.
"""

import sys
from services import ProjectManager
from cli import create_parser, CommandHandler


def main():
    """Main CLI entry point."""
    parser = create_parser()
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
    
    # Initialize project manager and command handler
    pm = ProjectManager()
    command_handler = CommandHandler(pm)
    
    try:
        # Route commands to appropriate handlers
        if args.command == 'user':
            command_handler.handle_user_commands(args, parser)
        elif args.command == 'project':
            command_handler.handle_project_commands(args, parser)
        elif args.command == 'task':
            command_handler.handle_task_commands(args, parser)
        else:
            parser.print_help()
    
    except KeyboardInterrupt:
        print("\n👋 Goodbye!")
        sys.exit(0)
    except Exception as e:
        print(f"❌ An error occurred: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()