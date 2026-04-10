"""TP/SL (Take-Profit / Stop-Loss) Auto-Sell Scenario (SG — Singapore).

Polls the current price via the Upbit Exchange API and executes a market sell
when the take-profit or stop-loss target is reached.
  - Current price query and TP/SL price calculation
  - Price monitoring (REST polling)
  - Market sell execution

Upbit does not support stop/limit (reservation) orders, so this is
implemented as client-side polling.

NOTE: SG has only SGD + USDT markets. SGD-BTC is used as the default market.
      Trade data is very sparse — orderbook may have low liquidity.

Dry run (default):
    Uses current price as baseline. No orders placed.
    Safe to run immediately for testing.

Live execution (DRY_RUN=false):
    Uses average buy price as baseline. Executes real sell orders.
    Requires holding the asset.

Usage:
    # Dry run (default) — monitoring only, no orders
    UPBIT_ACCESS_KEY=<key> UPBIT_SECRET_KEY=<secret> uv run examples/tp_sl.py

    # Live execution — avg buy price baseline, real sell
    DRY_RUN=false UPBIT_ACCESS_KEY=<key> UPBIT_SECRET_KEY=<secret> uv run examples/tp_sl.py
"""

from __future__ import annotations

import os
import time
from decimal import Decimal, getcontext

from upbit import Upbit

getcontext().prec = 16

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

MARKET = "SGD-BTC"
SELL_VOLUME = "0.0001"
TP_PERCENT = Decimal("3")  # Take-profit: +3%
SL_PERCENT = Decimal("2")  # Stop-loss: -2%
POLL_INTERVAL = 1  # Polling interval (seconds)
MAX_POLLS = 10  # Max polls (10 seconds)

# Set DRY_RUN=false to enable real order execution
DRY_RUN = os.environ.get("DRY_RUN", "true").lower() != "false"


def _divider(title: str) -> None:
    print(f"\n{'=' * 60}")
    print(f"  {title}")
    print(f"{'=' * 60}")


def _current_price(client: Upbit) -> Decimal:
    """Fetch current trade price."""
    tickers = client.tickers.list_by_trading_pairs(markets=MARKET)
    return Decimal(tickers[0].trade_price)


# ---------------------------------------------------------------------------
# 1. Preflight Check + TP/SL Setup
# ---------------------------------------------------------------------------


def setup(client: Upbit) -> tuple[Decimal, Decimal]:
    """Determine baseline price and calculate TP/SL targets.

    Dry run: uses current price.
    Live: checks balance, uses average buy price.
    """
    mode_label = "DRY RUN" if DRY_RUN else "LIVE"
    _divider(f"1. TP/SL Setup [{mode_label}]")

    current = _current_price(client)

    if DRY_RUN:
        base_price = current
        print(f"  Baseline:   {base_price:>12,.2f} SGD (current)")
    else:
        coin = MARKET.split("-")[1]
        try:
            accounts = client.accounts.list()
        except Exception as e:
            raise SystemExit(f"  [ERROR] Account query failed (check API keys): {e}") from None

        target = next((a for a in accounts if a.currency == coin), None)
        if target is None or Decimal(target.balance) == 0:
            raise SystemExit(f"  [ERROR] No {coin} balance found.")

        balance = Decimal(target.balance)
        if balance < Decimal(SELL_VOLUME):
            raise SystemExit(
                f"  [ERROR] {coin} balance ({balance:.8f}) is less than sell volume ({SELL_VOLUME})."
            )

        base_price = Decimal(target.avg_buy_price)
        print(f"  Balance:    {coin} {balance:.8f}")
        print(f"  Baseline:   {base_price:>12,.2f} SGD (avg buy price)")
        print(f"  Current:    {current:>12,.2f} SGD")

    tp_price = base_price * (1 + TP_PERCENT / 100)
    sl_price = base_price * (1 - SL_PERCENT / 100)

    print(f"  Market:     {MARKET}")
    print(f"  Volume:     {SELL_VOLUME}")
    print(f"  TP Price:   {tp_price:>12,.2f} SGD (+{TP_PERCENT}%)")
    print(f"  SL Price:   {sl_price:>12,.2f} SGD (-{SL_PERCENT}%)")
    print(f"  Polling:    {POLL_INTERVAL}s x {MAX_POLLS} max")
    if DRY_RUN:
        print(f"\n  * Dry run mode: no orders will be placed.")

    return tp_price, sl_price


# ---------------------------------------------------------------------------
# 2. Price Monitoring
# ---------------------------------------------------------------------------


def monitor_price(client: Upbit, tp_price: Decimal, sl_price: Decimal) -> str:
    """Poll current price and determine TP/SL trigger.

    Returns:
        "tp" — take-profit price reached
        "sl" — stop-loss price reached
        "timeout" — max polls exceeded
    """
    _divider("2. Price Monitoring")

    for poll in range(1, MAX_POLLS + 1):
        current = _current_price(client)

        print(f"  [{poll:>3}/{MAX_POLLS}] Price: {current:>12,.2f} SGD", end="")

        if current >= tp_price:
            print("  -> TP reached!")
            return "tp"
        if current <= sl_price:
            print("  -> SL reached!")
            return "sl"

        print()

        if poll < MAX_POLLS:
            time.sleep(POLL_INTERVAL)

    print(f"\n  Max polls ({MAX_POLLS}) reached.")
    return "timeout"


# ---------------------------------------------------------------------------
# 3. Market Sell Execution
# ---------------------------------------------------------------------------


def execute_sell(client: Upbit, trigger: str) -> None:
    """Execute market sell based on trigger result."""
    label = "Take-Profit" if trigger == "tp" else "Stop-Loss"
    _divider(f"3. Sell Execution (trigger: {label})")

    if DRY_RUN:
        print("  [SKIPPED] Dry run mode — no order placed.")
        return

    order = client.orders.create(
        market=MARKET,
        side="ask",
        ord_type="market",
        volume=SELL_VOLUME,
    )
    print(f"  Order Created")
    print(f"  UUID:   {order.uuid}")
    print(f"  State:  {order.state}")

    # Wait for execution
    info = order  # initial value before polling
    for _ in range(20):
        info = client.orders.retrieve(uuid=order.uuid)
        if info.state in ("done", "cancel"):
            break
        time.sleep(0.5)

    print(f"  Final State:     {info.state}")
    print(f"  Executed Volume: {info.executed_volume}")
    if info.trades:
        total = sum(Decimal(t.funds) for t in info.trades if t.funds)
        print(f"  Executed Amount: {total:>12,.2f} SGD")


# ---------------------------------------------------------------------------
# Run
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    client = Upbit(environment="sg")

    tp_price, sl_price = setup(client)

    trigger = monitor_price(client, tp_price, sl_price)

    if trigger == "timeout":
        print("\n  Timeout — no sell executed.")
    else:
        execute_sell(client, trigger)

    print(f"\n{'=' * 60}")
    print("  TP/SL scenario completed (SG)")
    print(f"{'=' * 60}")
    print("\n  * This example is for educational purposes only.")
    print("    Use at your own risk for actual trading.")
