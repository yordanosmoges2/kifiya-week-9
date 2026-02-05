import os
import pandas as pd

from src.config import START_DATE, END_DATE, TICKERS
from src.data_fetch import fetch_all
from src.preprocessing import clean_prices, make_adj_close_wide
from src.features import daily_returns, rolling_volatility
from src.risk_metrics import historical_var, sharpe_ratio

def main():
    os.makedirs("data/raw", exist_ok=True)
    os.makedirs("data/processed", exist_ok=True)

    # 1) Fetch
    df_raw = fetch_all(list(TICKERS.keys()), START_DATE, END_DATE)
    df_raw.to_csv("data/raw/yfinance_raw.csv", index=False)

    # 2) Clean
    df_clean = clean_prices(df_raw)
    df_clean.reset_index().to_csv("data/processed/clean_long.csv", index=False)

    # 3) Wide adj close
    adj = make_adj_close_wide(df_clean)
    adj.to_csv("data/processed/adj_close_wide.csv")

    # 4) Returns + risk metrics
    rets = daily_returns(adj)
    rets.to_csv("data/processed/daily_returns.csv")

    # Risk summary
    summary = []
    for t in rets.columns:
        summary.append({
            "Ticker": t,
            "VaR_95_daily": historical_var(rets[t], 0.05),
            "VaR_99_daily": historical_var(rets[t], 0.01),
            "Sharpe_annual": sharpe_ratio(rets[t], rf_annual=0.02),
        })
    risk_df = pd.DataFrame(summary).set_index("Ticker")
    risk_df.to_csv("data/processed/risk_summary.csv")

    # Rolling volatility (example window)
    vol21 = rolling_volatility(rets, window=21)
    vol21.to_csv("data/processed/rolling_vol_21.csv")

    print("Task 1 pipeline complete.")
    print(risk_df)

if __name__ == "__main__":
    main()
