class MovingAverageStrategy:
    def __init__(self, short=5, long=10):
        self.short = short
        self.long = long
        self.prices = []
        self.prev_signal = None

    def on_bar(self, price):
        self.prices.append(price)

        if len(self.prices) < self.long:
            return None

        short_ma = sum(self.prices[-self.short:]) / self.short
        long_ma = sum(self.prices[-self.long:]) / self.long

        signal = None

        if short_ma > long_ma and self.prev_signal != "LONG":
            signal = "LONG"
            self.prev_signal = "LONG"

        elif short_ma < long_ma and self.prev_signal == "LONG":
            signal = "FLAT"
            self.prev_signal = "FLAT"

        return signal
