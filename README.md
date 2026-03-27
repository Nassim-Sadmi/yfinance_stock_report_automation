# 📊 Yahoo Finance to Excel Exporter

Fetches historical stock data from Yahoo Finance and exports it to a formatted Excel file with analytics and charts.

## What it does
- Downloads historical price data for multiple tickers via yfinance
- Computes daily returns, cumulative return, volatility, and 20-day moving average
- Exports everything to a multi-sheet Excel file with currency/percentage formatting and a line chart
- Skips invalid tickers gracefully and logs warnings
## Demo
[▶ Watch Demo](https://drive.google.com/file/d/1lmu2hkgv5jqoXRQHYB5P2LI-HbCX8aPj/view?usp=sharing)

## Setup
pip install yfinance openpyxl

## Configuration
Edit config.json before running:
{
    "tickers": ["AAPL", "GOOGL", "MSFT"],
    "start_date": "2026-01-01",
    "end_date": "2026-03-01"
}

## Run
python main.py

## Output
stock_data.xlsx with 4 sheets:
- raw_price — daily closing prices
- analytics — daily returns and 20-day moving average
- analytics2 — cumulative return and volatility per ticker
- chart — line chart of price history

## Stack
Python, yfinance, openpyxl