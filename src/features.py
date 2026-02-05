import numpy as np
import pandas as pd

from .config import TRADING_DAYS

def daily_returns(adj_close_wide: pd.DataFrame) -> pd.DataFrame:
    return adj_close_wide.pct_change().dropna()

def rolling_volatility(returns: pd.DataFrame, window: int = 21) -> pd.DataFrame:
    # Annualized rolling volatility
    return returns.rolling(window).std() * np.sqrt(TRADING_DAYS)

def rolling_mean_return(returns: pd.DataFrame, window: int = 21) -> pd.DataFrame:
    # Annualized rolling mean return
    return returns.rolling(window).mean() * TRADING_DAYS
