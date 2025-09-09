import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from pathlib import Path


def create_volume_heatmap(df: pd.DataFrame, output_path: str):
"""Generates a volume heatmap and saves to output path"""
pivot = df.pivot(index='Symbol', columns='Time', values='Volume (USDT)')
plt.figure(figsize=(12, 8))
sns.heatmap(pivot, cmap='viridis', linewidths=0.5)
plt.title('Volume Heatmap')
plt.tight_layout()
Path(output_path).parent.mkdir(parents=True, exist_ok=True)
plt.savefig(output_path)
plt.close()