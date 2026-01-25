#!/usr/bin/env python3
"""
GitHub Upload Helper Script
This script helps you set up Git and upload to GitHub
Run: python github_helper.py
"""

import subprocess
import sys
import os


def run_command(cmd, description=""):
    """Run a shell command and return success status"""
    print(f"\n{'='*60}")
    if description:
        print(f"📝 {description}")
    print(f"💻 Running: {cmd}")
    print('='*60)
    
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        
        if result.stdout:
            print(result.stdout)
        if result.stderr and "fatal" in result.stderr:
            print(f"❌ Error: {result.stderr}")
            return False
        elif result.stderr:
            print(result.stderr)
        
        return result.returncode == 0
    
    except Exception as e:
        print(f"❌ Error running command: {e}")
        return False


def check_git_installed():
    """Check if Git is installed"""
    print("\n🔍 Checking if Git is installed...")
    
    result = subprocess.run("git --version", shell=True, capture_output=True, text=True)
    
    if result.returncode == 0:
        print(f"✅ Git is installed: {result.stdout.strip()}")
        return True
    else:
        print("❌ Git is NOT installed!")
        print("📥 Download from: https://git-scm.com/download/win")
        return False


def check_git_configured():
    """Check if Git is configured"""
    print("\n🔍 Checking Git configuration...")
    
    result = subprocess.run("git config --global user.name", shell=True, capture_output=True, text=True)
    
    if result.stdout.strip():
        name = result.stdout.strip()
        result = subprocess.run("git config --global user.email", shell=True, capture_output=True, text=True)
        email = result.stdout.strip()
        print(f"✅ Git configured as: {name} <{email}>")
        return True
    else:
        print("❌ Git is NOT configured!")
        return False


def configure_git():
    """Configure Git with user info"""
    print("\n⚙️  Configuring Git...")
    
    name = input("Enter your name: ").strip()
    email = input("Enter your email: ").strip()
    
    if not name or not email:
        print("❌ Name and email are required!")
        return False
    
    cmd1 = f'git config --global user.name "{name}"'
    cmd2 = f'git config --global user.email "{email}"'
    
    success1 = run_command(cmd1, f"Setting name to: {name}")
    success2 = run_command(cmd2, f"Setting email to: {email}")
    
    if success1 and success2:
        print(f"\n✅ Git configured successfully!")
        return True
    
    return False


def init_git():
    """Initialize git in current directory"""
    return run_command("git init", "Initializing Git repository")


def check_git_status():
    """Check current git status"""
    return run_command("git status", "Checking Git status")


def add_files():
    """Add all files to git"""
    return run_command("git add .", "Adding all files to staging area")


def create_commit(message=""):
    """Create initial commit"""
    if not message:
        message = "Initial commit: Arabic NER project with improved notebooks and documentation"
    
    cmd = f'git commit -m "{message}"'
    return run_command(cmd, "Creating commit")


def add_remote(url=""):
    """Add remote repository"""
    if not url:
        url = input("Enter your GitHub repository URL: ").strip()
        if not url:
            print("❌ URL is required!")
            return False
    
    # Check if remote already exists
    result = subprocess.run("git remote get-url origin", shell=True, capture_output=True, text=True)
    if result.returncode == 0:
        print(f"⚠️  Remote 'origin' already exists: {result.stdout.strip()}")
        change = input("Change it? (y/n): ").strip().lower()
        if change == 'y':
            run_command("git remote remove origin", "Removing old remote")
        else:
            return True
    
    cmd = f'git remote add origin "{url}"'
    return run_command(cmd, f"Adding remote repository")


def set_main_branch():
    """Set main branch"""
    return run_command("git branch -M main", "Setting main branch")


def push_to_github():
    """Push to GitHub"""
    return run_command("git push -u origin main", "Pushing to GitHub")


def main():
    """Main flow"""
    print("""
╔════════════════════════════════════════════════════════════════╗
║                  GitHub Upload Helper Script                  ║
║                                                                ║
║          Upload your project to GitHub in 5 minutes!          ║
╚════════════════════════════════════════════════════════════════╝
    """)
    
    # Get project directory
    current_dir = os.getcwd()
    print(f"\n📁 Project directory: {current_dir}")
    
    # Check prerequisites
    if not check_git_installed():
        print("\n❌ Please install Git first: https://git-scm.com/download/win")
        return
    
    if not check_git_configured():
        print("\n⚙️  Need to configure Git first...")
        if not configure_git():
            return
    
    # Main workflow
    print("""
    
╔════════════════════════════════════════════════════════════════╗
║                     Upload to GitHub                          ║
╚════════════════════════════════════════════════════════════════╝
    """)
    
    # Initialize git
    if not os.path.exists(os.path.join(current_dir, '.git')):
        if not init_git():
            print("❌ Failed to initialize Git")
            return
    
    # Check status
    check_git_status()
    
    # Add files
    response = input("\n✅ Ready to add all files? (y/n): ").strip().lower()
    if response != 'y':
        print("❌ Cancelled")
        return
    
    if not add_files():
        print("⚠️  Warning: Some files may not have been added")
    
    # Check status again
    check_git_status()
    
    # Commit
    response = input("\n✅ Ready to create commit? (y/n): ").strip().lower()
    if response != 'y':
        print("❌ Cancelled")
        return
    
    if not create_commit():
        print("❌ Failed to create commit")
        return
    
    # Set main branch
    set_main_branch()
    
    # Add remote
    response = input("\n✅ Ready to add remote repository? (y/n): ").strip().lower()
    if response != 'y':
        print("❌ Cancelled")
        return
    
    if not add_remote():
        print("⚠️  Note: If remote already exists, you can proceed to push")
    
    # Push to GitHub
    response = input("\n✅ Ready to push to GitHub? (y/n): ").strip().lower()
    if response != 'y':
        print("❌ Cancelled")
        return
    
    if not push_to_github():
        print("\n⚠️  Push may have failed. Common issues:")
        print("  • Check your GitHub URL is correct")
        print("  • Check your internet connection")
        print("  • You may need to authenticate (enter your GitHub credentials)")
        print("\n💡 Try again with: git push -u origin main")
        return
    
    # Success!
    print("""
    
╔════════════════════════════════════════════════════════════════╗
║                      🎉 SUCCESS! 🎉                           ║
║                                                                ║
║  Your project is now on GitHub!                              ║
║                                                                ║
║  View it at:                                                  ║
║  https://github.com/YOUR-USERNAME/arabic-ner-project         ║
╚════════════════════════════════════════════════════════════════╝
    """)
    
    print("\n📝 Next time you make changes, just run:")
    print("   git add .")
    print("   git commit -m 'Your message'")
    print("   git push")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n❌ Script cancelled by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n\n❌ Error: {e}")
        sys.exit(1)
