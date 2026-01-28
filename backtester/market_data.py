import pandas as pd

class MarketData:
    def __init__(self, csv_path):
        self.data = pd.read_csv(csv_path, parse_dates=["timestamp"])

        if self.data.empty:
            raise ValueError("Market data CSV is empty")

        # ✅ FORCE numeric types (CRITICAL)
        numeric_cols = ["open", "high", "low", "close", "volume"]
        for col in numeric_cols:
            self.data[col] = pd.to_numeric(self.data[col], errors="coerce")

        # Drop rows with bad data
        self.data.dropna(inplace=True)

        self.data.set_index("timestamp", inplace=True)
        self._iterator = self.data.iterrows()

    def next_bar(self):
        try:
            return next(self._iterator)
        except StopIteration:
            return None
