import pandas as pd
import yfinance as yf

PRICE_COLS = ["Open", "High", "Low", "Close", "Adj Close", "Volume"]

def fetch_asset(ticker: str, start: str, end: str) -> pd.DataFrame:
    """
    Fetch a SINGLE ticker to avoid MultiIndex columns.
    """
    df = yf.download(ticker, start=start, end=end, auto_adjust=False, progress=False)

    # Ensure columns are normal strings, not MultiIndex
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = [c[0] for c in df.columns]

    df = df.reset_index()
    df["Ticker"] = ticker

    keep = ["Date"] + [c for c in PRICE_COLS if c in df.columns] + ["Ticker"]
    return df[keep]

def fetch_all(tickers: list[str], start: str, end: str) -> pd.DataFrame:
    frames = [fetch_asset(t, start, end) for t in tickers]
    return pd.concat(frames, ignore_index=True)
