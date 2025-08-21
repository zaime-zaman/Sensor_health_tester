@echo off
echo Building Kinect Scanner for Windows...
echo.

REM Check if PyInstaller is installed
python -m pip show pyinstaller >nul 2>&1
if %errorlevel% neq 0 (
    echo PyInstaller not found. Installing...
    python -m pip install pyinstaller
)

REM Build the executable
echo Building executable...
pyinstaller --onefile --windowed --name "KinectScanner" kinect_scanner_gui.py

echo.
echo Build complete!
echo Executable location: dist\KinectScanner.exe
pause