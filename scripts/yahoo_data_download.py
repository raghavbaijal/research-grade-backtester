import yfinance as yf
import pandas as pd
import os

def download_yahoo_data():
    ticker = "AAPL"
    start = "2018-01-01"
    end = "2024-01-01"

    print("Downloading data from Yahoo Finance...")

    df = yf.download(ticker, start=start, end=end, progress=False)

    if df.empty:
        raise RuntimeError("Yahoo Finance returned EMPTY data")

    df.reset_index(inplace=True)

    df = df.rename(columns={
        "Date": "timestamp",
        "Open": "open",
        "High": "high",
        "Low": "low",
        "Close": "close",
        "Volume": "volume"
    })

    df = df[["timestamp", "open", "high", "low", "close", "volume"]]

    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    DATA_DIR = os.path.join(BASE_DIR, "data")
    os.makedirs(DATA_DIR, exist_ok=True)

    output_path = os.path.join(DATA_DIR, "data.csv")
    df.to_csv(output_path, index=False)

    print("✅ Data saved to:", output_path)

    return df   # 👈 THIS IS THE KEY


if __name__ == "__main__":
    df = download_yahoo_data()

    # ✅ now df EXISTS here
    print("Rows:", len(df))
    print("Date range:", df["timestamp"].min(), "→", df["timestamp"].max())
    print("NaNs:\n", df.isna().sum())
