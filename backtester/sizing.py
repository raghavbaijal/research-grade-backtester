# backtester/sizing.py
class FixedFractionSizer:
    def __init__(self, fraction=0.1):
        self.fraction = fraction

    def size(self, equity, price):
        capital = equity * self.fraction
        return int(capital // price)
