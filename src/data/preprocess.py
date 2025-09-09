import pandas as pd


KEY_COLS = ["symbol", "timestamp", "open", "high", "low", "close", "volume"]


def compute_metrics(df: pd.DataFrame) -> pd.DataFrame:
"""Add percentage change, spread, close/open, notional volume."""
if "symbol" not in df.columns:
# If symbol isn't in columns (when using single-DF OHLCV), skip symbol-level metrics
df = df.copy()
df["pct_change"] = df["close"].pct_change() * 100
return df


out = df.copy()
out["pct_change"] = (out["close"] - out["open"]) / out["open"] * 100
out["hl_spread_pct"] = (out["high"] - out["low"]) / out["low"].replace(0, pd.NA) * 100
out["close_open_ratio"] = out["close"] / out["open"].replace(0, pd.NA)
out["notional_usdt"] = out["volume"] * out["close"]
return out




def top_movers(df: pd.DataFrame, k: int = 10):
gainers = df.sort_values("pct_change", ascending=False).head(k)
losers = df.sort_values("pct_change", ascending=True).head(k)
sudden = df[df["pct_change"].abs() > 3]
return gainers, losers, sudden