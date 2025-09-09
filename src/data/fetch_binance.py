from __future__ import annotations
import time
from typing import List, Dict
import pandas as pd
from concurrent.futures import ThreadPoolExecutor, as_completed
from binance.client import Client
from binance.exceptions import BinanceAPIException


from src.utils.config import settings


_client = Client(settings.binance_api_key, settings.binance_api_secret)




def get_top_usdt_pairs(limit: int = 50) -> List[str]:
"""Return top USDT symbols by quote volume."""
tickers = _client.get_ticker()
usdt = [t for t in tickers if t["symbol"].endswith("USDT")]
usdt.sort(key=lambda x: float(x["quoteVolume"]), reverse=True)
return [t["symbol"] for t in usdt[:limit]]




def fetch_ohlcv(symbol: str, interval: str = Client.KLINE_INTERVAL_1HOUR, limit: int = 100) -> pd.DataFrame:
"""Fetch OHLCV klines and return a DataFrame with columns timestamp, open, high, low, close, volume."""
klines = _client.get_klines(symbol=symbol, interval=interval, limit=limit)
cols = ["timestamp", "open", "high", "low", "close", "volume",
"close_time", "quote_asset_volume", "trades",
"taker_buy_base", "taker_buy_quote", "ignore"]
df = pd.DataFrame(klines, columns=cols)
df = df[["timestamp", "open", "high", "low", "close", "volume"]].astype({
"timestamp": int,
"open": float,
"high": float,
"low": float,
"close": float,
"volume": float,
})
return df




def fetch_many_latest_hour(symbols: List[str]) -> pd.DataFrame:
"""Fetch only the latest candle (limit=1) for many symbols concurrently."""
rows: List[Dict] = []


def _one(sym: str):
try:
data = fetch_ohlcv(sym, limit=1)
if not data.empty:
r = data.iloc[0].to_dict()
r["symbol"] = sym
return r
except BinanceAPIException as e:
print(f"Binance error for {sym}: {e.status_code} {e.message}")
except Exception as e:
print(f"Error for {sym}: {e}")
return None


with ThreadPoolExecutor(max_workers=12) as ex:
futs = [ex.submit(_one, s) for s in symbols]
for f in as_completed(futs):
row = f.result()
if row:
rows.append(row)
time.sleep(0.02) # gentle pacing


return pd.DataFrame(rows)