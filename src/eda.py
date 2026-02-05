import matplotlib.pyplot as plt
import pandas as pd

def plot_adj_close(adj_close: pd.DataFrame):
    ax = adj_close.plot(title="Adjusted Close Price")
    ax.set_xlabel("Date")
    ax.set_ylabel("Adj Close")
    plt.show()

def plot_returns_hist(returns: pd.DataFrame):
    fig, axes = plt.subplots(1, returns.shape[1], figsize=(18, 5), sharey=True)
    for ax, col in zip(axes, returns.columns):
        ax.hist(returns[col], bins=80)
        ax.set_title(f"{col} Daily Returns")
        ax.set_xlabel("Daily Return")
    axes[0].set_ylabel("Frequency")
    plt.tight_layout()
    plt.show()

def plot_rolling_vol(rolling_vol: pd.DataFrame, window: int):
    ax = rolling_vol.plot(title=f"Rolling {window}D Annualized Volatility")
    ax.set_xlabel("Date")
    ax.set_ylabel("Annualized Vol")
    plt.show()
