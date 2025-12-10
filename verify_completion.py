#!/usr/bin/env python3
"""
Verification Script for SJSU Lab 2 Stock Analysis
This script verifies that all required components are implemented
"""

import os
import sys

def check_file_exists(filename):
    """Check if a file exists"""
    if os.path.exists(filename):
        print(f"✓ {filename} exists")
        return True
    else:
        print(f"✗ {filename} missing")
        return False

def check_function_implemented(filename, function_name):
    """Check if a function is implemented (not just 'pass')"""
    try:
        with open(filename, 'r') as f:
            content = f.read()
            if f"def {function_name}" in content:
                # Check if it's more than just 'pass'
                lines = content.split('\n')
                in_function = False
                line_count = 0
                for line in lines:
                    if f"def {function_name}" in line:
                        in_function = True
                    elif in_function:
                        if line.strip() and not line.strip().startswith('#'):
                            if line.strip() != 'pass':
                                line_count += 1
                            if 'def ' in line and not line.strip().startswith('#'):
                                break
                
                if line_count > 0:
                    print(f"  ✓ {function_name}() implemented")
                    return True
                else:
                    print(f"  ✗ {function_name}() not implemented (only 'pass')")
                    return False
            else:
                print(f"  ✗ {function_name}() not found")
                return False
    except Exception as e:
        print(f"  ✗ Error checking {function_name}(): {e}")
        return False

def main():
    print("="*70)
    print("SJSU Lab 2 Stock Analysis - Completion Verification")
    print("="*70)
    print()
    
    all_passed = True
    
    # Check core files
    print("1. Checking Core Files...")
    files = [
        'stock_class.py',
        'stock_data.py',
        'stock_console.py',
        'stock_GUI.py',
        'utilities.py',
        'stocks.py'
    ]
    
    for file in files:
        if not check_file_exists(file):
            all_passed = False
    print()
    
    # Check utilities.py functions
    print("2. Checking utilities.py Functions...")
    utilities_functions = [
        'sortStocks',
        'sortDailyData',
        'display_stock_chart'
    ]
    
    for func in utilities_functions:
        if not check_function_implemented('utilities.py', func):
            all_passed = False
    print()
    
    # Check stock_console.py functions
    print("3. Checking stock_console.py Functions...")
    console_functions = [
        'add_stock',
        'update_shares',
        'buy_stock',
        'sell_stock',
        'delete_stock',
        'list_stocks',
        'add_stock_data',
        'display_report',
        'display_chart',
        'manage_data',
        'retrieve_from_web',
        'import_csv'
    ]
    
    for func in console_functions:
        if not check_function_implemented('stock_console.py', func):
            all_passed = False
    print()
    
    # Check stock_GUI.py methods
    print("4. Checking stock_GUI.py Methods...")
    gui_methods = [
        'display_stock_data',
        'delete_stock'
    ]
    
    for method in gui_methods:
        if not check_function_implemented('stock_GUI.py', method):
            all_passed = False
    print()
    
    # Check documentation files
    print("5. Checking Documentation...")
    doc_files = [
        'README.md'
    ]
    
    for file in doc_files:
        if not check_file_exists(file):
            all_passed = False
    print()
    
    # Check test files
    print("6. Checking Test Files...")
    test_files = [
        'test_stock_app.py',
        'sample_data.csv'
    ]
    
    for file in test_files:
        if not check_file_exists(file):
            all_passed = False
    print()
    
    # Run unit tests
    print("7. Running Unit Tests...")
    try:
        import stock_class
        print("  ✓ stock_class.py imports successfully")
        
        # Test Stock class
        test_stock = stock_class.Stock("TEST", "Test Company", 100)
        test_stock.buy(50)
        if test_stock.shares == 150:
            print("  ✓ Stock buy() method works")
        else:
            print("  ✗ Stock buy() method failed")
            all_passed = False
        
        test_stock.sell(25)
        if test_stock.shares == 125:
            print("  ✓ Stock sell() method works")
        else:
            print("  ✗ Stock sell() method failed")
            all_passed = False
        
        # Test DailyData class
        from datetime import datetime
        daily = stock_class.DailyData(datetime.now(), 100.0, 1000000)
        if daily.close == 100.0:
            print("  ✓ DailyData class works")
        else:
            print("  ✗ DailyData class failed")
            all_passed = False
            
    except Exception as e:
        print(f"  ✗ Error running unit tests: {e}")
        all_passed = False
    print()
    
    # Check imports
    print("8. Checking Module Imports...")
    try:
        import utilities
        print("  ✓ utilities.py imports successfully")
    except Exception as e:
        print(f"  ✗ utilities.py import failed: {e}")
        all_passed = False
    
    try:
        import stock_data
        print("  ✓ stock_data.py imports successfully")
    except Exception as e:
        print(f"  ✗ stock_data.py import failed: {e}")
        all_passed = False
    
    try:
        import stock_console
        print("  ✓ stock_console.py imports successfully")
    except Exception as e:
        print(f"  ✗ stock_console.py import failed: {e}")
        all_passed = False
    
    try:
        import stock_GUI
        print("  ✓ stock_GUI.py imports successfully")
    except Exception as e:
        print(f"  ✗ stock_GUI.py import failed: {e}")
        all_passed = False
    print()
    
    # Final summary
    print("="*70)
    if all_passed:
        print("✓✓✓ ALL CHECKS PASSED - ASSIGNMENT COMPLETE ✓✓✓")
        print("="*70)
        print()
        print("Your Stock Analysis Application is ready!")
        print()
        print("To run the application:")
        print("  Console: python3 stock_console.py")
        print("  GUI:     python3 stock_GUI.py")
        print("  Tests:   python3 test_stock_app.py")
        print()
        return 0
    else:
        print("✗✗✗ SOME CHECKS FAILED - REVIEW ABOVE ✗✗✗")
        print("="*70)
        return 1

if __name__ == "__main__":
    sys.exit(main())
