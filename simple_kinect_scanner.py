#!/usr/bin/env python3
"""
Simple Kinect v2 Device Scanner for macOS
Detects Kinect v2 devices by parsing system_profiler output.
"""

import subprocess
import re


def get_kinect_devices():
    """
    Scan for Kinect v2 devices and return their information.
    
    Returns:
        List of dictionaries containing device information
    """
    try:
        # Run system_profiler command
        result = subprocess.run(
            ['system_profiler', 'SPUSBDataType'],
            capture_output=True,
            text=True,
            check=True
        )
        
        usb_output = result.stdout
        kinect_devices = []
        
        # Split output into sections for each USB device
        sections = re.split(r'\n\s{4}[^\s].*?:', usb_output)
        
        for section in sections:
            # Check if this section contains Microsoft manufacturer
            if 'Manufacturer: Microsoft' in section or 'microsoft' in section.lower():
                device_info = {}
                
                # Extract device name (first line of section)
                name_match = re.search(r'^(.*?):', section)
                if name_match:
                    device_info['name'] = name_match.group(1).strip()
                
                # Extract manufacturer
                manufacturer_match = re.search(r'Manufacturer:\s*(.+)', section)
                if manufacturer_match:
                    device_info['manufacturer'] = manufacturer_match.group(1).strip()
                
                # Extract serial number
                serial_match = re.search(r'Serial Number:\s*(.+)', section)
                if serial_match:
                    device_info['serial_number'] = serial_match.group(1).strip()
                else:
                    device_info['serial_number'] = 'Not Available'
                
                # Extract speed
                speed_match = re.search(r'Speed:\s*(.+)', section)
                if speed_match:
                    speed_raw = speed_match.group(1).strip()
                    device_info['speed'] = format_speed(speed_raw)
                else:
                    device_info['speed'] = 'Unknown'
                
                # Extract Product ID
                product_match = re.search(r'Product ID:\s*(.+)', section)
                if product_match:
                    device_info['product_id'] = product_match.group(1).strip()
                
                # Extract Vendor ID
                vendor_match = re.search(r'Vendor ID:\s*(.+)', section)
                if vendor_match:
                    device_info['vendor_id'] = vendor_match.group(1).strip()
                
                # Check if this looks like a Kinect device
                if is_kinect_device(device_info):
                    kinect_devices.append(device_info)
        
        return kinect_devices
        
    except subprocess.CalledProcessError as e:
        print(f"Error running system_profiler: {e}")
        return []
    except FileNotFoundError:
        print("Error: This script requires macOS (system_profiler not found)")
        return []


def is_kinect_device(device_info):
    """
    Determine if a device is likely a Kinect v2 based on available information.
    
    Args:
        device_info: Dictionary containing device information
        
    Returns:
        Boolean indicating if device is likely a Kinect
    """
    name = device_info.get('name', '').lower()
    manufacturer = device_info.get('manufacturer', '').lower()
    
    # Check for Microsoft manufacturer
    if 'microsoft' not in manufacturer:
        return False
    
    # Check for Kinect-related keywords in device name
    kinect_keywords = ['kinect', 'xbox', 'sensor', 'nui']
    return any(keyword in name for keyword in kinect_keywords)


def format_speed(speed_str):
    """
    Format speed string to standardized format (Gbps).
    
    Args:
        speed_str: Raw speed string from system profiler
        
    Returns:
        Formatted speed string
    """
    if not speed_str:
        return "Unknown"
    
    # Look for numeric value and unit
    speed_match = re.search(r'(\d+\.?\d*)\s*(.*)', speed_str.lower())
    if speed_match:
        value, unit = speed_match.groups()
        value = float(value)
        
        if 'mb' in unit and 'mbit' not in unit:  # Megabytes per second
            return f"{value/1000:.1f} Gbps"
        elif 'gb' in unit:  # Already in Gigabytes
            return f"{value:.1f} Gbps"
        elif 'mbit' in unit:  # Megabits per second
            return f"{value/1000:.1f} Gbps"
        elif 'up to' in speed_str.lower():
            return speed_str  # Keep original format for "Up to" speeds
    
    return speed_str


def main():
    """Main function to scan and display Kinect devices."""
    print("🔍 Scanning for Kinect v2 devices...")
    print("=" * 50)
    
    devices = get_kinect_devices()
    
    if not devices:
        print("❌ No Kinect v2 devices found.")
        print("\n💡 Troubleshooting tips:")
        print("• Ensure Kinect v2 is connected via USB 3.0")
        print("• Check System Information → USB for Microsoft devices")
        print("• Try disconnecting and reconnecting the device")
        return
    
    print(f"✅ Found {len(devices)} Kinect v2 device(s):\n")
    
    for i, device in enumerate(devices, 1):
        print(f"📱 Device #{i}")
        print(f"   Name: {device.get('name', 'Unknown')}")
        print(f"   Manufacturer: {device.get('manufacturer', 'Unknown')}")
        print(f"   Serial Number: {device.get('serial_number', 'Not Available')}")
        print(f"   Speed: {device.get('speed', 'Unknown')}")
        print(f"   Product ID: {device.get('product_id', 'Unknown')}")
        print(f"   Vendor ID: {device.get('vendor_id', 'Unknown')}")
        print()
    
    print("✨ Scan completed!")


if __name__ == "__main__":
    main()
