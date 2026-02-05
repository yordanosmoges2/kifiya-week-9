import pandas as pd
from src.preprocessing import clean_prices, make_adj_close_wide

def test_clean_prices_no_missing_after_fill():
    df = pd.DataFrame({
        "Date": ["2020-01-01", "2020-01-02", "2020-01-03"],
        "Adj Close": [1.0, None, 1.2],
        "Open": [1.0, None, 1.2],
        "High": [1.1, None, 1.3],
        "Low": [0.9, None, 1.1],
        "Close": [1.0, None, 1.2],
        "Volume": [10, None, 12],
        "Ticker": ["TSLA", "TSLA", "TSLA"]
    })
    out = clean_prices(df)
    assert out.isna().sum().sum() == 0

def test_make_adj_close_wide_shape():
    df = pd.DataFrame({
        "Date": ["2020-01-01", "2020-01-01", "2020-01-02", "2020-01-02"],
        "Adj Close": [10, 20, 11, 21],
        "Ticker": ["TSLA", "SPY", "TSLA", "SPY"]
    })
    df["Date"] = pd.to_datetime(df["Date"])
    df = df.set_index("Date")
    wide = make_adj_close_wide(df)
    assert wide.shape == (2, 2)
    assert set(wide.columns) == {"TSLA", "SPY"}
