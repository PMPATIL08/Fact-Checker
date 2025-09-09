from src.data.fetch_binance import fetch_top_candle_data
from src.analysis.indicators import calculate_indicators
from src.analysis.volume_heatmap import create_volume_heatmap
from src.emailer import send_newsletter
from src.utils.config import settings


import pandas as pd
from pathlib import Path


def main():
# Fetch candle data
print("Fetching top candle data...")
df = fetch_top_candle_data(limit=settings.top_pairs_limit)


# Calculate indicators
df = calculate_indicators(df)


# Save all data
output_file = Path(settings.output_dir) / 'all_data.csv'
Path(settings.output_dir).mkdir(parents=True, exist_ok=True)
df.to_csv(output_file, index=False)
print(f"Saved CSV to {output_file}")


# Generate volume heatmap
heatmap_file = Path(settings.output_dir) / 'volume_heatmap.png'
create_volume_heatmap(df, str(heatmap_file))
print(f"Saved volume heatmap to {heatmap_file}")


# Prepare HTML newsletter (simplified)
html_content = f"""
<h1>Crypto Market Newsletter</h1>
<p>Top movers chart below:</p>
<img src='cid:movers_chart'>
<p>Volume heatmap:</p>
<img src='cid:volume_heatmap'>
"""


# Prepare charts for email
movers_chart = heatmap_file # Replace with actual movers chart file path
candle_charts = [] # Replace with list of (symbol, chart_path) tuples if generated


# Load recipients
recipients = pd.read_csv(settings.recipients_csv)['email'].tolist()


# Send newsletter
send_newsletter(html_content, recipients, str(movers_chart), candle_charts)


if __name__ == '__main__':
main()