#!/usr/bin/env python3
"""
Test script for Kinect detector - simulates macOS system_profiler output
This allows testing the Kinect detection logic without being on macOS.
"""

import json
from simple_kinect_scanner import format_speed, is_kinect_device


# Sample system_profiler output with Kinect v2 devices
SAMPLE_USB_OUTPUT = """
USB:

    USB 3.0 Bus:

      Host Controller Driver: AppleUSBXHCIPCI

        Microsoft Xbox NUI Sensor:

          Product ID: 0x02c4
          Vendor ID: 0x045e  (Microsoft Corporation)
          Version: 1.00
          Serial Number: A00362A08982047A
          Speed: Up to 5 Gb/s
          Manufacturer: Microsoft
          Location ID: 0x14200000 / 20
          Current Available (mA): 900
          Current Required (mA): 896
          Extra Operating Current (mA): 0

        Microsoft Xbox NUI Audio:

          Product ID: 0x02d8
          Vendor ID: 0x045e  (Microsoft Corporation)
          Version: 1.00
          Serial Number: A00362A08982047A
          Speed: Up to 480 Mb/s
          Manufacturer: Microsoft
          Location ID: 0x14210000 / 21
          Current Available (mA): 500
          Current Required (mA): 100
          Extra Operating Current (mA): 0

        USB2.0 Hub:

          Product ID: 0x0024
          Vendor ID: 0x05e3  (Genesys Logic, Inc.)
          Version: 6.54
          Speed: Up to 480 Mb/s
          Manufacturer: GenesysLogic
          Location ID: 0x14400000 / 22
          Current Available (mA): 500
          Current Required (mA): 100
          Extra Operating Current (mA): 0

    USB 2.0 Bus:

      Host Controller Driver: AppleUSBEHCIPCI

        FaceTime HD Camera (Built-in):

          Product ID: 0x8510
          Vendor ID: 0x05ac  (Apple Inc.)
          Version: 1.11
          Serial Number: CCGB7101DAJ6LLHX
          Speed: Up to 480 Mb/s
          Manufacturer: Apple Inc.
          Location ID: 0x1a110000 / 4
          Current Available (mA): 500
          Current Required (mA): 500
          Extra Operating Current (mA): 0

        Bluetooth USB Host Controller:

          Product ID: 0x8290
          Vendor ID: 0x05ac  (Apple Inc.)
          Version: 1.60
          Speed: Up to 12 Mb/s
          Manufacturer: Apple Inc.
          Location ID: 0x1a130000 / 5
          Current Available (mA): 500
          Current Required (mA): 0
          Extra Operating Current (mA): 0
"""


def test_kinect_detection():
    """Test the Kinect detection logic with sample data."""
    print("🧪 Testing Kinect Detection Logic")
    print("=" * 40)
    
    # Test device data
    test_devices = [
        {
            'name': 'Microsoft Xbox NUI Sensor',
            'manufacturer': 'Microsoft',
            'serial_number': 'A00362A08982047A',
            'speed': 'Up to 5 Gb/s',
            'product_id': '0x02c4',
            'vendor_id': '0x045e'
        },
        {
            'name': 'Microsoft Xbox NUI Audio',
            'manufacturer': 'Microsoft',
            'serial_number': 'A00362A08982047A',
            'speed': 'Up to 480 Mb/s',
            'product_id': '0x02d8',
            'vendor_id': '0x045e'
        },
        {
            'name': 'FaceTime HD Camera (Built-in)',
            'manufacturer': 'Apple Inc.',
            'serial_number': 'CCGB7101DAJ6LLHX',
            'speed': 'Up to 480 Mb/s',
            'product_id': '0x8510',
            'vendor_id': '0x05ac'
        }
    ]
    
    kinect_count = 0
    
    for i, device in enumerate(test_devices, 1):
        print(f"\n📱 Test Device #{i}: {device['name']}")
        
        # Test if it's identified as Kinect
        is_kinect = is_kinect_device(device)
        print(f"   Is Kinect: {'✅ YES' if is_kinect else '❌ NO'}")
        
        if is_kinect:
            kinect_count += 1
            print(f"   Manufacturer: {device['manufacturer']}")
            print(f"   Serial Number: {device['serial_number']}")
            print(f"   Speed: {format_speed(device['speed'])}")
            print(f"   Product ID: {device['product_id']}")
    
    print(f"\n📊 Summary: {kinect_count} Kinect devices detected out of {len(test_devices)} total devices")


def test_speed_formatting():
    """Test the speed formatting function."""
    print("\n🔧 Testing Speed Formatting")
    print("=" * 30)
    
    test_speeds = [
        "Up to 5 Gb/s",
        "Up to 480 Mb/s", 
        "Up to 12 Mb/s",
        "5000 Mb/s",
        "3.0 Gb/s",
        "",
        "Unknown"
    ]
    
    for speed in test_speeds:
        formatted = format_speed(speed)
        print(f"   '{speed}' → '{formatted}'")


def simulate_full_scan():
    """Simulate a full device scan with the sample output."""
    print("\n🔍 Simulating Full Device Scan")
    print("=" * 35)
    
    # This would be the actual parsing logic from the main scanner
    import re
    
    sections = re.split(r'\n\s{6}[^\s].*?:', SAMPLE_USB_OUTPUT)
    kinect_devices = []
    
    for section in sections:
        if 'Manufacturer: Microsoft' in section:
            device_info = {}
            
            # Extract information using regex
            name_match = re.search(r'(Microsoft.*?):', section)
            if name_match:
                device_info['name'] = name_match.group(1).strip()
            
            serial_match = re.search(r'Serial Number:\s*(.+)', section)
            if serial_match:
                device_info['serial_number'] = serial_match.group(1).strip()
            
            speed_match = re.search(r'Speed:\s*(.+)', section)
            if speed_match:
                device_info['speed'] = format_speed(speed_match.group(1).strip())
            
            product_match = re.search(r'Product ID:\s*(.+)', section)
            if product_match:
                device_info['product_id'] = product_match.group(1).strip()
            
            device_info['manufacturer'] = 'Microsoft'
            
            if is_kinect_device(device_info):
                kinect_devices.append(device_info)
    
    print(f"Found {len(kinect_devices)} Kinect device(s):")
    for i, device in enumerate(kinect_devices, 1):
        print(f"\n📱 Kinect Device #{i}")
        for key, value in device.items():
            print(f"   {key.replace('_', ' ').title()}: {value}")


def main():
    """Run all tests."""
    print("🧪 Kinect Detection Test Suite")
    print("=" * 50)
    
    test_kinect_detection()
    test_speed_formatting()
    simulate_full_scan()
    
    print("\n✅ All tests completed!")
    print("\n💡 To use the actual scanner on macOS, run:")
    print("   python3 simple_kinect_scanner.py")


if __name__ == "__main__":
    main()
