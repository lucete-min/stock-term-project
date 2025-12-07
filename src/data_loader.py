import yfinance as yf
import pandas as pd
import os

def load_stock_data(ticker, start, end):
    os.makedirs("data", exist_ok=True)
    filename = f"data/{ticker}.csv"

    if os.path.exists(filename):
        df = pd.read_csv(filename, index_col=0, parse_dates=True)
    else:
        df = yf.download(ticker, start=start, end=end)
        df.to_csv(filename)

    return df
