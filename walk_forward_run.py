from backtester.walk_forward import WalkForwardValidator
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "data", "data.csv")

wf = WalkForwardValidator(
    csv_path=DATA_PATH,
    train_size=500,   # ~2 years
    test_size=250,    # ~1 year
    step_size=250     # roll yearly
)

results = wf.run()
print(results)
