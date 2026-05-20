#!/usr/bin/env python
"""
Setup script for Pediatric AI System
Run this to automatically setup the project
"""

import os
import sys
import subprocess

def run_command(cmd, description):
    """Run a shell command and handle errors"""
    print(f"\n📦 {description}...")
    try:
        result = subprocess.run(cmd, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error: {e}")
        print(f"Output: {e.output}")
        return False

def main():
    print("🏥 Pediatric Disease Diagnostic AI System - Setup")
    print("=" * 50)

    # Check Python version
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher required")
        return

    # Create virtual environment if it doesn't exist
    if not os.path.exists('venv'):
        if not run_command('python -m venv venv', 'Creating virtual environment'):
            return

    # Activate virtual environment and install requirements
    if sys.platform == 'win32':
        pip_cmd = 'venv\Scripts\pip'
        python_cmd = 'venv\Scripts\python'
    else:
        pip_cmd = 'venv/bin/pip'
        python_cmd = 'venv/bin/python'

    run_command(f'{pip_cmd} install --upgrade pip', 'Upgrading pip')

    if not run_command(f'{pip_cmd} install -r requirements.txt', 'Installing dependencies'):
        return

    # Run migrations
    if not run_command(f'{python_cmd} manage.py makemigrations', 'Creating migrations'):
        return

    if not run_command(f'{python_cmd} manage.py migrate', 'Running migrations'):
        return

    # Create media directory
    os.makedirs('media/patient_images', exist_ok=True)

    print("\n" + "=" * 50)
    print("✅ Setup completed successfully!")
    print("\n🚀 To start the server, run:")
    if sys.platform == 'win32':
        print("   venv\Scripts\python manage.py runserver")
    else:
        print("   venv/bin/python manage.py runserver")
    print("\n🌐 Then open: http://127.0.0.1:8000")
    print("\n📊 Admin panel: http://127.0.0.1:8000/admin")

if __name__ == '__main__':
    main()
