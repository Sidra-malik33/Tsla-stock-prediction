import yfinance as yf
import pandas as pd

def fetch_stock_data(stock="TSLA", start="2018-01-01", end="2025-01-01"):
    df = yf.download(stock, start=start, end=end)
    df.to_csv("data/raw_data.csv")
    return df

if __name__ == "__main__":
    fetch_stock_data()