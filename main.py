from src.data_loader import load_stock_data
from src.features import add_features
from src.model import train_model
from src.backtest import apply_strategy
from src.visualize import plot_result

ticker = "005930.KS"
start = "2020-01-01"
end = "2024-01-01"

df = load_stock_data(ticker, start, end)
df = add_features(df)
df, model = train_model(df)
df = apply_strategy(df)
plot_result(df)

print("Project finished. Result saved as result.png")
