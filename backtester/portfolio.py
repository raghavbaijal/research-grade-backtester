import csv
import os

class Portfolio:
    def __init__(self, initial_capital=100_000):
        self.cash = initial_capital
        self.position = 0
        self.entry_price = None

        self.equity_curve = []
        self.trades = []

    def update(self, fill, market_price, timestamp=None):
        trade_pnl = None

        if fill:
            if fill["side"] == "BUY":
                self.position += fill["quantity"]
                self.cash -= fill["price"] * fill["quantity"] + fill["cost"]
                self.entry_price = fill["price"]

                self.trades.append({
                    "timestamp": timestamp,
                    "side": "BUY",
                    "price": fill["price"],
                    "quantity": fill["quantity"],
                    "pnl": None
                })

            elif fill["side"] == "SELL":
                self.position -= fill["quantity"]
                self.cash += fill["price"] * fill["quantity"] - fill["cost"]

                trade_pnl = (fill["price"] - self.entry_price) * fill["quantity"]
                self.entry_price = None

                self.trades.append({
                    "timestamp": timestamp,
                    "side": "SELL",
                    "price": fill["price"],
                    "quantity": fill["quantity"],
                    "pnl": round(trade_pnl, 2)
                })

        equity = self.cash + self.position * market_price
        self.equity_curve.append(equity)
        return equity

    def export_trades(self, output_path="data/trades.csv"):
        if not self.trades:
            print("⚠️ No trades to export")
            return

        os.makedirs(os.path.dirname(output_path), exist_ok=True)

        with open(output_path, mode="w", newline="") as f:
            writer = csv.DictWriter(
                f,
                fieldnames=["timestamp", "side", "price", "quantity", "pnl"]
            )
            writer.writeheader()
            for trade in self.trades:
                writer.writerow(trade)

        print(f"✅ Trades exported to {output_path}")
