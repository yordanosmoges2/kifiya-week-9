import numpy as np
import pandas as pd
from src.risk_metrics import historical_var, sharpe_ratio

def test_historical_var():
    r = pd.Series([0.01, -0.02, 0.03, -0.01, 0.00])
    v = historical_var(r, 0.05)
    # 5th percentile should be near min for small sample
    assert v <= 0

def test_sharpe_ratio_runs():
    r = pd.Series(np.random.normal(0.001, 0.02, size=300))
    s = sharpe_ratio(r, rf_annual=0.0)
    assert isinstance(s, float)
