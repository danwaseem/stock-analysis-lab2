# Helper Functions for Stock Analysis Program
# This file contains utility functions used by both console and GUI versions
# Author: Danish Waseem
# Student ID: 019101511
# Course: DATA 200 - Computational Programming
# Assignment: Lab 2 - Stock Analysis

import matplotlib.pyplot as plt
from os import system, name

# Function to Clear the Screen
def clear_screen():
    # Check if user is on Windows or Mac/Linux and clear screen accordingly
    if name == "nt":  # User is running Windows
        _ = system("cls")
    else:  # User is running Linux or Mac
        _ = system("clear")


# Function to sort the stock list (alphabetical)
def sortStocks(stock_list):
    # Sort stocks alphabetically by their symbol using lambda function
    stock_list.sort(key=lambda stock: stock.symbol)


# Function to sort the daily stock data (oldest to newest) for all stocks
def sortDailyData(stock_list):
    # Loop through each stock and sort its daily data by date
    for stock in stock_list:
        stock.DataList.sort(key=lambda daily_data: daily_data.date)


# Function to create stock chart
def display_stock_chart(stock_list, symbol):
    # Find the stock with matching symbol
    for stock in stock_list:
        if stock.symbol == symbol:
            # Check if there's any data to display
            if len(stock.DataList) == 0:
                print("No data available for chart")
                return

            # Sort data by date to make sure chart is in chronological order
            sorted_data = sorted(stock.DataList, key=lambda x: x.date)

            # Extract dates, prices, and volumes from the data
            dates = [data.date for data in sorted_data]
            prices = [data.close for data in sorted_data]
            volumes = [data.volume for data in sorted_data]

            # Create figure with two subplots (one for price, one for volume)
            fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8))
            fig.suptitle(
                f"{stock.name} ({stock.symbol}) - Stock Analysis", fontsize=16
            )

            # Price chart - line graph showing closing prices over time
            ax1.plot(dates, prices, color="blue", linewidth=2)
            ax1.set_ylabel("Price ($)", fontsize=12)
            ax1.set_title("Closing Price", fontsize=14)
            ax1.grid(True, alpha=0.3)

            # Volume chart - bar graph showing trading volume
            ax2.bar(dates, volumes, color="green", alpha=0.6)
            ax2.set_xlabel("Date", fontsize=12)
            ax2.set_ylabel("Volume", fontsize=12)
            ax2.set_title("Trading Volume", fontsize=14)
            ax2.grid(True, alpha=0.3)

            # Rotate date labels so they don't overlap
            plt.setp(ax1.xaxis.get_majorticklabels(), rotation=45, ha="right")
            plt.setp(ax2.xaxis.get_majorticklabels(), rotation=45, ha="right")

            # Adjust layout and display the chart
            plt.tight_layout()
            plt.show()
            return

    # If we get here, the stock wasn't found
    print(f"Stock {symbol} not found")