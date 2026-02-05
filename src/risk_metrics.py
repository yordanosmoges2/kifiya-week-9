import numpy as np
import pandas as pd

from .config import TRADING_DAYS

def historical_var(returns: pd.Series, alpha: float = 0.05) -> float:
    """
    Historical Value at Risk (VaR) at level (1-alpha).
    alpha=0.05 -> 95% VaR is 5th percentile of returns.
    """
    r = returns.dropna()
    return float(np.quantile(r, alpha))

def sharpe_ratio(returns: pd.Series, rf_annual: float = 0.02) -> float:
    """
    Annualized Sharpe ratio using daily returns.
    """
    r = returns.dropna()
    rf_daily = (1 + rf_annual) ** (1 / TRADING_DAYS) - 1
    excess = r - rf_daily
    return float((excess.mean() / excess.std()) * np.sqrt(TRADING_DAYS))
