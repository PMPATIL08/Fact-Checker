import os
import matplotlib.pyplot as plt
import pandas as pd




def plot_top_movers(gainers: pd.DataFrame, losers: pd.DataFrame, save_dir: str, filename: str = "movers.png") -> str:
os.makedirs(save_dir, exist_ok=True)
g = gainers[["symbol", "pct_change"]].copy()
l = losers[["symbol", "pct_change"]].copy()


labels = list(g["symbol"]) + list(l["symbol"])
values = list(g["pct_change"]) + list(l["pct_change"])


plt.figure(figsize=(12, 6))
colors = ["green"] * len(g) + ["red"] * len(l)
plt.bar(labels, values, color=colors)
plt.title("Top Gainers & Losers (last candle)")
plt.ylabel("% Change")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()


out_path = os.path.join(save_dir, filename)
plt.savefig(out_path, dpi=150)
plt.close()
return out_path