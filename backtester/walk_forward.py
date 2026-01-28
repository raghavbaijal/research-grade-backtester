import pandas as pd
import tempfile
import os

from backtester.market_data import MarketData
from backtester.strategy import MovingAverageStrategy
from backtester.sizing import FixedFractionSizer
from backtester.execution import ExecutionEngine
from backtester.portfolio import Portfolio
from backtester.risk import DrawdownRiskManager
from backtester.performance import Performance


class WalkForwardValidator:
    """
    Research-grade walk-forward validation
    """

    def __init__(self, csv_path, train_size, test_size, step_size):
        self.csv_path = csv_path
        self.train_size = train_size
        self.test_size = test_size
        self.step_size = step_size

        self.full_data = pd.read_csv(csv_path, parse_dates=["timestamp"])

    def run(self):
        results = []
        start = 0

        while start + self.train_size + self.test_size <= len(self.full_data):

            # -------- SPLIT DATA --------
            train_df = self.full_data.iloc[start : start + self.train_size]
            test_df = self.full_data.iloc[
                start + self.train_size :
                start + self.train_size + self.test_size
            ]

            sharpe, max_dd = self._run_test_window(test_df)

            results.append({
                "train_start": train_df["timestamp"].iloc[0],
                "train_end": train_df["timestamp"].iloc[-1],
                "test_start": test_df["timestamp"].iloc[0],
                "test_end": test_df["timestamp"].iloc[-1],
                "sharpe": round(sharpe, 2),
                "max_drawdown": round(max_dd, 2)
            })

            start += self.step_size

        return pd.DataFrame(results)

    def _run_test_window(self, test_df):
        """
        Runs your EXISTING engine logic on test data
        """

        # Save test window temporarily
        with tempfile.NamedTemporaryFile(delete=False, suffix=".csv") as tmp:
            test_df.to_csv(tmp.name, index=False)
            temp_path = tmp.name

        # ----- STANDARD BACKTEST -----
        data = MarketData(temp_path)
        strategy = MovingAverageStrategy(short=5, long=10)
        sizer = FixedFractionSizer()
        execution = ExecutionEngine()
        portfolio = Portfolio()
        risk = DrawdownRiskManager()

        while True:
            bar = data.next_bar()
            if bar is None:
                break

            _, row = bar
            price = float(row["close"])

            signal = strategy.on_bar(price)
            equity = portfolio.cash + portfolio.position * price

            if not risk.allow_trade(equity):
                break

            fill = None
            if signal == "LONG" and portfolio.position == 0:
                qty = sizer.size(equity, price)
                fill = execution.execute("BUY", price, qty)

            elif signal == "FLAT" and portfolio.position > 0:
                fill = execution.execute("SELL", price, portfolio.position)

            portfolio.update(fill, price)

        perf = Performance(portfolio.equity_curve)
        os.remove(temp_path)

        return perf.sharpe(), perf.max_drawdown()
