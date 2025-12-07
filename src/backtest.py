def apply_strategy(df):
    df["signal"] = (df["predicted_return"] > 0).astype(int)
    df["strategy_return"] = df["signal"].shift(1) * df["return"]
    df["cum_market"] = (1 + df["return"]).cumprod()
    df["cum_strategy"] = (1 + df["strategy_return"].fillna(0)).cumprod()
    return df
