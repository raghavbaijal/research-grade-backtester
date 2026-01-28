# backtester/performance.py
import numpy as np

class Performance:
    def __init__(self, equity_curve):
        self.equity = np.array(equity_curve)
        self.returns = np.diff(self.equity) / self.equity[:-1]

    def sharpe(self):
        return np.mean(self.returns) / np.std(self.returns) * np.sqrt(252)

    def max_drawdown(self):
        peak = self.equity[0]
        max_dd = 0
        for v in self.equity:
            peak = max(peak, v)
            max_dd = max(max_dd, (peak - v) / peak)
        return max_dd
