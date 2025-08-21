# Kinect Scanner GUI Application

A user-friendly desktop application for detecting Kinect v2 devices without using the command line.

## Features

- 🖱️ Simple point-and-click interface
- 🔍 Automatic device detection
- 📊 Clear display of device information
- 💾 Export scan results to JSON
- 🚀 No command line required

## Installation

### For macOS Users

1. Run the setup script to create the app:
   ```bash
   python3 setup_macos_app.py
   ```

2. Copy `Kinect Scanner.app` to your Applications folder

3. Double-click to run!

### For Windows Users (Testing Only)

Since the scanner uses macOS-specific commands, Windows users can only view the GUI:

1. Install PyInstaller:
   ```cmd
   pip install pyinstaller
   ```

2. Build the executable:
   ```cmd
   build_windows.bat
   ```

3. Find the executable in the `dist` folder

## Usage

1. **Connect your Kinect v2** device via USB 3.0

2. **Launch the application** by double-clicking the app icon

3. **Click "Scan for Devices"** to detect connected Kinect devices

4. **View the results** in the main window

5. **Export results** (optional) by clicking "Export Report"

## Building from Source

### Prerequisites

- Python 3.6 or higher
- macOS (for device detection functionality)
- tkinter (included with Python)

### Running from source

```bash
python3 kinect_scanner_gui.py
```

## Troubleshooting

- **"No devices found"**: Ensure Kinect is connected to USB 3.0 port
- **"macOS required"**: The scanner only works on macOS systems
- **App won't open**: Right-click and select "Open" to bypass Gatekeeper

## Creating a Custom Icon

1. Create a 1024x1024 PNG image
2. Convert to .icns format (use Icon Composer or online tools)
3. Name it `AppIcon.icns`
4. Place in the app's Resources folder