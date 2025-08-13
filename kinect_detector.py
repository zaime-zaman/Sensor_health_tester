#!/usr/bin/env python3
"""
Kinect v2 Device Detector for macOS
This script detects connected Kinect v2 devices by parsing USB device information
from the system_profiler command.
"""

import subprocess
import re
import json
from typing import List, Dict, Optional


class KinectDetector:
    """
    A class to detect and analyze Kinect v2 devices connected via USB.
    """
    
    def __init__(self):
        self.kinect_devices = []
        
    def run_system_profiler(self) -> str:
        """
        Execute the system_profiler SPUSBDataType command and return the output.
        
        Returns:
            str: The raw output from system_profiler command
            
        Raises:
            subprocess.CalledProcessError: If the command fails
        """
        try:
            # 'system_profiler SPUSBDataType' is a single command with an argument.
            # subprocess.run takes the command and its arguments as a list.
            result = subprocess.run(
            ['system_profiler', 'SPUSBDataType'],
            capture_output=True,
            text=True,
            check=True
            )
            return result.stdout
        except subprocess.CalledProcessError as e:
            print(f"Error running system_profiler: {e}")
            raise
        except FileNotFoundError:
            print("Error: system_profiler command not found. This script is designed for macOS.")
            raise
    
    def parse_usb_data(self, usb_data: str) -> List[Dict[str, str]]:
        """
        Parse the USB data output to extract device information.
        
        Args:
            usb_data (str): Raw output from system_profiler
            
        Returns:
            List[Dict[str, str]]: List of USB devices with their properties
        """
        devices = []
        current_device = {}
        indent_level = 0
        
        lines = usb_data.split('\n')
        
        for line in lines:
            # Skip empty lines
            if not line.strip():
                continue
                
            # Calculate indentation level
            stripped_line = line.lstrip()
            current_indent = len(line) - len(stripped_line)
            
            # Check if this is a device name line (ends with colon)
            if ':' in stripped_line and not any(key in stripped_line.lower() for key in ['manufacturer', 'product id', 'vendor id', 'version', 'serial number', 'speed', 'location id']):
                # If we have a current device, save it
                if current_device:
                    devices.append(current_device.copy())
                
                # Start new device
                device_name = stripped_line.rstrip(':').strip()
                current_device = {'device_name': device_name}
                indent_level = current_indent
                
            # Parse device properties
            elif ':' in stripped_line and current_device:
                key, value = stripped_line.split(':', 1)
                key = key.strip().lower()
                value = value.strip()
                
                # Only extract manufacturer, serial number, and speed for Microsoft devices
                property_mapping = {
                    'manufacturer': 'manufacturer',
                    'serial number': 'serial_number',
                    'speed': 'speed'
                }
                # Store manufacturer, serial number, and speed
                if key in property_mapping:
                    current_device[property_mapping[key]] = value
        
        # Don't forget the last device
        if current_device:
            devices.append(current_device)
            
        return devices
    
    def is_kinect_device(self, device: Dict[str, str]) -> bool:
        """
        Determine if a USB device is a Kinect v2 device.
        
        Args:
            device (Dict[str, str]): Device information dictionary
            
        Returns:
            bool: True if the device is identified as a Kinect v2
        """
        # Check manufacturer
        manufacturer = device.get('manufacturer', '').lower()
        device_name = device.get('device_name', '').lower()
        
        # Look for Microsoft manufacturer and Kinect-related keywords
        is_microsoft = 'microsoft' in manufacturer
        is_kinect = any(keyword in device_name for keyword in ['kinect', 'xbox', 'sensor'])
        
        # Additional check for known Kinect v2 product IDs
        product_id = device.get('product_id', '').lower()
        known_kinect_ids = ['0x02c4', '0x02d8', '0x02d9', '0x02da', '0x02db']  # Common Kinect v2 product IDs
        
        return (is_microsoft and is_kinect) or any(pid in product_id for pid in known_kinect_ids)
    
    def detect_kinect_devices(self) -> List[Dict[str, str]]:
        """
        Main method to detect all Kinect v2 devices.
        
        Returns:
            List[Dict[str, str]]: List of detected Kinect devices with their information
        """
        try:
            # Get USB device data
            usb_data = self.run_system_profiler()
            
            # Parse the data
            all_devices = self.parse_usb_data(usb_data)
            
            # Filter for Kinect devices
            self.kinect_devices = [device for device in all_devices if self.is_kinect_device(device)]
            
            return self.kinect_devices
            
        except Exception as e:
            print(f"Error detecting Kinect devices: {e}")
            return []
    
    def format_speed(self, speed_str: str) -> str:
        """
        Format the speed string to a more readable format.
        
        Args:
            speed_str (str): Raw speed string from system profiler
            
        Returns:
            str: Formatted speed string
        """
        if not speed_str:
            return "Unknown"
            
        # Extract speed value and convert to Gbps if needed
        speed_match = re.search(r'(\d+\.?\d*)\s*(.*)', speed_str.lower())
        if speed_match:
            value, unit = speed_match.groups()
            value = float(value)
            
            if 'mb' in unit:
                return f"{value/1000:.1f} Gbps"
            elif 'gb' in unit:
                return f"{value:.1f} Gbps"
            else:
                return speed_str
        
        return speed_str
    
    def print_device_info(self, device: Dict[str, str], index: int):
        """
        Print formatted information about a single Kinect device.
        Only prints manufacturer, serial number, and speed for Microsoft devices.
        
        Args:
            device (Dict[str, str]): Device information
            index (int): Device index number
        """
        print(f"\n--- Kinect Device #{index + 1} ---")
        manufacturer = device.get('manufacturer', 'Unknown')
        print(f"Manufacturer: {manufacturer}")
        if manufacturer.lower() == 'microsoft':
            print(f"Serial Number: {device.get('serial_number', 'Not Available')}")
            print(f"Speed: {self.format_speed(device.get('speed', ''))}")
    def generate_report(self) -> Dict:
        """
        Generate a comprehensive report of detected Kinect devices.
        
        Returns:
            Dict: Report containing device count and details
        """
        try:
            timestamp = subprocess.run(['date'], capture_output=True, text=True).stdout.strip()
        except (subprocess.CalledProcessError, FileNotFoundError):
            import datetime
            timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        report = {
            'device_count': len(self.kinect_devices),
            'devices': [],
            'timestamp': timestamp
        }
        
        for i, device in enumerate(self.kinect_devices):
            # Only include manufacturer, serial number, and speed for Microsoft devices
            manufacturer = device.get('manufacturer', 'Unknown')
            device_info = {
                'index': i + 1,
                'manufacturer': manufacturer,
            }
            if manufacturer.lower() == 'microsoft':
                device_info['serial_number'] = device.get('serial_number', 'Not Available')
                device_info['speed'] = self.format_speed(device.get('speed', ''))
            report['devices'].append(device_info)
        
        return report


def main():
    """
    Main function to run the Kinect detector.
    """
    print("Kinect v2 Device Detector for macOS")
    print("=" * 40)
    
    detector = KinectDetector()
    
    print("Scanning for Kinect v2 devices...")
    kinect_devices = detector.detect_kinect_devices()
    
    if not kinect_devices:
        print("\nNo Kinect v2 devices found.")
        print("\nTroubleshooting:")
        print("1. Make sure your Kinect v2 is properly connected via USB 3.0")
        print("2. Check if the device appears in System Information > USB")
        print("3. Try reconnecting the device")
        return
    
    print(f"\nFound {len(kinect_devices)} Kinect v2 device(s):")
    
    # Print detailed information for each device
    for i, device in enumerate(kinect_devices):
        detector.print_device_info(device, i)
    
    # Generate and save report
    report = detector.generate_report()
    
    # Optionally save report to JSON file
    try:
        with open('kinect_devices_report.json', 'w') as f:
            json.dump(report, f, indent=2)
        print(f"\nDetailed report saved to: kinect_devices_report.json")
    except Exception as e:
        print(f"\nNote: Could not save report file: {e}")
    
    print("\nScan completed!")


if __name__ == "__main__":
    main()
