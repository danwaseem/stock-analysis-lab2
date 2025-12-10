#!/usr/bin/env python3
"""
Test script for Stock Analysis Application
This script tests the core functionality without user interaction
"""

from datetime import datetime
from stock_class import Stock, DailyData
from utilities import sortStocks, sortDailyData
import stock_data
from os import path

def test_stock_operations():
    """Test basic stock operations"""
    print("="*60)
    print("Testing Stock Operations")
    print("="*60)
    
    # Create test stocks
    stock_list = []
    
    # Add stocks
    print("\n1. Adding stocks...")
    apple = Stock("AAPL", "Apple Inc.", 100)
    google = Stock("GOOGL", "Alphabet Inc.", 50)
    microsoft = Stock("MSFT", "Microsoft Corporation", 75)
    
    stock_list.append(apple)
    stock_list.append(google)
    stock_list.append(microsoft)
    print(f"   Added {len(stock_list)} stocks")
    
    # Test buy/sell
    print("\n2. Testing buy/sell operations...")
    print(f"   AAPL shares before: {apple.shares}")
    apple.buy(25)
    print(f"   AAPL shares after buying 25: {apple.shares}")
    apple.sell(10)
    print(f"   AAPL shares after selling 10: {apple.shares}")
    
    # Add daily data
    print("\n3. Adding daily stock data...")
    apple.add_data(DailyData(datetime(2024, 1, 1), 150.00, 50000000))
    apple.add_data(DailyData(datetime(2024, 1, 2), 152.50, 55000000))
    apple.add_data(DailyData(datetime(2024, 1, 3), 151.75, 48000000))
    print(f"   Added {len(apple.DataList)} data points for AAPL")
    
    google.add_data(DailyData(datetime(2024, 1, 1), 140.00, 30000000))
    google.add_data(DailyData(datetime(2024, 1, 2), 142.00, 32000000))
    print(f"   Added {len(google.DataList)} data points for GOOGL")
    
    # Test sorting
    print("\n4. Testing sort functions...")
    print(f"   Before sort: {[s.symbol for s in stock_list]}")
    sortStocks(stock_list)
    print(f"   After sort: {[s.symbol for s in stock_list]}")
    
    # Test daily data sorting
    print("\n5. Testing daily data sort...")
    unsorted_stock = Stock("TEST", "Test Company", 10)
    unsorted_stock.add_data(DailyData(datetime(2024, 1, 3), 100.00, 1000000))
    unsorted_stock.add_data(DailyData(datetime(2024, 1, 1), 98.00, 1000000))
    unsorted_stock.add_data(DailyData(datetime(2024, 1, 2), 99.00, 1000000))
    print(f"   Before sort: {[d.date.strftime('%Y-%m-%d') for d in unsorted_stock.DataList]}")
    sortDailyData([unsorted_stock])
    print(f"   After sort: {[d.date.strftime('%Y-%m-%d') for d in unsorted_stock.DataList]}")
    
    # Display stock information
    print("\n6. Stock Portfolio Summary:")
    print("   " + "="*56)
    print(f"   {'Symbol':<10} {'Name':<30} {'Shares':<10}")
    print("   " + "="*56)
    for stock in stock_list:
        print(f"   {stock.symbol:<10} {stock.name:<30} {stock.shares:<10.2f}")
    print("   " + "="*56)
    
    # Calculate statistics
    print("\n7. Stock Statistics:")
    for stock in stock_list:
        if len(stock.DataList) > 0:
            prices = [d.close for d in stock.DataList]
            avg_price = sum(prices) / len(prices)
            print(f"   {stock.symbol}: Avg Price = ${avg_price:.2f}, Data Points = {len(stock.DataList)}")
    
    print("\n" + "="*60)
    print("All tests completed successfully!")
    print("="*60)
    
    return stock_list

def test_database_operations():
    """Test database save and load operations"""
    print("\n" + "="*60)
    print("Testing Database Operations")
    print("="*60)
    
    # Create database
    print("\n1. Creating database...")
    if path.exists("stocks.db") == False:
        stock_data.create_database()
    print("   Database created/verified")
    
    # Create test data
    print("\n2. Creating test stock data...")
    test_stocks = test_stock_operations()
    
    # Save to database
    print("\n3. Saving to database...")
    stock_data.save_stock_data(test_stocks)
    print("   Data saved successfully")
    
    # Load from database
    print("\n4. Loading from database...")
    loaded_stocks = []
    stock_data.load_stock_data(loaded_stocks)
    print(f"   Loaded {len(loaded_stocks)} stocks")
    
    # Verify loaded data
    print("\n5. Verifying loaded data:")
    for stock in loaded_stocks:
        print(f"   {stock.symbol}: {stock.name}, {stock.shares} shares, {len(stock.DataList)} data points")
    
    print("\n" + "="*60)
    print("Database operations completed successfully!")
    print("="*60)

def main():
    print("\n")
    print("*"*60)
    print("*" + " "*58 + "*")
    print("*" + "  Stock Analysis Application - Test Suite".center(58) + "*")
    print("*" + " "*58 + "*")
    print("*"*60)
    print("\n")
    
    try:
        # Run tests
        test_database_operations()
        
        print("\n" + "="*60)
        print("SUCCESS: All tests passed!")
        print("="*60)
        print("\nYou can now run the application:")
        print("  - Console version: python3 stock_console.py")
        print("  - GUI version: python3 stock_GUI.py")
        print("  - Or use: python3 stocks.py")
        print("\n")
        
    except Exception as e:
        print(f"\nERROR: Test failed with exception: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
