import matplotlib.pyplot as plt

def plot_result(df):
    plt.figure(figsize=(12, 8))

    plt.subplot(2, 1, 1)
    plt.plot(df["Close"], label="Price")
    plt.plot(df["ma20"], label="MA20")
    plt.legend()

    plt.subplot(2, 1, 2)
    plt.plot(df["cum_market"], label="Buy & Hold")
    plt.plot(df["cum_strategy"], label="Strategy")
    plt.legend()

    plt.tight_layout()
    plt.savefig("result.png")
