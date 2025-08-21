# Kinect v2 Device Scanner

A user-friendly desktop application for detecting Microsoft Kinect v2 devices without using the command line.

![Python](https://img.shields.io/badge/python-v3.6+-blue.svg)
![Platform](https://img.shields.io/badge/platform-macOS-lightgrey.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

## 🚀 Features

- ✅ Simple GUI interface - no command line needed
- 🔍 Automatic Kinect v2 device detection
- 📊 Displays device information (Manufacturer, Serial Number, Speed)
- 💾 Export scan results to JSON
- 🖱️ Click-based interface for non-technical users

## 📋 Requirements

- **Operating System**: macOS (device detection only works on macOS)
- **Python**: 3.6 or higher (for development)
- **End Users**: No requirements - standalone app provided

## 🎯 Quick Start for End Users

### macOS Users
1. Download `Kinect Scanner.app` from [Releases](https://github.com/YOUR_USERNAME/kinect-scanner/releases)
2. Double-click to run
3. If blocked by Gatekeeper: Right-click → Open → Open

### Windows Users
1. Download `KinectScanner.exe` from [Releases](https://github.com/YOUR_USERNAME/kinect-scanner/releases)
2. Double-click to run
3. Note: Device detection only works on macOS

## 💻 For Developers

### Setup Development Environment

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/kinect-scanner.git
cd kinect-scanner

# Install development dependencies
python3 -m pip install -r requirements.txt
```

### Building the Application

#### macOS
```bash
python3 setup_macos_app.py
```

#### Windows
```cmd
build_windows.bat
```

### Running from Source
```bash
python3 kinect_scanner_gui.py
```

## 📁 Project Structure

```
kinect-scanner/
├── kinect_scanner_gui.py    # Main GUI application
├── kinect_detector.py       # Device detection class
├── simple_kinect_scanner.py # CLI version
├── setup_macos_app.py       # macOS app builder
├── build_windows.bat        # Windows executable builder
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## 🔧 How It Works

1. Uses macOS `system_profiler` command to scan USB devices
2. Filters for Microsoft devices with Kinect-related keywords
3. Extracts device information (manufacturer, serial number, speed)
4. Displays results in a user-friendly GUI

## 📸 Screenshots

### Main Interface
```
┌─────────────────────────────────────┐
│     Kinect v2 Device Scanner        │
│                                     │
│  [Scan for Devices] [Export Report] │
│                                     │
│  ┌─────────────────────────────┐   │
│  │   Scan Results               │   │
│  └─────────────────────────────┘   │
└─────────────────────────────────────┘
```

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Microsoft Kinect v2 SDK documentation
- Python tkinter documentation
- PyInstaller for executable creation

## 📞 Support

- Create an [Issue](https://github.com/YOUR_USERNAME/kinect-scanner/issues) for bugs
- Check [Discussions](https://github.com/YOUR_USERNAME/kinect-scanner/discussions) for questions

---
Made with ❤️ for the Kinect community
