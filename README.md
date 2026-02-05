Project Overview

This project implements an end-to-end model-driven portfolio management workflow for GMF Investments.
It combines time-series forecasting, Modern Portfolio Theory (MPT), and backtesting to support evidence-based investment decisions.

Assets analyzed:

TSLA – high-growth, high-volatility equity

SPY – diversified U.S. equity market proxy

BND – U.S. bond market proxy for stability

Task 1 — Data Preprocessing & Exploratory Analysis

Objective: Load, clean, and explore historical market data to prepare it for modeling.

Key steps:

Retrieved historical data (2015–2026) using yfinance

Cleaned and aligned price data

Computed daily returns and rolling volatility

Performed stationarity testing (ADF)

Calculated risk metrics (VaR, Sharpe Ratio)

Outputs:

data/processed/adj_close_wide.csv

data/processed/daily_returns.csv

EDA visualizations and summary insights

Task 2 — Time Series Forecasting (ARIMA vs LSTM)

Objective: Forecast a market signal and evaluate multiple models.

Approach:

Forecasted rolling volatility (21-day annualized) instead of raw prices

Compared:

Naive baseline

Rolling mean

ARIMA (auto)

LSTM

Evaluated using MAE, RMSE, MAPE

Key insight:
ARIMA often performs competitively on volatility due to persistence, while LSTM may overfit financial time series.

Task 3 — Forecast Future Market Trends (TSLA)

Objective: Generate forward-looking TSLA price forecasts and interpret them for decision-making.

Approach:

Modeled log-price of TSLA using ARIMA

Forecasted 6–12 months ahead

Visualized forecasts with 95% confidence intervals

Analyzed trend direction, uncertainty growth, and reliability

Key insight:
Forecast uncertainty widens significantly over longer horizons, consistent with the Efficient Market Hypothesis.

Task 4 — Portfolio Optimization (Modern Portfolio Theory)

Objective: Construct an optimal portfolio using forecast-informed expectations.

Approach:

Expected returns

TSLA: forecast-based return (analyst “view”)

SPY & BND: historical annualized mean returns

Computed historical covariance matrix

Generated Efficient Frontier using MPT

Identified:

Maximum Sharpe Ratio portfolio

Minimum Volatility portfolio

Outputs:

Efficient Frontier plot

Covariance heatmap

Final recommended portfolio weights and metrics

Task 5 — Strategy Backtesting

Objective: Validate the optimized portfolio against a benchmark.

Approach:

Backtested over the last year of data

Strategy: optimized portfolio from Task 4 (buy-and-hold)

Benchmark: 60% SPY / 40% BND

Compared cumulative returns and risk metrics

Metrics:

Total return

Annualized return

Sharpe ratio

Maximum drawdown

Conclusion:
The backtest provides an initial validation of the model-driven approach but is limited by short horizon, no transaction costs, and static weights.

Key Takeaways

Forecasts are most useful as inputs, not standalone predictions

Volatility forecasting is more reliable than price prediction

Combining forecasts with MPT improves risk-aware allocation

Backtesting is essential but must be interpreted cautiously