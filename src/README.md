# Crypto Market Newsletter

A Python-based application that fetches cryptocurrency market data from Binance, analyzes it, generates charts, and sends an email newsletter to subscribers.

## Features

* Fetch top USDT trading pairs from Binance
* Calculate key metrics: percentage change, high-low spread, close/open ratio, volume in USDT
* Compute technical indicators: Moving Averages (MA), Exponential Moving Averages (EMA), Relative Strength Index (RSI)
* Generate candlestick charts, top movers bar charts, and volume heatmaps
* Optional AI-generated market summary
* Send newsletter emails with embedded charts to subscribers

## Tech Stack

* Python 3.11+
* Binance API for real-time data
* Pandas for data manipulation
* Matplotlib, Seaborn, mplfinance for visualization
* OpenAI API for AI-generated summaries (optional)
* SMTP for email delivery

## Folder Structure

```
src/
├── analysis/
│   ├── sentiment.py
│   ├── volume_heatmap.py
│   └── indicators.py
├── data/
│   └── fetch_binance.py
├── emailer.py
├── utils/
│   └── config.py
└── main.py
```

## Setup Instructions

1. Clone the repository.
2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```
3. Create a `.env` file with your API keys and email credentials:

   ```dotenv
   BINANCE_API_KEY=your_binance_key
   BINANCE_API_SECRET=your_binance_secret
   OPENAI_API_KEY=your_openai_key
   MAIL_SENDER=your_email@example.com
   MAIL_PASSWORD=your_email_password
   RECIPIENTS_CSV=subscribers.csv
   ```
4. Add subscriber emails in `subscribers.csv` (single column: `email`).

## Running the Application

```bash
python -m src.main
```

This will:

* Fetch the latest cryptocurrency data
* Generate CSV reports and charts
* Compose and send the newsletter to all subscribers

## Notes

* Ensure less than 10 concurrent requests to avoid Binance API rate limits.
* Charts are saved locally in the `output` directory.
* AI-generated summaries require a valid OpenAI API key.
