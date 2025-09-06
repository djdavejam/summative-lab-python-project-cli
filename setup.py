"""
Setup script for Project Management CLI Tool
"""

import os
import sys
from pathlib import Path


def create_directory_structure():
    """Create necessary directories."""
    directories = ['data', 'tests', 'docs']
    
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
        print(f"✅ Created directory: {directory}/")


def check_python_version():
    """Check if Python version is compatible."""
    if sys.version_info < (3, 7):
        print("❌ Python 3.7 or higher is required.")
        print(f"Current version: {sys.version}")
        return False
    else:
        print(f"✅ Python version check passed: {sys.version}")
        return True


def install_dependencies():
    """Install required dependencies."""
    try:
        import subprocess
        
        print("📦 Installing dependencies...")
        
        # Check if requirements.txt exists
        if Path("requirements.txt").exists():
            result = subprocess.run(
                [sys.executable, "-m", "pip", "install", "-r", "requirements.txt"],
                capture_output=True,
                text=True
            )
            
            if result.returncode == 0:
                print("✅ Dependencies installed successfully")
                return True
            else:
                print(f"❌ Error installing dependencies: {result.stderr}")
                return False
        else:
            print("⚠️  requirements.txt not found. Installing core dependencies...")
            # Install basic dependencies manually
            basic_deps = ["pytest", "pytest-cov"]
            for dep in basic_deps:
                result = subprocess.run(
                    [sys.executable, "-m", "pip", "install", dep],
                    capture_output=True,
                    text=True
                )
                if result.returncode == 0:
                    print(f"✅ Installed {dep}")
                else:
                    print(f"⚠️  Could not install {dep}")
            return True
            
    except Exception as e:
        print(f"❌ Error during dependency installation: {e}")
        return False


def make_executable():
    """Make main.py executable on Unix systems."""
    if os.name != 'nt':  # Not Windows
        try:
            import stat
            main_py = Path("main.py")
            if main_py.exists():
                # Add execute permission for owner
                current_permissions = main_py.stat().st_mode
                main_py.chmod(current_permissions | stat.S_IEXEC)
                print("✅ Made main.py executable")
            else:
                print("⚠️  main.py not found - cannot make executable")
        except Exception as e:
            print(f"⚠️  Could not make main.py executable: {e}")


def run_initial_tests():
    """Run initial tests to verify setup."""
    try:
        print("🧪 Running initial tests...")
        
        # Import main module to check for syntax errors
        try:
            import main
            print("✅ Main module imports successfully")
        except ImportError as e:
            print(f"❌ Error importing main module: {e}")
            return False
        
        # Try to create a ProjectManager instance
        try:
            pm = main.ProjectManager("test_data")
            print("✅ ProjectManager creates successfully")
            
            # Clean up test directory
            import shutil
            if Path("test_data").exists():
                shutil.rmtree("test_data")
                
        except Exception as e:
            print(f"❌ Error creating ProjectManager: {e}")
            return False
        
        # Run unit tests if available
        if Path("test_project_manager.py").exists():
            import subprocess
            result = subprocess.run(
                [sys.executable, "test_project_manager.py"],
                capture_output=True,
                text=True
            )
            
            if result.returncode == 0:
                print("✅ Unit tests passed")
                return True
            else:
                print(f"⚠️  Some unit tests failed: {result.stderr}")
                return True  # Don't fail setup for test failures
        else:
            print("⚠️  test_project_manager.py not found - skipping unit tests")
            return True
            
    except Exception as e:
        print(f"❌ Error during testing: {e}")
        return False


def create_sample_data():
    """Create sample data for demonstration."""
    try:
        print("📝 Creating sample data...")
        
        import main
        pm = main.ProjectManager()
        
        # Create sample users
        user1 = pm.add_user("Alice Johnson", "alice@company.com")
        user2 = pm.add_user("Bob Smith", "bob@company.com")
        user3 = pm.add_user("Carol Williams", "carol@company.com")
        
        # Create sample projects
        project1 = pm.add_project(
            "Website Redesign", 
            "Complete redesign of company website with modern UI/UX", 
            "2024-12-31", 
            user1.user_id
        )
        
        project2 = pm.add_project(
            "Mobile App Development", 
            "Develop cross-platform mobile application", 
            "2025-03-15", 
            user2.user_id
        )
        
        # Add users to projects
        pm.add_user_to_project(user2.user_id, project1.project_id)
        pm.add_user_to_project(user3.user_id, project1.project_id)
        pm.add_user_to_project(user1.user_id, project2.project_id)
        
        # Create sample tasks
        pm.add_task("Design homepage mockup", project1.project_id, user1.user_id)
        pm.add_task("Implement responsive navigation", project1.project_id, user2.user_id)
        pm.add_task("Create user authentication system", project1.project_id, user3.user_id)
        pm.add_task("Setup development environment", project1.project_id)
        
        pm.add_task("Design app wireframes", project2.project_id, user1.user_id)
        pm.add_task("Implement core functionality", project2.project_id, user2.user_id)
        pm.add_task("Testing and QA", project2.project_id)
        
        print("✅ Sample data created successfully")
        print(f"   - Created {len(pm.users)} users")
        print(f"   - Created {len(pm.projects)} projects")
        print(f"   - Created {len(pm.tasks)} tasks")
        
        return True
        
    except Exception as e:
        print(f"❌ Error creating sample data: {e}")
        return False


def display_usage_examples():
    """Display usage examples."""
    print("\n" + "="*60)
    print("🚀 SETUP COMPLETE! Here are some example commands:")
    print("="*60)
    
    examples = [
        ("List all users:", "python main.py user list"),
        ("List all projects:", "python main.py project list"),
        ("List all tasks:", "python main.py task list"),
        ("Add a new user:", "python main.py user add --name 'John Doe' --email 'john@example.com'"),
        ("Create a project:", "python main.py project add --user [USER_ID] --title 'New Project' --description 'Description' --due-date '2024-12-31'"),
        ("Add a task:", "python main.py task add --project [PROJECT_ID] --title 'New Task'"),
        ("Get help:", "python main.py --help"),
        ("Run tests:", "python test_project_manager.py")
    ]
    
    for description, command in examples:
        print(f"\n{description}")
        print(f"  {command}")
    
    print("\n" + "="*60)
    print("📚 For more information, see README.md")
    print("🐛 If you encounter issues, check the troubleshooting section")
    print("="*60)


def main():
    """Main setup function."""
    print("🔧 Setting up Project Management CLI Tool...")
    print("="*50)
    
    success = True
    
    # Check Python version
    if not check_python_version():
        return False
    
    # Create directory structure
    print("\n📁 Creating directory structure...")
    create_directory_structure()
    
    # Install dependencies
    print("\n📦 Installing dependencies...")
    if not install_dependencies():
        success = False
    
    # Make executable (Unix systems)
    print("\n🔨 Setting permissions...")
    make_executable()
    
    # Run initial tests
    print("\n🧪 Running verification tests...")
    if not run_initial_tests():
        success = False
    
    # Create sample data
    print("\n📝 Setting up sample data...")
    create_sample = input("Create sample data for demonstration? (y/n): ").lower().strip()
    if create_sample in ['y', 'yes']:
        create_sample_data()
    
    # Display results
    print("\n" + "="*50)
    if success:
        print("✅ Setup completed successfully!")
        display_usage_examples()
    else:
        print("⚠️  Setup completed with some warnings.")
        print("The application should still work, but you may want to check the errors above.")
        display_usage_examples()
    
    return success


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Setup cancelled by user.")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error during setup: {e}")
        sys.exit(1)