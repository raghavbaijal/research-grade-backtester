# Research-Grade Algorithmic Trading Backtester

## Overview
This project implements a **research-grade, event-driven backtesting engine** designed to simulate real-world algorithmic trading conditions.  
It emphasizes correctness, risk management, and out-of-sample validation over raw profitability.

## Key Features
- Event-driven backtesting architecture
- Bar-by-bar market data processing (no look-ahead bias)
- Modular strategy, execution, portfolio, and risk layers
- Transaction cost and slippage modeling
- Trade logging with per-trade PnL
- Walk-forward validation for out-of-sample testing
- Risk-adjusted performance metrics (Sharpe, Max Drawdown)

## Architecture
MarketData → Strategy → Position Sizer → Execution → Portfolio → Risk → Performance

## Walk-Forward Validation
The system supports walk-forward validation by rolling training and testing windows through historical data to evaluate strategy robustness and performance decay on unseen data.

## How to Run

### 1. Setup
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

## Download 
python scripts/yahoo_data_download.py

## Run Backtest
python engine.py

## Run Walk-Forward Validation
python walk_forward_run.py
