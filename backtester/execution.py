# backtester/execution.py
class ExecutionEngine:
    def __init__(self, slippage=0.001, commission=0.0005):
        self.slippage = slippage
        self.commission = commission

    def execute(self, side, price, quantity):
        if side == "BUY":
            fill_price = price * (1 + self.slippage)
        else:
            fill_price = price * (1 - self.slippage)

        cost = fill_price * quantity * self.commission

        return {
            "side": side,
            "price": fill_price,
            "quantity": quantity,
            "cost": cost
        }
