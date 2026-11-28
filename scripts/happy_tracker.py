import json
import os
import smtplib
from datetime import datetime, timedelta
from email.message import EmailMessage
from pathlib import Path
from zoneinfo import ZoneInfo

import yfinance as yf

TICKERS = {"BTC": "BTC-USD", "Cerebras": "CBRS"}
THRESHOLD_PCT = 5.0
COOLDOWN_HOURS = 3
DAILY_HOUR_PT = 10
PT = ZoneInfo("America/Los_Angeles")
STATE_FILE = Path("tracker_state.json")

SMTP_HOST = os.environ.get("SMTP_HOST", "smtp.gmail.com")
SMTP_PORT = int(os.environ.get("SMTP_PORT", "465"))
SMTP_USER = os.environ["SMTP_USER"]
SMTP_PASS = os.environ["SMTP_PASS"]
TO_EMAIL = os.environ.get("TO_EMAIL", SMTP_USER)


def load_state() -> dict:
    return json.loads(STATE_FILE.read_text()) if STATE_FILE.exists() else {}


def save_state(state: dict) -> None:
    STATE_FILE.write_text(json.dumps(state, indent=2))


def send_email(subject: str, body: str) -> None:
    msg = EmailMessage()
    msg["Subject"] = subject
    msg["From"] = SMTP_USER
    msg["To"] = TO_EMAIL
    msg.set_content(body)
    with smtplib.SMTP_SSL(SMTP_HOST, SMTP_PORT) as smtp:
        smtp.login(SMTP_USER, SMTP_PASS)
        smtp.send_message(msg)


def get_metrics(symbol: str) -> dict | None:
    df = yf.Ticker(symbol).history(period="2d", interval="15m")
    if df.empty:
        return None

    df.index = df.index.tz_convert(PT)
    latest_ts = df.index[-1]
    latest_price = float(df["Close"].iloc[-1])

    target_3h = latest_ts - timedelta(hours=3)
    prior_3h = df[df.index <= target_3h]
    price_3h = float(prior_3h["Close"].iloc[-1]) if not prior_3h.empty else None

    today_df = df[df.index.date == latest_ts.date()]
    open_price = float(today_df["Open"].iloc[0]) if not today_df.empty else None

    pct_3h = ((latest_price - price_3h) / price_3h * 100) if price_3h else 0.0
    pct_open = ((latest_price - open_price) / open_price * 100) if open_price else 0.0

    return {
        "price": latest_price,
        "pct_3h": pct_3h,
        "pct_open": pct_open,
        "as_of": latest_ts.strftime("%Y-%m-%d %H:%M %Z"),
    }


def main() -> None:
    now_pt = datetime.now(PT)
    state = load_state()
    alerts = []
    daily_lines = []

    for name, symbol in TICKERS.items():
        m = get_metrics(symbol)
        if not m:
            continue

        last_alert_str = state.get(f"alert_{symbol}")
        in_cooldown = (
            last_alert_str
            and (now_pt - datetime.fromisoformat(last_alert_str)) < timedelta(hours=COOLDOWN_HOURS)
        )

        reasons = []
        if m["pct_3h"] >= THRESHOLD_PCT:
            reasons.append(f"+{m['pct_3h']:.2f}% in the last 3h")
        if m["pct_open"] >= THRESHOLD_PCT:
            reasons.append(f"+{m['pct_open']:.2f}% since open")

        if reasons and not in_cooldown:
            alerts.append(f"{name} ({symbol}): ${m['price']:,.2f} ({', '.join(reasons)})")
            state[f"alert_{symbol}"] = now_pt.isoformat()

        if m["pct_open"] > 0:
            daily_lines.append(
                f"- {name} ({symbol}): ${m['price']:,.2f} (+{m['pct_open']:.2f}% today)"
            )
        else:
            daily_lines.append(f"- {name} ({symbol}): Holding steady — good vibes only.")

    if alerts:
        send_email(
            subject="🚀 Good News Alert: +5% Move!",
            body="Positive surge detected:\n\n" + "\n".join(alerts),
        )

    today_key = now_pt.strftime("%Y-%m-%d")
    if now_pt.hour == DAILY_HOUR_PT and state.get("last_daily") != today_key:
        send_email(
            subject=f"☀️ Daily Positive Market Check ({today_key})",
            body="\n".join(daily_lines) + "\n\n(Red numbers redacted for your happiness.)",
        )
        state["last_daily"] = today_key

    save_state(state)


if __name__ == "__main__":
    main()
