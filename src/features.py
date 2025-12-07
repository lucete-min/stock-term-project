import pandas as pd

def add_features(df):
    df["Close"] = pd.to_numeric(df["Close"], errors="coerce")

    df["return"] = df["Close"].pct_change()
    df["ma5"] = df["Close"].rolling(5).mean()
    df["ma20"] = df["Close"].rolling(20).mean()
    df["vol20"] = df["Close"].rolling(20).std()
    df.dropna(inplace=True)
    return df
