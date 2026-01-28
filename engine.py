from backtester.market_data import MarketData
from backtester.strategy import MovingAverageStrategy
from backtester.sizing import FixedFractionSizer
from backtester.execution import ExecutionEngine
from backtester.portfolio import Portfolio
from backtester.risk import DrawdownRiskManager
from backtester.performance import Performance
import os

# -------------------- PATH SETUP --------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "data", "data.csv")

# -------------------- COMPONENTS --------------------
data = MarketData(DATA_PATH)

# Small windows to force trades (testing)
strategy = MovingAverageStrategy(short=5, long=10)

sizer = FixedFractionSizer(fraction=0.1)
execution = ExecutionEngine()
portfolio = Portfolio()
risk = DrawdownRiskManager()

print("🚀 Backtest started...\n")

# -------------------- EVENT LOOP --------------------
while True:
    bar = data.next_bar()
    if bar is None:
        break

    timestamp, row = bar
    price = row["close"]

    signal = strategy.on_bar(price)
    equity = portfolio.cash + portfolio.position * price

    if not risk.allow_trade(equity):
        print("🛑 Risk limit breached. Trading stopped.")
        break

    fill = None

    if signal == "LONG" and portfolio.position == 0:
        qty = sizer.size(equity, price)
        fill = execution.execute("BUY", price, qty)
        print(f"📈 BUY  | {timestamp.date()} | Price: {price:.2f} | Qty: {qty}")

    elif signal == "FLAT" and portfolio.position > 0:
        fill = execution.execute("SELL", price, portfolio.position)
        print(f"📉 SELL | {timestamp.date()} | Price: {price:.2f} | Qty: {portfolio.position}")

    # ✅ MUST BE INSIDE LOOP
    portfolio.update(fill, price, timestamp)

# -------------------- SUMMARY --------------------
print("\n📊 BACKTEST COMPLETE")
print("=" * 40)

if len(portfolio.trades) == 0:
    print("❌ NO TRADES EXECUTED")
else:
    print(f"✅ Total Trades: {len(portfolio.trades)}\n")
    for trade in portfolio.trades:
        print(
            f"{trade['timestamp'].date()} | "
            f"{trade['side']} | "
            f"Price: {trade['price']:.2f} | "
            f"Qty: {trade['quantity']}"
        )

# -------------------- PERFORMANCE --------------------
perf = Performance(portfolio.equity_curve)

print("\n📈 PERFORMANCE METRICS")
print(f"Sharpe Ratio: {round(perf.sharpe(), 2)}")
print(f"Max Drawdown: {round(perf.max_drawdown(), 2)}")
# -------- EXPORT TRADES --------
portfolio.export_trades("data/trades.csv")

import matplotlib.pyplot as plt

plt.figure(figsize=(10, 4))
plt.plot(portfolio.equity_curve)
plt.title("Equity Curve (Portfolio Value Over Time)")
plt.xlabel("Time")
plt.ylabel("Equity")
plt.grid(True)
plt.tight_layout()
plt.show()
