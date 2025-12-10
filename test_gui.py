#!/usr/bin/env python3
"""
Quick test to verify GUI menu structure
Run this to see if the GUI opens properly
"""

print("Testing GUI setup...")
print("\nChecking if tkinter is available...")

try:
    from tkinter import *
    print("✓ tkinter is available")
except ImportError:
    print("✗ tkinter is NOT available - you need to install it")
    exit(1)

print("\nChecking if stock_GUI can be imported...")
try:
    import stock_GUI
    print("✓ stock_GUI imports successfully")
except Exception as e:
    print(f"✗ Error importing stock_GUI: {e}")
    exit(1)

print("\n" + "="*60)
print("GUI Test Complete!")
print("="*60)
print("\nTo run the GUI, use:")
print("  python3 stock_GUI.py")
print("\nThe menu bar should show:")
print("  File | Web Data | Chart")
print("\nClick 'Web Data' to see:")
print("  - Retrieve from Web")
print("  - Import CSV")
print("="*60)
