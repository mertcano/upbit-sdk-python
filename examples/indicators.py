"""Indicators Scenario (SG — Singapore).

Demonstrates how to calculate market indicators using the Upbit Quotation API
on the Singapore (SG) environment.
  - Top markets by 24h accumulated trade volume (SGD)
  - RSI (Relative Strength Index) calculation

The Quotation API does not require authentication.

NOTE: SG has only ~6 SGD markets and very sparse trade data.
      RSI calculation may not have enough historical candles.

Usage:
    uv run examples/indicators.py
"""

from __future__ import annotations

from decimal import ROUND_DOWN, Decimal

from upbit import Upbit


def _divider(title: str) -> None:
    print(f"\n{'=' * 60}")
    print(f"  {title}")
    print(f"{'=' * 60}")


# ---------------------------------------------------------------------------
# 1. Top Markets by 24h Trade Volume (SGD)
# ---------------------------------------------------------------------------


def top_by_trade_volume(client: Upbit) -> None:
    _divider("1. Top Markets by 24h Trade Volume (SGD)")

    tickers = client.tickers.list_by_quote_currencies(quote_currencies="SGD")

    ranked = sorted(
        tickers,
        key=lambda t: Decimal(t.acc_trade_price_24h),
        reverse=True,
    )

    def _fmt_short(value: Decimal) -> str:
        if value >= 1_000_000_000:
            return f"~{value / 1_000_000_000:,.1f}B"
        if value >= 1_000_000:
            return f"~{value / 1_000_000:,.1f}M"
        if value >= 1_000:
            return f"~{value / 1_000:,.0f}K"
        return f"{value:,.0f}"

    print(f"  SGD markets: {len(ranked)} total\n")
    print(f"  {'Market':<14} {'Price':>12} {'24h Volume (SGD)':>18}  {'Short'}")
    print(f"  {'-' * 58}")
    for t in ranked:
        price = Decimal(t.trade_price)
        acc = Decimal(t.acc_trade_price_24h)
        print(
            f"  {t.market:<14}"
            f" {price:>12,.2f}"
            f" {acc:>18,.2f}"
            f"  ({_fmt_short(acc)})"
        )


# ---------------------------------------------------------------------------
# 2. RSI (Relative Strength Index)
# ---------------------------------------------------------------------------


def calculate_rsi(client: Upbit, market: str = "SGD-BTC", period: int = 14) -> None:
    _divider(f"2. RSI Calculation ({market}, {period}-day)")

    # Fetch daily candles (returned newest first -> reverse to ascending)
    candles = client.candles.list_days(market=market, count=200)
    candles = candles[::-1]

    if len(candles) < period + 1:
        print(f"  Insufficient data: need at least {period + 1} candles (got {len(candles)})")
        print("  SG markets may not have enough historical data for RSI.")
        return

    # Separate gains and losses
    ZERO = Decimal(0)
    gains: list[Decimal] = []
    losses: list[Decimal] = []
    for c in candles:
        change = Decimal(c.change_price)
        gains.append(change if change > 0 else ZERO)
        losses.append(abs(change) if change < 0 else ZERO)

    # Initial average (SMA)
    au: Decimal = sum(gains[:period], ZERO) / period
    ad: Decimal = sum(losses[:period], ZERO) / period

    # Exponential moving average style update (Wilder smoothing)
    for i in range(period, len(gains)):
        au = (au * (period - 1) + gains[i]) / period
        ad = (ad * (period - 1) + losses[i]) / period

    # RS & RSI
    PREC = Decimal("1e-4")
    if ad == 0:
        rs_str = "INF"
        rsi_val = Decimal(100)
    else:
        rs_val: Decimal = au / ad
        rsi_val = Decimal(100) - (Decimal(100) / (Decimal(1) + rs_val))
        rs_str = str(rs_val.quantize(PREC, rounding=ROUND_DOWN))

    au_str = str(au.quantize(PREC, rounding=ROUND_DOWN))
    ad_str = str(ad.quantize(PREC, rounding=ROUND_DOWN))
    rsi_str = str(rsi_val.quantize(PREC, rounding=ROUND_DOWN))

    # SG uses UTC only (candle_date_time_kst is None)
    print(f"  Data range: {candles[0].candle_date_time_utc[:10]} ~ {candles[-1].candle_date_time_utc[:10]}")
    print(f"  Candles used: {len(candles)}")
    print()
    print(f"  AU (Avg Gain):    {au_str}")
    print(f"  AD (Avg Loss):    {ad_str}")
    print(f"  RS:               {rs_str}")
    print(f"  RSI:              {rsi_str}")
    print()

    rsi = Decimal(rsi_str)
    if rsi >= 70:
        print("  Interpretation: Overbought zone (RSI >= 70)")
    elif rsi <= 30:
        print("  Interpretation: Oversold zone (RSI <= 30)")
    else:
        print("  Interpretation: Neutral zone (30 < RSI < 70)")

    print()
    print("  * RSI is an auxiliary indicator and should not be the sole basis for trading decisions.")


# ---------------------------------------------------------------------------
# Run
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    client = Upbit(environment="sg")

    top_by_trade_volume(client)
    calculate_rsi(client)

    print(f"\n{'=' * 60}")
    print("  Indicators scenario completed (SG)")
    print(f"{'=' * 60}")
    print("\n  * This example is for educational purposes only.")
    print("    Use at your own risk for actual trading.")
