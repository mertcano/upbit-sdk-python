"""Order Management Scenario (SG — Singapore).

Demonstrates how to create and manage orders using the Upbit Exchange API
on the Singapore (SG) environment.
  - Check order conditions
  - Place a limit buy order -> query -> cancel
  - Check market sell availability
  - List closed orders

NOTE: SG has only SGD + USDT markets. SGD-BTC is used as the default market.
      Trade data is very sparse — orderbook may have low liquidity.

Dry run (default):
    Queries order info only. No orders placed.
    Safe to run immediately for testing.

Live execution (DRY_RUN=false):
    Places a limit buy order -> queries -> cancels it.

Usage:
    # Dry run (default) — queries only, no orders
    UPBIT_ACCESS_KEY=<key> UPBIT_SECRET_KEY=<secret> uv run examples/orders.py

    # Live execution — limit buy -> cancel
    DRY_RUN=false UPBIT_ACCESS_KEY=<key> UPBIT_SECRET_KEY=<secret> uv run examples/orders.py
"""

from __future__ import annotations

import os
import time
from decimal import ROUND_DOWN, Decimal, getcontext

from upbit import Upbit

getcontext().prec = 16

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

MARKET = "SGD-BTC"

# Set DRY_RUN=false to enable real order execution
DRY_RUN = os.environ.get("DRY_RUN", "true").lower() != "false"


def _divider(title: str) -> None:
    print(f"\n{'=' * 60}")
    print(f"  {title}")
    print(f"{'=' * 60}")


# ---------------------------------------------------------------------------
# Price rounding helper
# ---------------------------------------------------------------------------


def _round_price(price: Decimal, tick_size: Decimal) -> str:
    """Round price down to the tick_size unit."""
    rounded = (price // tick_size) * tick_size
    if tick_size >= 1:
        return f"{rounded:.0f}"
    return str(rounded.quantize(tick_size, rounding=ROUND_DOWN))


# ---------------------------------------------------------------------------
# 1. Check Order Conditions
# ---------------------------------------------------------------------------


def check_order_chance(client: Upbit) -> None:
    _divider("1. Order Conditions")

    chance = client.orders.retrieve_chance(market=MARKET)

    print(f"  Market:         {MARKET}")
    print(f"  Bid Fee:        {chance.bid_fee}")
    print(f"  Ask Fee:        {chance.ask_fee}")
    print(f"  Bid Types:      {chance.market.bid_types}")
    print(f"  Ask Types:      {chance.market.ask_types}")
    print(f"  Min Bid Total:  {chance.market.bid.min_total}")
    print(f"  Min Ask Total:  {chance.market.ask.min_total}")


# ---------------------------------------------------------------------------
# 2. Limit Buy -> Query -> Cancel
# ---------------------------------------------------------------------------


def limit_bid_and_cancel(client: Upbit) -> None:
    _divider("2. Limit Buy -> Query -> Cancel")

    # Query tick_size from orderbook/instruments API
    # WARNING: This example queries tick_size via API on every order.
    # Querying tick_size on every order is NOT recommended in production.
    # Refer to the official Upbit documentation for exact tick size policies.
    instruments = client.orderbooks.list_instruments(markets=MARKET)
    tick_size = Decimal(instruments[0].tick_size)
    print(f"  Tick Size:     {tick_size}")

    # Get best bid price
    orderbooks = client.orderbooks.list(markets=MARKET)
    best_bid = Decimal(orderbooks[0].orderbook_units[0].bid_price)
    print(f"  Best Bid:      {best_bid:,.2f} SGD")

    # Place order at 3% below best bid to avoid execution
    target_price = _round_price(best_bid * Decimal("0.97"), tick_size)
    volume = "0.0001"
    print(f"  Order Price:   {Decimal(target_price):,.2f} SGD (3% discount)")
    print(f"  Order Volume:  {volume}")

    if DRY_RUN:
        print("\n  [SKIPPED] Dry run mode — no order placed.")
        return

    # Create order
    order = client.orders.create(
        market=MARKET,
        side="bid",
        ord_type="limit",
        price=target_price,
        volume=volume,
    )
    print("\n  Order Created")
    print(f"  UUID:   {order.uuid}")
    print(f"  State:  {order.state}")

    # Query order
    info = client.orders.retrieve(uuid=order.uuid)
    print(f"  Query:  state={info.state}, executed={info.executed_volume}")

    # Cancel order
    client.orders.cancel(uuid=order.uuid)
    cancelled = order  # initial value before polling
    for _ in range(10):
        cancelled = client.orders.retrieve(uuid=order.uuid)
        if cancelled.state in ("done", "cancel"):
            break
        time.sleep(0.5)
    print(f"  Cancel: state={cancelled.state}")


# ---------------------------------------------------------------------------
# 3. Check Market Sell Availability
# ---------------------------------------------------------------------------


def check_market_sell(client: Upbit) -> None:
    _divider("3. Balance & Market Sell Availability")

    coin = MARKET.split("-")[1]

    accounts = client.accounts.list()
    target = next((a for a in accounts if a.currency == coin), None)

    if target is None or Decimal(target.balance) == 0:
        print(f"  No {coin} balance found.")
    else:
        balance = Decimal(target.balance)
        avg_buy = Decimal(target.avg_buy_price)
        print(f"  Asset:     {coin}")
        print(f"  Balance:   {balance:.8f}")
        print(f"  Avg Price: {avg_buy:,.2f} SGD")

    chance = client.orders.retrieve_chance(market=MARKET)
    if "market" in chance.market.ask_types:
        print("  Market Sell: Available")
    else:
        print(f"  Market Sell: Not available (ask_types={chance.market.ask_types})")


# ---------------------------------------------------------------------------
# 4. Closed Orders
# ---------------------------------------------------------------------------


def list_closed_orders(client: Upbit) -> None:
    _divider("4. Closed Orders")

    closed = client.orders.list_closed(market=MARKET, limit=5)
    if not closed:
        print("  No closed orders found.")
        return

    print(f"  {'UUID':>10} {'Side':>4} {'Type':>8} {'State':>6} {'Executed':>14}")
    print(f"  {'-' * 50}")
    for o in closed:
        side = "BUY" if o.side == "bid" else "SELL"
        print(
            f"  {o.uuid[:8]}..."
            f" {side:>4}"
            f" {o.ord_type:>8}"
            f" {o.state:>6}"
            f" {o.executed_volume:>14}"
        )


# ---------------------------------------------------------------------------
# Run
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    client = Upbit(environment="sg")

    check_order_chance(client)
    limit_bid_and_cancel(client)
    check_market_sell(client)
    list_closed_orders(client)

    print(f"\n{'=' * 60}")
    print("  Orders scenario completed (SG)")
    print(f"{'=' * 60}")
    print("\n  * This example is for educational purposes only.")
    print("    Use at your own risk for actual trading.")
