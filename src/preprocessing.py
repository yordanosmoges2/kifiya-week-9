import pandas as pd

PRICE_COLS = ["Open", "High", "Low", "Close", "Adj Close", "Volume"]

def clean_prices(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()

    # If MultiIndex columns exist, flatten them
    if isinstance(out.columns, pd.MultiIndex):
        out.columns = [c[0] for c in out.columns]

    # Drop duplicated column names (keep the first)
    out = out.loc[:, ~out.columns.duplicated()]

    if "Date" not in out.columns:
        raise ValueError("Missing 'Date' column.")
    if "Ticker" not in out.columns:
        raise ValueError("Missing 'Ticker' column.")

    out["Date"] = pd.to_datetime(out["Date"])
    out = out.sort_values(["Ticker", "Date"]).reset_index(drop=True)

    numeric_cols = [c for c in PRICE_COLS if c in out.columns]

    # Convert each numeric column safely (guarantee Series)
    for c in numeric_cols:
        if isinstance(out[c], pd.DataFrame):
            # If still duplicated somehow, pick the first column
            out[c] = out[c].iloc[:, 0]
        out[c] = pd.to_numeric(out[c], errors="coerce")

    out = out.set_index("Date")
    out[numeric_cols] = out.groupby("Ticker")[numeric_cols].ffill()
    out[numeric_cols] = out.groupby("Ticker")[numeric_cols].bfill()

    return out

def make_adj_close_wide(df_indexed: pd.DataFrame) -> pd.DataFrame:
    tmp = df_indexed.reset_index()
    if "Adj Close" not in tmp.columns:
        raise ValueError("Column 'Adj Close' not found.")
    return tmp.pivot(index="Date", columns="Ticker", values="Adj Close").sort_index()
