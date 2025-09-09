import os
from dataclasses import dataclass


# Optional: load .env if present
try:
from dotenv import load_dotenv # type: ignore
load_dotenv()
except Exception:
pass


@dataclass
class Settings:
# Binance
binance_api_key: str = os.getenv("BINANCE_API_KEY", "")
binance_api_secret: str = os.getenv("BINANCE_API_SECRET", "")


# Email (use an app password if using Gmail)
mail_sender: str = os.getenv("MAIL_SENDER", "")
mail_password: str = os.getenv("MAIL_PASSWORD", "")
mail_smtp_host: str = os.getenv("MAIL_SMTP_HOST", "smtp.gmail.com")
mail_smtp_port: int = int(os.getenv("MAIL_SMTP_PORT", "465"))


# Newsletter
recipients_csv: str = os.getenv("RECIPIENTS_CSV", "subscribers.csv")
charts_dir: str = os.getenv("CHARTS_DIR", "charts")
output_dir: str = os.getenv("OUTPUT_DIR", "output")
top_pairs_limit: int = int(os.getenv("TOP_PAIRS_LIMIT", "50"))


# AI (optional)
openai_api_key: str = os.getenv("OPENAI_API_KEY", "")
ai_model: str = os.getenv("AI_MODEL", "gpt-4o-mini")


settings = Settings()