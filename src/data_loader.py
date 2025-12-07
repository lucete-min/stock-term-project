import yfinance as yf
import pandas as pd

def load_stock_data(ticker, start, end):
    df = yf.download(
        tickers=ticker,
        start=start,
        end=end,
        auto_adjust=False,
        group_by=False,
        progress=False
    )

    if ticker in df.columns:
        df = df.rename(columns={
            ticker: "Close"
        })

    if isinstance(df.columns, pd.MultiIndex):
        df.columns = [c[-1] for c in df.columns]
    if "Close" not in df.columns and "Adj Close" in df.columns:
        df["Close"] = df["Adj Close"]

    if "Close" not in df.columns:
        raise ValueError(f"Close column missing. Columns = {df.columns}")

    return df
