"""Quotation Scenario (SG — Singapore).

Demonstrates how to query market data using the Upbit Quotation API
on the Singapore (SG) environment.
  - List available markets (SGD / USDT pairs only)
  - Get ticker (current price) — single/multiple/by quote
  - Get candles (OHLCV) — minutes/days/weeks/months, to parameter
  - Get recent trades (including days_ago)
  - Get orderbook
  - Subscribe to real-time data via WebSocket (ticker/orderbook/candle)

The Quotation API does not require authentication.

NOTE: SG has only ~10 markets (SGD + USDT) and very sparse trade data.
      Some queries may return fewer results than expected.

Usage:
    uv run examples/quotation.py
"""

from __future__ import annotations

from decimal import Decimal

from upbit import Upbit
from upbit.types.connect_public_server_event import Ticker, Orderbook, WsCandleResponse


def _divider(title: str) -> None:
    print(f"\n{'=' * 60}")
    print(f"  {title}")
    print(f"{'=' * 60}")


# ---------------------------------------------------------------------------
# 1. List Markets
# ---------------------------------------------------------------------------


def list_markets(client: Upbit) -> None:
    _divider("1. List Markets")

    markets = client.trading_pairs.list()
    print(f"  Total markets: {len(markets)}\n")

    # SG markets have no korean_name — use english_name only
    print(f"  {'Market':<14} {'English Name'}")
    print(f"  {'-' * 40}")
    for m in markets[:10]:
        print(f"  {m.market:<14} {m.english_name}")

    # Filter caution markets (market_warning == "CAUTION")
    markets_detail = client.trading_pairs.list(is_details=True)
    warnings = [m for m in markets_detail if m.market_warning == "CAUTION"]
    print(f"\n  Caution markets: {len(warnings)}")


# ---------------------------------------------------------------------------
# 2. Get Ticker
# ---------------------------------------------------------------------------


def get_ticker(client: Upbit) -> None:
    _divider("2. Get Ticker (Current Price)")

    # Single market
    tickers = client.tickers.list_by_trading_pairs(markets="SGD-BTC")
    t = tickers[0]
    print(f"  Market:        {t.market}")
    print(f"  Price:         {Decimal(t.trade_price):>12,.2f} SGD")
    print(f"  24h Volume:    {Decimal(t.acc_trade_price_24h):>12,.2f} SGD")
    print(f"  Change Rate:   {Decimal(t.signed_change_rate):>+.2%}")

    # Multiple markets (SGD-BTC + SGD-XRP — no SGD-ETH on SG)
    print()
    tickers = client.tickers.list_by_trading_pairs(markets="SGD-BTC,SGD-XRP")
    for t in tickers:
        print(f"  {t.market:<14} Price: {Decimal(t.trade_price):>12,.2f} SGD")

    # All tickers by quote currency
    print()
    sgd_tickers = client.tickers.list_by_quote_currencies(quote_currencies="SGD")
    print(f"  SGD market tickers: {len(sgd_tickers)}")


# ---------------------------------------------------------------------------
# 3. Get Candles
# ---------------------------------------------------------------------------


def get_candles(client: Upbit) -> None:
    _divider("3. Get Candles")

    # 5-minute candles (SG uses UTC — candle_date_time_kst is None)
    candles = client.candles.list_minutes(
        unit=5,
        market="SGD-BTC",
        count=3,
    )
    print("  [5-min candles]")
    if not candles:
        print("  No candle data available.")
    else:
        print(f"  {'Time (UTC)':<22} {'Open':>12} {'Close':>12} {'Volume':>14}")
        print(f"  {'-' * 64}")
        for c in candles:
            print(
                f"  {c.candle_date_time_utc:<22}"
                f" {Decimal(c.opening_price):>12,.2f}"
                f" {Decimal(c.trade_price):>12,.2f}"
                f" {Decimal(c.candle_acc_trade_volume):>14.4f}"
            )

    # Using 'to' parameter for specific time range
    print()
    candles_to = client.candles.list_minutes(
        unit=1,
        market="SGD-BTC",
        to="2025-01-01T00:00:00Z",
        count=1,
    )
    print("  [to parameter — 1-min candle before 2025-01-01]")
    if candles_to:
        c = candles_to[0]
        print(f"  {c.candle_date_time_utc}  Close: {Decimal(c.trade_price):>12,.2f}")
    else:
        print("  No data for specified time range.")

    # Daily candles
    print()
    days = client.candles.list_days(market="SGD-BTC", count=3)
    print("  [Daily candles]")
    if days:
        for c in days:
            print(f"  {c.candle_date_time_utc[:10]}  Close: {Decimal(c.trade_price):>12,.2f}")
    else:
        print("  No daily candle data available.")

    # Weekly candles
    print()
    weeks = client.candles.list_weeks(market="SGD-BTC", count=3)
    print("  [Weekly candles]")
    if weeks:
        for c in weeks:
            print(f"  {c.candle_date_time_utc[:10]}  Close: {Decimal(c.trade_price):>12,.2f}")
    else:
        print("  No weekly candle data available.")

    # Monthly candles
    print()
    months = client.candles.list_months(market="SGD-BTC", count=3)
    print("  [Monthly candles]")
    if months:
        for c in months:
            print(f"  {c.candle_date_time_utc[:10]}  Close: {Decimal(c.trade_price):>12,.2f}")
    else:
        print("  No monthly candle data available.")


# ---------------------------------------------------------------------------
# 4. Get Recent Trades
# ---------------------------------------------------------------------------


def get_trades(client: Upbit) -> None:
    _divider("4. Recent Trades")

    # SG has very sparse trade data — results may be empty
    trades = client.trades.list(market="SGD-BTC", count=5)
    if not trades:
        print("  No recent trades found. SG markets have very low volume.")
        return

    print(f"  {'Time (UTC)':<20} {'Side':>4} {'Price':>12} {'Volume':>14}")
    print(f"  {'-' * 54}")
    for t in trades:
        side = "BUY" if t.ask_bid == "BID" else "SELL"
        print(
            f"  {t.trade_date_utc} {t.trade_time_utc:<9}"
            f" {side:>4}"
            f" {Decimal(t.trade_price):>12,.2f}"
            f" {Decimal(t.trade_volume):>14.8f}"
        )

    # days_ago parameter for past day trades (1-7 days ago)
    print()
    trades_ago = client.trades.list(market="SGD-BTC", days_ago=1, count=3)
    print("  [Trades from 1 day ago]")
    if not trades_ago:
        print("  No trades found for 1 day ago.")
    else:
        for t in trades_ago:
            side = "BUY" if t.ask_bid == "BID" else "SELL"
            print(f"  {t.trade_date_utc} {t.trade_time_utc:<9} {side:>4} {Decimal(t.trade_price):>12,.2f}")


# ---------------------------------------------------------------------------
# 5. Get Orderbook
# ---------------------------------------------------------------------------


def get_orderbook(client: Upbit) -> None:
    _divider("5. Orderbook")

    orderbooks = client.orderbooks.list(markets="SGD-BTC")
    ob = orderbooks[0]

    print(f"  Total Ask Size: {Decimal(ob.total_ask_size):.8f}")
    print(f"  Total Bid Size: {Decimal(ob.total_bid_size):.8f}")
    print()

    print(f"  {'Ask Price':>12} {'Ask Size':>14}   {'Bid Price':>12} {'Bid Size':>14}")
    print(f"  {'-' * 58}")
    for u in ob.orderbook_units[:5]:
        print(
            f"  {Decimal(u.ask_price):>12,.2f} {Decimal(u.ask_size):>14.8f}"
            f"   {Decimal(u.bid_price):>12,.2f} {Decimal(u.bid_size):>14.8f}"
        )


# ---------------------------------------------------------------------------
# 6. WebSocket Real-time Ticker
# ---------------------------------------------------------------------------


def subscribe_ws_ticker(client: Upbit) -> None:
    _divider("6. WebSocket Real-time Ticker")

    with client.ws_public.connect_public() as ws:
        ws.send(
            [
                {"ticket": "scenario-sg"},
                {"type": "ticker", "codes": ["SGD-BTC"]},
            ]
        )

        print("  Receiving real-time ticker (3 events):")
        for i, event in enumerate(ws):
            assert isinstance(event, Ticker)
            assert event.trade_price is not None and event.signed_change_rate is not None
            print(
                f"  [{i + 1}] {event.code}"
                f"  Price: {Decimal(event.trade_price):>12,.2f}"
                f"  Change: {Decimal(event.signed_change_rate):>+.2%}"
            )
            if i >= 2:
                break


# ---------------------------------------------------------------------------
# 7. WebSocket Real-time Orderbook
# ---------------------------------------------------------------------------


def subscribe_ws_orderbook(client: Upbit) -> None:
    _divider("7. WebSocket Real-time Orderbook")

    with client.ws_public.connect_public() as ws:
        ws.send(
            [
                {"ticket": "scenario-sg"},
                {"type": "orderbook", "codes": ["SGD-BTC"]},
            ]
        )

        event = ws.recv()
        if not isinstance(event, Orderbook):
            print(f"Unexpected event type: {type(event)}")
            return
        if event.orderbook_units is None or len(event.orderbook_units) == 0:
            print("No orderbook units available")
            return
        best = event.orderbook_units[0]
        if best.ask_price is None or best.bid_price is None:
            print("Price data unavailable")
            return
        print(f"  Market:    {event.code}")
        print(f"  Best Ask:  {Decimal(best.ask_price):>12,.2f}")
        print(f"  Best Bid:  {Decimal(best.bid_price):>12,.2f}")


# ---------------------------------------------------------------------------
# 8. WebSocket Real-time Candle
# ---------------------------------------------------------------------------


def subscribe_ws_candle(client: Upbit) -> None:
    _divider("8. WebSocket Real-time Candle (1s)")

    with client.ws_stream.candle(["SGD-BTC"], interval="1s") as stream:
        for i, event in enumerate(stream):
            if not isinstance(event, WsCandleResponse):
                print(f"Unexpected event type: {type(event)}")
                continue
            if event.opening_price is None or event.trade_price is None:
                print("Price data unavailable")
                continue
            print(
                f"  [{i + 1}] {event.code}"
                f"  Open: {Decimal(event.opening_price):>12,.2f}"
                f"  Close: {Decimal(event.trade_price):>12,.2f}"
            )
            if i >= 2:
                break


# ---------------------------------------------------------------------------
# Run
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    client = Upbit(environment="sg")

    list_markets(client)
    get_ticker(client)
    get_candles(client)
    get_trades(client)
    get_orderbook(client)
    subscribe_ws_ticker(client)
    subscribe_ws_orderbook(client)
    subscribe_ws_candle(client)

    print(f"\n{'=' * 60}")
    print("  Quotation scenario completed (SG)")
    print(f"{'=' * 60}")
    print("\n  * This example is for educational purposes only.")
    print("    Use at your own risk for actual trading.")
