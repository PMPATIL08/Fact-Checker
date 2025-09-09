import os
import mplfinance as mpf
import pandas as pd


DEFAULT_STYLE = "yahoo" # nice readable theme




def plot_candlestick(df: pd.DataFrame, symbol: str, save_dir: str) -> str:
"""
df columns: timestamp (ms), open, high, low, close, volume
Returns path to saved PNG.
"""
os.makedirs(save_dir, exist_ok=True)
data = df.copy()
data["Date"] = pd.to_datetime(data["timestamp"], unit="ms")
data = data.set_index("Date")[ ["open", "high", "low", "close", "volume"] ]
data.columns = [c.capitalize() for c in data.columns]


path = os.path.join(save_dir, f"{symbol}_candles.png")
mpf.plot(
data,
type="candle",
volume=True,
mav=(7, 25),
style=DEFAULT_STYLE,
title=f"{symbol} — Candlesticks",
savefig=path,
)
return path