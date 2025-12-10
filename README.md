# Stock Analysis Application - Lab 2

**Author:** Danish Waseem  
**Student ID:** 019101511  
**Course:** DATA 200 - Computational Programming  
**Institution:** San Jose State University

## Overview

Stock portfolio management system with web scraping and CSV import from Yahoo Finance.

## Installation

```bash
pip install matplotlib
pip install selenium beautifulsoup4
```

## Files

- `stock_class.py` - Stock and DailyData classes
- `stock_data.py` - Database and data import functions
- `stock_console.py` - Console interface
- `stock_GUI.py` - GUI interface
- `utilities.py` - Helper functions
- `stocks.py` - Main launcher

## How to Run

**GUI Version:**
```bash
python3 stock_GUI.py
```

**Console Version:**
```bash
python3 stock_console.py
```

## Features

- Web scraping from Yahoo Finance (Selenium + BeautifulSoup)
- CSV file import from Yahoo Finance
- Stock portfolio management
- Price and volume charts
- SQLite database persistence

## Testing

```bash
python3 stock_class.py
python3 verify_completion.py
```
