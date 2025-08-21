#!/usr/bin/env python3
"""
Kinect v2 Device Scanner GUI Application
A user-friendly interface for detecting Kinect v2 devices
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import subprocess
import re
import json
import threading
from datetime import datetime
import platform
import sys
import os


class KinectScannerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Kinect v2 Device Scanner")
        self.root.geometry("800x600")
        
        # Set icon if available
        try:
            if platform.system() == "Windows":
                self.root.iconbitmap(default='icon.ico')
        except:
            pass
        
        # Create main frame
        main_frame = ttk.Frame(root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        root.columnconfigure(0, weight=1)
        root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(2, weight=1)
        
        # Title
        title_label = ttk.Label(main_frame, text="Kinect v2 Device Scanner", 
                               font=('Helvetica', 16, 'bold'))
        title_label.grid(row=0, column=0, pady=(0, 10))
        
        # Control frame
        control_frame = ttk.Frame(main_frame)
        control_frame.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=10)
        
        # Scan button
        self.scan_button = ttk.Button(control_frame, text="Scan for Devices", 
                                     command=self.scan_devices, width=20)
        self.scan_button.pack(side=tk.LEFT, padx=5)
        
        # Export button
        self.export_button = ttk.Button(control_frame, text="Export Report", 
                                       command=self.export_report, width=20)
        self.export_button.pack(side=tk.LEFT, padx=5)
        self.export_button.state(['disabled'])
        
        # Clear button
        self.clear_button = ttk.Button(control_frame, text="Clear", 
                                      command=self.clear_output, width=10)
        self.clear_button.pack(side=tk.LEFT, padx=5)
        
        # Status label
        self.status_label = ttk.Label(control_frame, text="Ready to scan")
        self.status_label.pack(side=tk.RIGHT, padx=5)
        
        # Output text area
        output_frame = ttk.LabelFrame(main_frame, text="Scan Results", padding="5")
        output_frame.grid(row=2, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=10)
        output_frame.columnconfigure(0, weight=1)
        output_frame.rowconfigure(0, weight=1)
        
        self.output_text = scrolledtext.ScrolledText(output_frame, wrap=tk.WORD, 
                                                     width=80, height=20)
        self.output_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure text tags for formatting
        self.output_text.tag_configure("header", font=('Helvetica', 12, 'bold'))
        self.output_text.tag_configure("device", font=('Helvetica', 11, 'bold'), 
                                      foreground="blue")
        self.output_text.tag_configure("success", foreground="green")
        self.output_text.tag_configure("error", foreground="red")
        self.output_text.tag_configure("info", foreground="gray")
        
        # Store scan results
        self.scan_results = []
        
    def scan_devices(self):
        """Start device scanning in a separate thread"""
        self.scan_button.state(['disabled'])
        self.export_button.state(['disabled'])
        self.status_label.config(text="Scanning...")
        self.clear_output()
        
        # Run scan in separate thread to prevent GUI freezing
        thread = threading.Thread(target=self._perform_scan)
        thread.daemon = True
        thread.start()
    
    def _perform_scan(self):
        """Perform the actual device scan"""
        try:
            # Check if we're on macOS
            if platform.system() != "Darwin":
                self.root.after(0, self._show_platform_error)
                return
            
            # Run system_profiler command
            result = subprocess.run(
                ['system_profiler', 'SPUSBDataType'],
                capture_output=True,
                text=True,
                check=True
            )
            
            usb_output = result.stdout
            kinect_devices = []
            
            # Parse USB output
            sections = re.split(r'\n\s{4}[^\s].*?:', usb_output)
            
            for section in sections:
                if 'Manufacturer: Microsoft' in section or 'microsoft' in section.lower():
                    device_info = self._parse_device_section(section)
                    if self._is_kinect_device(device_info):
                        kinect_devices.append(device_info)
            
            # Update GUI with results
            self.root.after(0, self._display_results, kinect_devices)
            
        except subprocess.CalledProcessError as e:
            self.root.after(0, self._show_error, f"Error running system_profiler: {e}")
        except FileNotFoundError:
            self.root.after(0, self._show_platform_error)
        except Exception as e:
            self.root.after(0, self._show_error, f"Unexpected error: {e}")
    
    def _parse_device_section(self, section):
        """Parse a device section from system_profiler output"""
        device_info = {}
        
        # Extract device name
        name_match = re.search(r'^(.*?):', section)
        if name_match:
            device_info['name'] = name_match.group(1).strip()
        
        # Extract other fields
        fields = {
            'manufacturer': r'Manufacturer:\s*(.+)',
            'serial_number': r'Serial Number:\s*(.+)',
            'speed': r'Speed:\s*(.+)',
            'product_id': r'Product ID:\s*(.+)',
            'vendor_id': r'Vendor ID:\s*(.+)'
        }
        
        for field, pattern in fields.items():
            match = re.search(pattern, section)
            if match:
                value = match.group(1).strip()
                if field == 'speed':
                    value = self._format_speed(value)
                device_info[field] = value
            else:
                device_info[field] = 'Not Available'
        
        return device_info
    
    def _is_kinect_device(self, device_info):
        """Check if device is a Kinect"""
        name = device_info.get('name', '').lower()
        manufacturer = device_info.get('manufacturer', '').lower()
        
        if 'microsoft' not in manufacturer:
            return False
        
        kinect_keywords = ['kinect', 'xbox', 'sensor', 'nui']
        return any(keyword in name for keyword in kinect_keywords)
    
    def _format_speed(self, speed_str):
        """Format speed string"""
        if not speed_str:
            return "Unknown"
        
        speed_match = re.search(r'(\d+\.?\d*)\s*(.*)', speed_str.lower())
        if speed_match:
            value, unit = speed_match.groups()
            value = float(value)
            
            if 'mb' in unit and 'mbit' not in unit:
                return f"{value/1000:.1f} Gbps"
            elif 'gb' in unit:
                return f"{value:.1f} Gbps"
            elif 'mbit' in unit:
                return f"{value/1000:.1f} Gbps"
        
        return speed_str
    
    def _display_results(self, devices):
        """Display scan results in the GUI"""
        self.scan_results = devices
        
        if not devices:
            self.output_text.insert(tk.END, "No Kinect v2 devices found.\n\n", "error")
            self.output_text.insert(tk.END, "Troubleshooting tips:\n", "header")
            self.output_text.insert(tk.END, "• Ensure Kinect v2 is connected via USB 3.0\n")
            self.output_text.insert(tk.END, "• Check System Information → USB for Microsoft devices\n")
            self.output_text.insert(tk.END, "• Try disconnecting and reconnecting the device\n")
            self.status_label.config(text="No devices found")
        else:
            self.output_text.insert(tk.END, f"Found {len(devices)} Kinect v2 device(s)\n\n", "success")
            
            for i, device in enumerate(devices, 1):
                self.output_text.insert(tk.END, f"Device #{i}\n", "device")
                self.output_text.insert(tk.END, f"   Name: {device.get('name', 'Unknown')}\n")
                self.output_text.insert(tk.END, f"   Manufacturer: {device.get('manufacturer', 'Unknown')}\n")
                self.output_text.insert(tk.END, f"   Serial Number: {device.get('serial_number', 'Not Available')}\n")
                self.output_text.insert(tk.END, f"   Speed: {device.get('speed', 'Unknown')}\n")
                self.output_text.insert(tk.END, f"   Product ID: {device.get('product_id', 'Unknown')}\n")
                self.output_text.insert(tk.END, f"   Vendor ID: {device.get('vendor_id', 'Unknown')}\n\n")
            
            self.status_label.config(text=f"Found {len(devices)} device(s)")
            self.export_button.state(['!disabled'])
        
        self.scan_button.state(['!disabled'])
    
    def _show_error(self, error_message):
        """Display error message"""
        self.output_text.insert(tk.END, f"Error: {error_message}\n", "error")
        self.status_label.config(text="Error occurred")
        self.scan_button.state(['!disabled'])
    
    def _show_platform_error(self):
        """Show platform-specific error"""
        self.output_text.insert(tk.END, "This application requires macOS.\n\n", "error")
        self.output_text.insert(tk.END, "The scanner uses the 'system_profiler' command which is only available on macOS.\n", "info")
        self.status_label.config(text="macOS required")
        self.scan_button.state(['!disabled'])
    
    def export_report(self):
        """Export scan results to JSON file"""
        if not self.scan_results:
            return
        
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        filename = f"kinect_scan_report_{timestamp}.json"
        
        report = {
            'timestamp': datetime.now().isoformat(),
            'device_count': len(self.scan_results),
            'devices': self.scan_results
        }
        
        try:
            with open(filename, 'w') as f:
                json.dump(report, f, indent=2)
            
            messagebox.showinfo("Export Successful", 
                              f"Report saved to:\n{os.path.abspath(filename)}")
        except Exception as e:
            messagebox.showerror("Export Failed", f"Failed to save report:\n{e}")
    
    def clear_output(self):
        """Clear the output text area"""
        self.output_text.delete(1.0, tk.END)
        self.status_label.config(text="Ready to scan")
        self.export_button.state(['disabled'])


def main():
    """Main function to run the GUI application"""
    root = tk.Tk()
    app = KinectScannerGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()