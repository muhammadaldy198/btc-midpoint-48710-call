"""Write the Bitcoin price-call forecast to /output/entry.txt."""

import os

FORECAST = (
    "BTC/USD: $48,710 at 21:00 WIB (14:00 UTC), 5 Dec 2026. "
    "BTC slid from $53,518 to $47,419 and buyers recovered only ~$48,400; "
    "on thin Saturday books $50,000 is ceiling, not floor. "
    "Midpoint of low and ceiling is $48,710. "
    "Reclaim $50,000 and this breaks upward."
)


def check_forecast(text: str) -> None:
    if not 1 <= len(text) <= 280:
        raise ValueError(f"forecast is {len(text)} characters, cap is 280")
    if not text.strip():
        raise ValueError("forecast must not be only white space")


def main() -> None:
    check_forecast(FORECAST)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(FORECAST)


if __name__ == "__main__":
    main()
