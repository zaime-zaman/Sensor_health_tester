#!/usr/bin/env python3
"""
Setup script to create a macOS app bundle for Kinect Scanner
"""

import os
import sys
import shutil
import subprocess
from pathlib import Path


APP_NAME = "Kinect Scanner"
BUNDLE_IDENTIFIER = "com.kinectscanner.app"
VERSION = "1.0.0"


def create_app_structure():
    """Create the macOS app bundle structure"""
    app_path = f"{APP_NAME}.app"
    
    # Remove existing app if present
    if os.path.exists(app_path):
        shutil.rmtree(app_path)
    
    # Create directory structure
    directories = [
        f"{app_path}/Contents",
        f"{app_path}/Contents/MacOS",
        f"{app_path}/Contents/Resources",
    ]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
    
    return app_path


def create_info_plist(app_path):
    """Create Info.plist file"""
    info_plist = f"""<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>CFBundleName</key>
    <string>{APP_NAME}</string>
    <key>CFBundleDisplayName</key>
    <string>{APP_NAME}</string>
    <key>CFBundleIdentifier</key>
    <string>{BUNDLE_IDENTIFIER}</string>
    <key>CFBundleVersion</key>
    <string>{VERSION}</string>
    <key>CFBundleShortVersionString</key>
    <string>{VERSION}</string>
    <key>CFBundleExecutable</key>
    <string>run_kinect_scanner</string>
    <key>CFBundleIconFile</key>
    <string>AppIcon</string>
    <key>LSMinimumSystemVersion</key>
    <string>10.11</string>
    <key>NSHighResolutionCapable</key>
    <true/>
</dict>
</plist>"""
    
    with open(f"{app_path}/Contents/Info.plist", "w") as f:
        f.write(info_plist)


def create_launcher_script(app_path):
    """Create the launcher script"""
    launcher_script = f"""#!/bin/bash
DIR="$( cd "$( dirname "${{BASH_SOURCE[0]}}" )" && pwd )"
cd "$DIR/../Resources"
/usr/bin/python3 kinect_scanner_gui.py
"""
    
    launcher_path = f"{app_path}/Contents/MacOS/run_kinect_scanner"
    with open(launcher_path, "w") as f:
        f.write(launcher_script)
    
    # Make it executable
    os.chmod(launcher_path, 0o755)


def copy_python_files(app_path):
    """Copy Python files to Resources directory"""
    resources_dir = f"{app_path}/Contents/Resources"
    
    # Copy main GUI file
    shutil.copy("kinect_scanner_gui.py", resources_dir)
    
    # Copy the scanner module if needed
    if os.path.exists("simple_kinect_scanner.py"):
        shutil.copy("simple_kinect_scanner.py", resources_dir)


def create_icon_placeholder(app_path):
    """Create a placeholder for the app icon"""
    icon_text = """This is a placeholder for the app icon.
To add a custom icon:
1. Create or obtain an icon in .icns format
2. Name it 'AppIcon.icns'
3. Place it in the Resources folder
"""
    
    with open(f"{app_path}/Contents/Resources/icon_placeholder.txt", "w") as f:
        f.write(icon_text)


def main():
    """Main function to build the app"""
    print(f"Building {APP_NAME} for macOS...")
    
    # Create app structure
    app_path = create_app_structure()
    print(f"✓ Created app structure: {app_path}")
    
    # Create Info.plist
    create_info_plist(app_path)
    print("✓ Created Info.plist")
    
    # Create launcher script
    create_launcher_script(app_path)
    print("✓ Created launcher script")
    
    # Copy Python files
    copy_python_files(app_path)
    print("✓ Copied Python files")
    
    # Create icon placeholder
    create_icon_placeholder(app_path)
    print("✓ Created icon placeholder")
    
    print(f"\n✅ Successfully created {APP_NAME}.app")
    print("\nTo use the app:")
    print(f"1. Copy '{APP_NAME}.app' to your macOS system")
    print("2. Double-click to run")
    print("\nOptional: Add a custom icon by placing 'AppIcon.icns' in the Resources folder")


if __name__ == "__main__":
    main()