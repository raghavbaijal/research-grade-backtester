# backtester/risk.py
class DrawdownRiskManager:
    def __init__(self, max_drawdown=0.2):
        self.max_dd = max_drawdown
        self.peak = None

    def allow_trade(self, equity):
        if self.peak is None:
            self.peak = equity

        self.peak = max(self.peak, equity)
        drawdown = (self.peak - equity) / self.peak
        return drawdown <= self.max_dd
