# Kinect v2 Device Detector for macOS

This project provides Python scripts to detect and analyze Kinect v2 devices connected to a macOS system using the `system_profiler SPUSBDataType` command.

## 📋 Requirements

- **macOS** (the scripts use the `system_profiler` command which is macOS-specific)
- **Python 3.6+**
- **USB 3.0 port** for optimal Kinect v2 performance
- **Kinect v2 device** connected via USB

## 📁 Files Overview

### 1. `simple_kinect_scanner.py` (Recommended)
The main script that scans for Kinect v2 devices and displays their information.

**Features:**
- Detects Kinect v2 devices by checking for Microsoft manufacturer
- Extracts serial numbers, speed, and other device details
- Formats speed information (converts to Gbps when applicable)
- User-friendly output with emojis and clear formatting

### 2. `kinect_detector.py` (Advanced)
A more comprehensive version with additional features like JSON report generation.

### 3. `test_kinect_detector.py`
Test suite that simulates device detection without requiring actual hardware or macOS.

## 🚀 Usage

### Quick Start (on macOS)

```bash
# Run the simple scanner
python3 simple_kinect_scanner.py
```

### Sample Output

```
🔍 Scanning for Kinect v2 devices...
==================================================
✅ Found 2 Kinect v2 device(s):

📱 Device #1
   Name: Microsoft Xbox NUI Sensor
   Manufacturer: Microsoft
   Serial Number: A00362A08982047A
   Speed: 5.0 Gbps
   Product ID: 0x02c4
   Vendor ID: 0x045e

📱 Device #2
   Name: Microsoft Xbox NUI Audio
   Manufacturer: Microsoft
   Serial Number: A00362A08982047A
   Speed: 0.5 Gbps
   Product ID: 0x02d8
   Vendor ID: 0x045e

✨ Scan completed!
```

### Running Tests

```bash
# Test the detection logic (works on any platform)
python3 test_kinect_detector.py
```

## 🔧 How It Works

1. **System Profiler**: The script executes `system_profiler SPUSBDataType` to get USB device information
2. **Filtering**: It filters devices by manufacturer (Microsoft) and device name patterns
3. **Parsing**: Extracts relevant information like serial number, speed, product ID, etc.
4. **Formatting**: Converts speed values to a standardized format (Gbps)

## 🎯 Kinect v2 Detection Criteria

The script identifies Kinect v2 devices by checking:
- **Manufacturer**: Must be "Microsoft"
- **Device Name**: Contains keywords like "kinect", "xbox", "sensor", or "nui"
- **Known Product IDs**: Matches common Kinect v2 USB identifiers

## 📊 Information Extracted

For each detected Kinect device, the script provides:
- **Device Name**: The USB device identifier
- **Manufacturer**: Should be "Microsoft" for Kinect devices
- **Serial Number**: Unique device identifier
- **Speed**: USB connection speed (formatted as Gbps)
- **Product ID**: USB product identifier
- **Vendor ID**: USB vendor identifier

## 🐛 Troubleshooting

### No Devices Found?

1. **Check Connection**: Ensure Kinect v2 is connected via USB 3.0
2. **System Information**: Open "System Information" → "USB" and look for Microsoft devices
3. **Reconnect**: Try disconnecting and reconnecting the device
4. **Permissions**: Ensure the terminal has necessary permissions

### Error Messages

- **"system_profiler command not found"**: You're not running on macOS
- **"Error running system_profiler"**: Permission or system issue

### Testing Without Hardware

Use the test script to verify the detection logic:

```bash
python3 test_kinect_detector.py
```

## 🔍 Manual USB Check

You can manually run the system command to see all USB devices:

```bash
system_profiler SPUSBDataType
```

Look for entries with:
- Manufacturer: Microsoft
- Names containing "Xbox", "NUI", "Kinect", or "Sensor"

## 📝 Example Use Cases

- **Development**: Check if Kinect SDK can access the devices
- **Diagnostics**: Verify device connectivity and performance
- **Multiple Devices**: Identify and differentiate between multiple Kinect sensors
- **Serial Tracking**: Keep track of device serial numbers for asset management

## 🔮 Future Enhancements

- Support for other Kinect versions (v1, Azure Kinect)
- Cross-platform support (Windows, Linux)
- Real-time device monitoring
- Integration with Kinect SDK status
- Device health monitoring

## 📄 License

This project is open source. Feel free to modify and distribute as needed.

---

**Note**: This script is specifically designed for macOS and Kinect v2 devices. For other platforms or Kinect versions, modifications would be needed.
