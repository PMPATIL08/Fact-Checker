from datetime import datetime


def build_html(summary_text: str, movers_cid: str = "movers_chart", candle_sections: list | None = None) -> str:
date = datetime.now().strftime("%B %d, %Y")
candle_sections = candle_sections or []


candles_html = "".join(
f"""
<h3 style='margin:16px 0 8px;'>📈 {sym}</h3>
<img src="cid:{cid}" alt="{sym} Candlestick" style="max-width:100%;border-radius:8px;"/>
""" for sym, cid in candle_sections
)


return f"""
<html>
<head>
<meta charset='utf-8' />
<style>
body {{ font-family: Arial, sans-serif; background:#f7f8fa; margin:0; padding:24px; }}
.card {{ max-width: 800px; margin: auto; background:#fff; padding:24px; border-radius:12px; box-shadow:0 6px 24px rgba(0,0,0,0.06); }}
h1 {{ margin-top:0; }}
.muted {{ color:#555; }}
.divider {{ height:1px; background:#eee; margin:16px 0; }}
</style>
</head>
<body>
<div class="card">
<h1>Crypto Market Newsletter</h1>
<div class="muted">{date}</div>


<h2 style='margin-top:24px;'>Summary</h2>
<p>{summary_text}</p>


<div class="divider"></div>
<h2>Top Movers</h2>
<img src="cid:{movers_cid}" alt="Top Movers" style="max-width:100%;border-radius:8px;"/>


<div class="divider"></div>
<h2>Spotlight Charts</h2>
{candles_html}


<div class="divider"></div>
<p class="muted" style='font-size:12px;'>You are receiving this because you subscribed to our crypto insights. Unsubscribe anytime.</p>
</div>
</body>
</html>
"""