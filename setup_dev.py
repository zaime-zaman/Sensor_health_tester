#!/usr/bin/env python3
"""
Developer Setup Script
Run this to set up the development environment
"""

import subprocess
import sys
import os


def install_requirements():
    """Install required Python packages"""
    print("📦 Installing required packages...")
    
    requirements = [
        'pyinstaller>=6.0.0',
    ]
    
    for package in requirements:
        subprocess.run([sys.executable, '-m', 'pip', 'install', package])
    
    print("✅ All packages installed")


def verify_files():
    """Verify all source files are present"""
    files = {
        'kinect_scanner_gui.py': 'GUI application',
        'simple_kinect_scanner.py': 'Scanner module',
        'kinect_detector.py': 'Detection class',
        'build_app.py': 'Build script',
    }
    
    print("\n📋 Checking files:")
    all_present = True
    
    for file, description in files.items():
        if os.path.exists(file):
            print(f"✅ {file} - {description}")
        else:
            print(f"❌ {file} - {description} (MISSING)")
            all_present = False
    
    return all_present


def main():
    print("🔧 Kinect Scanner Development Setup")
    print("=" * 40)
    
    # Install requirements
    install_requirements()
    
    # Verify files
    if verify_files():
        print("\n✅ Setup complete! You can now:")
        print("1. Run 'python build_app.py' to build the app")
        print("2. Run 'python kinect_scanner_gui.py' to test")
    else:
        print("\n❌ Some files are missing!")
    
    input("\nPress Enter to exit...")


if __name__ == "__main__":
    main()