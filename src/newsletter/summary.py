from __future__ import annotations
import os
from datetime import datetime
from typing import List, Dict


from src.utils.config import settings


try:
from openai import OpenAI # new SDK
except Exception:
OpenAI = None




def _fallback_summary(gainers: List[Dict], losers: List[Dict]) -> str:
date = datetime.now().strftime("%B %d, %Y")
top_g = ", ".join([f"{x['symbol']} {float(x['pct_change']):+.2f}%" for x in gainers[:5]])
top_l = ", ".join([f"{x['symbol']} {float(x['pct_change']):+.2f}%" for x in losers[:5]])
return (
f"Market Update — {date}: Top gainers were {top_g}. "
f"On the downside, {top_l}. Overall, volatility clustered around high-volume USDT pairs."
)




def generate_summary(gainers_df, losers_df) -> str:
gainers = gainers_df[["symbol", "pct_change"]].to_dict(orient="records")
losers = losers_df[["symbol", "pct_change"]].to_dict(orient="records")


if not settings.openai_api_key or OpenAI is None:
return _fallback_summary(gainers, losers)


try:
client = OpenAI(api_key=settings.openai_api_key)
prompt = (
"Write a concise, professional crypto market note (90-140 words). "
"Summarize notable moves from this data. Avoid hype; be objective.\n"
f"Gainers: {gainers}\nLosers: {losers}"
)
resp = client.chat.completions.create(
model=settings.ai_model,
messages=[{"role": "user", "content": prompt}],
temperature=0.6,
max_tokens=180,
)
return resp.choices[0].message.content.strip()
except Exception:
return _fallback_summary(gainers, losers)