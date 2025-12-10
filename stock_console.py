# Summary: This module contains the user interface and logic for a console-based version of the stock manager program.
# Author: Danish Waseem
# Student ID: 019101511
# Course: DATA 200 - Computational Programming
# Assignment: Lab 2 - Stock Analysis

from datetime import datetime
from stock_class import Stock, DailyData
from utilities import clear_screen, display_stock_chart
from os import path
import stock_data


# Main Menu
def main_menu(stock_list):
    option = ""
    while option != "0":
        clear_screen()
        print("="*60)
        print("Stock Analyzer - Danish Waseem (019101511)")
        print("="*60)
        print("1 - Manage Stocks (Add, Update, Delete, List)")
        print("2 - Add Daily Stock Data (Date, Price, Volume)")
        print("3 - Show Report")
        print("4 - Show Chart")
        print("5 - Manage Data (Save, Load, Retrieve)")
        print("0 - Exit Program")
        option = input("Enter Menu Option: ")
        while option not in ["1","2","3","4","5","0"]:
            clear_screen()
            print("*** Invalid Option - Try again ***")
            print("="*60)
            print("Stock Analyzer - Danish Waseem (019101511)")
            print("="*60)
            print("1 - Manage Stocks (Add, Update, Delete, List)")
            print("2 - Add Daily Stock Data (Date, Price, Volume)")
            print("3 - Show Report")
            print("4 - Show Chart")
            print("5 - Manage Data (Save, Load, Retrieve)")
            print("0 - Exit Program")
            option = input("Enter Menu Option: ")
        # Call the appropriate function based on user choice
        if option == "1":
            manage_stocks(stock_list)  # Go to stock management menu
        elif option == "2":
            add_stock_data(stock_list)  # Add daily price data
        elif option == "3":
            display_report(stock_list)  # Show statistics report
        elif option == "4":
            display_chart(stock_list)  # Display price/volume chart
        elif option == "5":
            manage_data(stock_list)  # Save/load/import data
        else:
            clear_screen()
            print("Goodbye")

# Manage Stocks
def manage_stocks(stock_list):
    option = ""
    while option != "0":
        clear_screen()
        print("Manage Stocks ---")
        print("1 - Add Stock")
        print("2 - Update Shares")
        print("3 - Delete Stock")
        print("4 - List Stocks")
        print("0 - Exit Manage Stocks")
        option = input("Enter Menu Option: ")
        while option not in ["1","2","3","4","0"]:
            clear_screen()
            print("*** Invalid Option - Try again ***")
            print("1 - Add Stock")
            print("2 - Update Shares")
            print("3 - Delete Stock")
            print("4 - List Stocks")
            print("0 - Exit Manage Stocks")
            option = input("Enter Menu Option: ")
        # Call function based on user selection
        if option == "1":
            add_stock(stock_list)  # Add new stock
        elif option == "2":
            update_shares(stock_list)  # Buy or sell shares
        elif option == "3":
            delete_stock(stock_list)
        elif option == "4":
            list_stocks(stock_list)
        else:
            print("Returning to Main Menu")

# Add new stock to track
def add_stock(stock_list):
    clear_screen()
    print("Add Stock ---")
    symbol = input("Enter Stock Symbol: ").upper()  # Convert to uppercase
    
    # Check if stock already exists in portfolio
    for stock in stock_list:
        if stock.symbol == symbol:
            print(f"Stock {symbol} already exists!")
            input("Press Enter to continue...")
            return
    
    # Get stock information from user
    name = input("Enter Company Name: ")
    try:
        shares = float(input("Enter Number of Shares: "))
        # Create new Stock object and add to list
        new_stock = Stock(symbol, name, shares)
        stock_list.append(new_stock)
        print(f"Stock {symbol} added successfully!")
    except ValueError:
        # Handle invalid input
        print("Invalid number of shares!")
    
    input("Press Enter to continue...")
        
# Buy or Sell Shares Menu
def update_shares(stock_list):
    option = ""
    while option != "0":
        clear_screen()
        print("Update Shares ---")
        print("1 - Buy Shares")
        print("2 - Sell Shares")
        print("0 - Exit Update Shares")
        option = input("Enter Menu Option: ")
        while option not in ["1", "2", "0"]:
            clear_screen()
            print("*** Invalid Option - Try again ***")
            print("Update Shares ---")
            print("1 - Buy Shares")
            print("2 - Sell Shares")
            print("0 - Exit Update Shares")
            option = input("Enter Menu Option: ")
        if option == "1":
            buy_stock(stock_list)
        elif option == "2":
            sell_stock(stock_list)
        else:
            print("Returning to Manage Stocks Menu")


# Buy Stocks (add to shares)
def buy_stock(stock_list):
    clear_screen()
    print("Buy Shares ---")
    # Display all available stocks
    print("Stock List: [", end="")
    for stock in stock_list:
        print(stock.symbol, end=" ")
    print("]")
    
    symbol = input("Enter Stock Symbol: ").upper()
    
    # Find the stock and add shares
    for stock in stock_list:
        if stock.symbol == symbol:
            try:
                shares = float(input("Enter Number of Shares to Buy: "))
                stock.buy(shares)  # Use buy method from Stock class
                print(f"Purchased {shares} shares of {symbol}")
                print(f"Total shares: {stock.shares}")
            except ValueError:
                print("Invalid number of shares!")
            input("Press Enter to continue...")
            return
    
    print(f"Stock {symbol} not found!")
    input("Press Enter to continue...")

# Sell Stocks (subtract from shares)
def sell_stock(stock_list):
    clear_screen()
    print("Sell Shares ---")
    print("Stock List: [", end="")
    for stock in stock_list:
        print(stock.symbol, end=" ")
    print("]")
    
    symbol = input("Enter Stock Symbol: ").upper()
    
    for stock in stock_list:
        if stock.symbol == symbol:
            try:
                shares = float(input("Enter Number of Shares to Sell: "))
                if shares > stock.shares:
                    print(f"Cannot sell {shares} shares. You only have {stock.shares} shares!")
                else:
                    stock.sell(shares)
                    print(f"Sold {shares} shares of {symbol}")
                    print(f"Remaining shares: {stock.shares}")
            except ValueError:
                print("Invalid number of shares!")
            input("Press Enter to continue...")
            return
    
    print(f"Stock {symbol} not found!")
    input("Press Enter to continue...")

# Remove stock and all daily data
def delete_stock(stock_list):
    clear_screen()
    print("Delete Stock ---")
    print("Stock List: [", end="")
    for stock in stock_list:
        print(stock.symbol, end=" ")
    print("]")
    
    symbol = input("Enter Stock Symbol to Delete: ").upper()
    
    for i, stock in enumerate(stock_list):
        if stock.symbol == symbol:
            confirm = input(f"Are you sure you want to delete {symbol}? (yes/no): ").lower()
            if confirm == "yes":
                stock_list.pop(i)
                print(f"Stock {symbol} deleted successfully!")
            else:
                print("Delete cancelled")
            input("Press Enter to continue...")
            return
    
    print(f"Stock {symbol} not found!")
    input("Press Enter to continue...")


# List stocks being tracked
def list_stocks(stock_list):
    clear_screen()
    print("Stock List ---")
    if len(stock_list) == 0:
        print("No stocks in portfolio")
    else:
        print("\n" + "="*80)
        print(f"{'Symbol':<10} {'Company Name':<40} {'Shares':<15}")
        print("="*80)
        for stock in stock_list:
            print(f"{stock.symbol:<10} {stock.name:<40} {stock.shares:<15.2f}")
        print("="*80)
    input("\nPress Enter to continue...")

# Add Daily Stock Data manually
def add_stock_data(stock_list):
    clear_screen()
    print("Add Daily Stock Data ---")
    # Show available stocks
    print("Stock List: [", end="")
    for stock in stock_list:
        print(stock.symbol, end=" ")
    print("]")

    symbol = input("Enter Stock Symbol: ").upper()

    # Find the stock
    for stock in stock_list:
        if stock.symbol == symbol:
            try:
                # Get date, price, and volume from user
                date_str = input("Enter Date (mm/dd/yy): ")
                date = datetime.strptime(date_str, "%m/%d/%y")
                price = float(input("Enter Closing Price: "))
                volume = float(input("Enter Volume: "))
                
                # Create DailyData object and add to stock
                daily_data = DailyData(date, price, volume)
                stock.add_data(daily_data)
                print(f"Daily data added for {symbol}")
            except ValueError as e:
                # Handle invalid input
                print(f"Invalid input: {e}")
            input("Press Enter to continue...")
            return

    print(f"Stock {symbol} not found!")
    input("Press Enter to continue...")


# Display Report for All Stocks
def display_report(stock_list):
    clear_screen()
    print("Stock Report ---")
    
    if len(stock_list) == 0:
        print("No stocks in portfolio")
        input("\nPress Enter to continue...")
        return
    
    for stock in stock_list:
        print("\n" + "="*80)
        print(f"Stock: {stock.name} ({stock.symbol})")
        print(f"Shares Owned: {stock.shares}")
        print("="*80)
        
        if len(stock.DataList) == 0:
            print("No historical data available")
        else:
            # Sort data by date (oldest to newest)
            sorted_data = sorted(stock.DataList, key=lambda x: x.date)
            
            # Get all prices and volumes into lists
            prices = [data.close for data in sorted_data]
            volumes = [data.volume for data in sorted_data]
            
            # Calculate price statistics
            current_price = prices[-1]  # Last price in list
            start_price = prices[0]  # First price in list
            price_change = current_price - start_price
            price_change_pct = (price_change / start_price) * 100 if start_price != 0 else 0
            
            # Calculate averages and extremes
            avg_price = sum(prices) / len(prices)
            avg_volume = sum(volumes) / len(volumes)
            high_price = max(prices)
            low_price = min(prices)
            
            # Display all the statistics
            print(f"\nPrice Statistics:")
            print(f"  Current Price: ${current_price:,.2f}")
            print(f"  Starting Price: ${start_price:,.2f}")
            print(f"  Price Change: ${price_change:,.2f} ({price_change_pct:+.2f}%)")
            print(f"  Average Price: ${avg_price:,.2f}")
            print(f"  High Price: ${high_price:,.2f}")
            print(f"  Low Price: ${low_price:,.2f}")
            print(f"\nVolume Statistics:")
            print(f"  Average Volume: {avg_volume:,.0f}")
            print(f"\nPortfolio Value: ${current_price * stock.shares:,.2f}")
            print(f"Number of Data Points: {len(sorted_data)}")
    
    print("\n" + "="*80)
    input("\nPress Enter to continue...")


  


# Display Chart
def display_chart(stock_list):
    clear_screen()
    print("Display Chart ---")
    print("Stock List: [", end="")
    for stock in stock_list:
        print(stock.symbol, end=" ")
    print("]")
    
    symbol = input("Enter Stock Symbol: ").upper()
    
    for stock in stock_list:
        if stock.symbol == symbol:
            if len(stock.DataList) == 0:
                print(f"No data available for {symbol}")
            else:
                display_stock_chart(stock_list, symbol)
            input("Press Enter to continue...")
            return
    
    print(f"Stock {symbol} not found!")
    input("Press Enter to continue...")

# Manage Data Menu
def manage_data(stock_list):
    option = ""
    while option != "0":
        clear_screen()
        print("Manage Data ---")
        print("1 - Save Data to Database")
        print("2 - Load Data from Database")
        print("3 - Retrieve Data from Web")
        print("4 - Import from CSV File")
        print("0 - Exit Manage Data")
        option = input("Enter Menu Option: ")
        while option not in ["1", "2", "3", "4", "0"]:
            clear_screen()
            print("*** Invalid Option - Try again ***")
            print("Manage Data ---")
            print("1 - Save Data to Database")
            print("2 - Load Data from Database")
            print("3 - Retrieve Data from Web")
            print("4 - Import from CSV File")
            print("0 - Exit Manage Data")
            option = input("Enter Menu Option: ")
        if option == "1":
            stock_data.save_stock_data(stock_list)
            print("Data saved successfully!")
            input("Press Enter to continue...")
        elif option == "2":
            stock_data.load_stock_data(stock_list)
            print("Data loaded successfully!")
            input("Press Enter to continue...")
        elif option == "3":
            retrieve_from_web(stock_list)
        elif option == "4":
            import_csv(stock_list)
        else:
            print("Returning to Main Menu")


# Get stock price and volume history from Yahoo! Finance using Web Scraping
def retrieve_from_web(stock_list):
    clear_screen()
    print("Retrieving Stock Data from Yahoo! Finance ----")
    print("This will retrieve data from all stocks in your stock list.")
    print()

    if len(stock_list) == 0:
        print("No stocks in portfolio. Add stocks first!")
        input("Press Enter to Continue ***")
        return

    date_start = input("Enter starting date: (MM/DD/YY): ")
    date_end = input("Enter ending date: (MM/DD/YY): ")

    try:
        record_count = stock_data.retrieve_stock_web(date_start, date_end, stock_list)
        print(f"Records Retrieved: {record_count}")
    except Exception as e:
        print(f"Error retrieving data: {e}")

    input("Press Enter to Continue ***")


# Import stock price and volume history from Yahoo! Finance using CSV Import
def import_csv(stock_list):
    clear_screen()
    print("Import CSV Data ---")
    print("Stock List: [", end="")
    for stock in stock_list:
        print(stock.symbol, end=" ")
    print("]")
    
    symbol = input("Enter Stock Symbol: ").upper()
    
    # Check if stock exists
    stock_found = False
    for stock in stock_list:
        if stock.symbol == symbol:
            stock_found = True
            break
    
    if not stock_found:
        print(f"Stock {symbol} not found!")
        input("Press Enter to continue...")
        return
    
    filename = input("Enter CSV filename: ")
    
    try:
        stock_data.import_stock_web_csv(stock_list, symbol, filename)
        print(f"Data imported successfully for {symbol}")
    except FileNotFoundError:
        print(f"File {filename} not found!")
    except Exception as e:
        print(f"Error importing data: {e}")
    
    input("Press Enter to continue...")

# Begin program
def main():
    #check for database, create if not exists
    if path.exists("stocks.db") == False:
        stock_data.create_database()
    stock_list = []
    main_menu(stock_list)

# Program Starts Here
if __name__ == "__main__":
    # execute only if run as a stand-alone script
    main()