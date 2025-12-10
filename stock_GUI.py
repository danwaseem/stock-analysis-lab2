# Summary: This module contains the user interface and logic for a graphical user interface version of the stock manager program.
# Author: Danish Waseem
# Student ID: 019101511
# Course: DATA 200 - Computational Programming
# Assignment: Lab 2 - Stock Analysis

from datetime import datetime
from os import path
from tkinter import *
from tkinter import ttk
from tkinter import messagebox, simpledialog, filedialog
import csv
import stock_data
from stock_class import Stock, DailyData
from utilities import clear_screen, display_stock_chart, sortStocks, sortDailyData

class StockApp:
    def __init__(self):
        self.stock_list = []
        #check for database, create if not exists
        if path.exists("stocks.db") == False:
            stock_data.create_database()

        # This section creates the user interface

        # Create Window
        self.root = Tk()
        self.root.title("Stock Manager - Danish Waseem")
        self.root.geometry("900x700")

        # Add Menubar
        self.menubar = Menu(self.root)

        # Add File Menu
        self.fileMenu = Menu(self.menubar, tearoff=0)
        self.fileMenu.add_command(label="Load Data", command=self.load)
        self.fileMenu.add_command(label="Save Data", command=self.save)
        self.fileMenu.add_separator()
        self.fileMenu.add_command(label="Exit", command=self.root.quit)
        self.menubar.add_cascade(label="File", menu=self.fileMenu)

        # Add Web Menu 
        self.webMenu = Menu(self.menubar, tearoff=0)
        self.webMenu.add_command(label="Retrieve from Web", command=self.scrape_web_data)
        self.webMenu.add_command(label="Import CSV", command=self.importCSV_web_data)
        self.menubar.add_cascade(label="Web Data", menu=self.webMenu)

        # Add Chart Menu
        self.chartMenu = Menu(self.menubar, tearoff=0)
        self.chartMenu.add_command(label="Display Chart", command=self.display_chart)
        self.menubar.add_cascade(label="Chart", menu=self.chartMenu)

        # Add menus to window       
        self.root.config(menu=self.menubar)

        # Add heading information
        self.headingLabel = Label(self.root, text="Stock Manager - Danish Waseem", font=("Arial", 16, "bold"))
        self.headingLabel.grid(row=0, column=0, columnspan=2, padx=10, pady=10, sticky=W)

        # Add stock list
        Label(self.root, text="Stock List:", font=("Arial", 12)).grid(row=1, column=0, padx=10, pady=5, sticky=W)
        self.stockList = Listbox(self.root, height=15, width=20, font=("Arial", 10))
        self.stockList.grid(row=2, column=0, rowspan=6, padx=10, pady=5, sticky=N)
        self.stockList.bind('<<ListboxSelect>>', self.update_data)
        
        # Add Tabs
        self.notebook = ttk.Notebook(self.root)
        self.notebook.grid(row=2, column=1, rowspan=6, padx=10, pady=5, sticky=NSEW)
        
        # Configure grid weights for resizing
        self.root.grid_rowconfigure(2, weight=1)
        self.root.grid_columnconfigure(1, weight=1)

        # Set Up Main Tab
        self.mainTab = Frame(self.notebook)
        self.notebook.add(self.mainTab, text="Manage Stocks")
        
        # Add Stock Section
        Label(self.mainTab, text="Add New Stock", font=("Arial", 12, "bold")).grid(row=0, column=0, columnspan=2, padx=10, pady=10, sticky=W)
        Label(self.mainTab, text="Symbol:").grid(row=1, column=0, padx=10, pady=5, sticky=E)
        self.addSymbolEntry = Entry(self.mainTab, width=20)
        self.addSymbolEntry.grid(row=1, column=1, padx=10, pady=5, sticky=W)
        
        Label(self.mainTab, text="Name:").grid(row=2, column=0, padx=10, pady=5, sticky=E)
        self.addNameEntry = Entry(self.mainTab, width=20)
        self.addNameEntry.grid(row=2, column=1, padx=10, pady=5, sticky=W)
        
        Label(self.mainTab, text="Shares:").grid(row=3, column=0, padx=10, pady=5, sticky=E)
        self.addSharesEntry = Entry(self.mainTab, width=20)
        self.addSharesEntry.grid(row=3, column=1, padx=10, pady=5, sticky=W)
        
        Button(self.mainTab, text="Add Stock", command=self.add_stock).grid(row=4, column=0, columnspan=2, padx=10, pady=10)
        
        # Update Shares Section
        Label(self.mainTab, text="Update Shares", font=("Arial", 12, "bold")).grid(row=5, column=0, columnspan=2, padx=10, pady=10, sticky=W)
        Label(self.mainTab, text="Shares:").grid(row=6, column=0, padx=10, pady=5, sticky=E)
        self.updateSharesEntry = Entry(self.mainTab, width=20)
        self.updateSharesEntry.grid(row=6, column=1, padx=10, pady=5, sticky=W)
        
        Button(self.mainTab, text="Buy Shares", command=self.buy_shares).grid(row=7, column=0, padx=10, pady=5)
        Button(self.mainTab, text="Sell Shares", command=self.sell_shares).grid(row=7, column=1, padx=10, pady=5)
        
        # Delete Stock Section
        Button(self.mainTab, text="Delete Stock", command=self.delete_stock).grid(row=8, column=0, columnspan=2, padx=10, pady=20)

        # Setup History Tab
        self.historyTab = Frame(self.notebook)
        self.notebook.add(self.historyTab, text="Price History")
        
        self.dailyDataList = Text(self.historyTab, height=25, width=60, font=("Courier", 10))
        self.dailyDataList.grid(row=0, column=0, padx=10, pady=10, sticky=NSEW)
        
        # Add scrollbar to history
        historyScrollbar = Scrollbar(self.historyTab, command=self.dailyDataList.yview)
        historyScrollbar.grid(row=0, column=1, sticky=NS)
        self.dailyDataList.config(yscrollcommand=historyScrollbar.set)
        
        self.historyTab.grid_rowconfigure(0, weight=1)
        self.historyTab.grid_columnconfigure(0, weight=1)
        
        # Setup Report Tab
        self.reportTab = Frame(self.notebook)
        self.notebook.add(self.reportTab, text="Stock Report")
        
        self.stockReport = Text(self.reportTab, height=25, width=60, font=("Courier", 10))
        self.stockReport.grid(row=0, column=0, padx=10, pady=10, sticky=NSEW)
        
        # Add scrollbar to report
        reportScrollbar = Scrollbar(self.reportTab, command=self.stockReport.yview)
        reportScrollbar.grid(row=0, column=1, sticky=NS)
        self.stockReport.config(yscrollcommand=reportScrollbar.set)
        
        self.reportTab.grid_rowconfigure(0, weight=1)
        self.reportTab.grid_columnconfigure(0, weight=1)

        ## Call MainLoop
        self.root.mainloop()

# This section provides the functionality
       
    # Load stocks and history from database.
    def load(self):
        self.stockList.delete(0,END)
        stock_data.load_stock_data(self.stock_list)
        sortStocks(self.stock_list)
        for stock in self.stock_list:
            self.stockList.insert(END,stock.symbol)
        messagebox.showinfo("Load Data","Data Loaded")

    # Save stocks and history to database.
    def save(self):
        stock_data.save_stock_data(self.stock_list)
        messagebox.showinfo("Save Data","Data Saved")

    # Refresh history and report tabs
    def update_data(self, evt):
        self.display_stock_data()

    # Display stock price and volume history.
    def display_stock_data(self):
        try:
            symbol = self.stockList.get(self.stockList.curselection())
        except:
            return
            
        for stock in self.stock_list:
            if stock.symbol == symbol:
                self.headingLabel['text'] = stock.name + " - " + str(stock.shares) + " Shares"
                self.dailyDataList.delete("1.0", END)
                self.stockReport.delete("1.0", END)
                
                # Display history
                self.dailyDataList.insert(END, "- Date -   - Price -   - Volume -\n")
                self.dailyDataList.insert(END, "=================================\n")
                
                if len(stock.DataList) == 0:
                    self.dailyDataList.insert(END, "No historical data available\n")
                else:
                    sorted_data = sorted(stock.DataList, key=lambda x: x.date)
                    for daily_data in sorted_data:
                        row = daily_data.date.strftime("%m/%d/%y") + "   " + '${:0,.2f}'.format(daily_data.close) + "   " + str(int(daily_data.volume)) + "\n"
                        self.dailyDataList.insert(END, row)

                # Display report
                self.stockReport.insert(END, "="*50 + "\n")
                self.stockReport.insert(END, f"Stock Report: {stock.name} ({stock.symbol})\n")
                self.stockReport.insert(END, "="*50 + "\n\n")
                self.stockReport.insert(END, f"Shares Owned: {stock.shares:,.2f}\n\n")
                
                if len(stock.DataList) == 0:
                    self.stockReport.insert(END, "No historical data available\n")
                else:
                    sorted_data = sorted(stock.DataList, key=lambda x: x.date)
                    prices = [data.close for data in sorted_data]
                    volumes = [data.volume for data in sorted_data]
                    
                    current_price = prices[-1]
                    start_price = prices[0]
                    price_change = current_price - start_price
                    price_change_pct = (price_change / start_price) * 100 if start_price != 0 else 0
                    
                    avg_price = sum(prices) / len(prices)
                    avg_volume = sum(volumes) / len(volumes)
                    high_price = max(prices)
                    low_price = min(prices)
                    
                    self.stockReport.insert(END, "Price Statistics:\n")
                    self.stockReport.insert(END, f"  Current Price: ${current_price:,.2f}\n")
                    self.stockReport.insert(END, f"  Starting Price: ${start_price:,.2f}\n")
                    self.stockReport.insert(END, f"  Price Change: ${price_change:,.2f} ({price_change_pct:+.2f}%)\n")
                    self.stockReport.insert(END, f"  Average Price: ${avg_price:,.2f}\n")
                    self.stockReport.insert(END, f"  High Price: ${high_price:,.2f}\n")
                    self.stockReport.insert(END, f"  Low Price: ${low_price:,.2f}\n\n")
                    
                    self.stockReport.insert(END, "Volume Statistics:\n")
                    self.stockReport.insert(END, f"  Average Volume: {avg_volume:,.0f}\n\n")
                    
                    self.stockReport.insert(END, f"Portfolio Value: ${current_price * stock.shares:,.2f}\n")
                    self.stockReport.insert(END, f"Number of Data Points: {len(sorted_data)}\n")
                    self.stockReport.insert(END, "\n" + "="*50 + "\n")


                    

    
    # Add new stock to track.
    def add_stock(self):
        new_stock = Stock(self.addSymbolEntry.get(),self.addNameEntry.get(),float(str(self.addSharesEntry.get())))
        self.stock_list.append(new_stock)
        self.stockList.insert(END,self.addSymbolEntry.get())
        self.addSymbolEntry.delete(0,END)
        self.addNameEntry.delete(0,END)
        self.addSharesEntry.delete(0,END)

    # Buy shares of stock.
    def buy_shares(self):
        symbol = self.stockList.get(self.stockList.curselection())
        for stock in self.stock_list:
            if stock.symbol == symbol:
                stock.buy(float(self.updateSharesEntry.get()))
                self.headingLabel['text'] = stock.name + " - " + str(stock.shares) + " Shares"
        messagebox.showinfo("Buy Shares","Shares Purchased")
        self.updateSharesEntry.delete(0,END)

    # Sell shares of stock.
    def sell_shares(self):
        symbol = self.stockList.get(self.stockList.curselection())
        for stock in self.stock_list:
            if stock.symbol == symbol:
                stock.sell(float(self.updateSharesEntry.get()))
                self.headingLabel['text'] = stock.name + " - " + str(stock.shares) + " Shares"
        messagebox.showinfo("Sell Shares","Shares Sold")
        self.updateSharesEntry.delete(0,END)

    # Remove stock and all history from being tracked.
    def delete_stock(self):
        try:
            symbol = self.stockList.get(self.stockList.curselection())
        except:
            messagebox.showwarning("No Selection", "Please select a stock to delete")
            return
        
        confirm = messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete {symbol}?")
        if confirm:
            for i, stock in enumerate(self.stock_list):
                if stock.symbol == symbol:
                    self.stock_list.pop(i)
                    self.stockList.delete(self.stockList.curselection())
                    self.headingLabel['text'] = "Stock Manager"
                    self.dailyDataList.delete("1.0", END)
                    self.stockReport.delete("1.0", END)
                    messagebox.showinfo("Delete Stock", f"Stock {symbol} deleted successfully")
                    return

    # Get data from web scraping.
    def scrape_web_data(self):
        dateFrom = simpledialog.askstring("Starting Date", "Enter Starting Date (m/d/yy)")
        dateTo = simpledialog.askstring("Ending Date", "Enter Ending Date (m/d/yy)")
        try:
            stock_data.retrieve_stock_web(dateFrom, dateTo, self.stock_list)
        except:
            messagebox.showerror("Cannot Get Data from Web", "Check Path for Chrome Driver")
            return
        self.display_stock_data()
        messagebox.showinfo("Get Data From Web", "Data Retrieved")


    # Import CSV stock history file.
    def importCSV_web_data(self):
        symbol = self.stockList.get(self.stockList.curselection())
        filename = filedialog.askopenfilename(
            title="Select " + symbol + " File to Import",
            filetypes=[('Yahoo Finance! CSV', '*.csv')]
        )
        if filename != "":
            stock_data.import_stock_web_csv(self.stock_list, symbol, filename)
            self.display_stock_data()
            messagebox.showinfo("Import Complete", symbol + " Import Complete")
  
    
    # Display stock price chart.
    def display_chart(self):
        symbol = self.stockList.get(self.stockList.curselection())
        display_stock_chart(self.stock_list,symbol)


def main():
        app = StockApp()
        

if __name__ == "__main__":
    # execute only if run as a script
    main()