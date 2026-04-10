"""DCA (Dollar-Cost Averaging) Auto Market Buy Scenario (SG — Singapore).

Periodically purchases a fixed amount at market price using the Upbit Exchange API.
  - Current price query and buy configuration
  - Repeated market buy orders at a fixed interval
  - Summary of results (total spent, total volume, average price)

* Server notice: DCA strategies require the bot to run continuously.
  You must set up your own server or scheduler.
  This example assumes a server environment is already in place.

* Order acceptance notice: Execution of this code does not guarantee
  that orders will be accepted. Orders may be rejected due to
  maintenance, network errors, etc. Separate error handling is required.

NOTE: SG has only SGD + USDT markets. SGD-BTC is used as the default market.
      Trade data is very sparse — orderbook may have low liquidity.

Dry run (default):
    Fetches current price only. No orders placed.
    Safe to run immediately for testing.

Live execution (DRY_RUN=false):
    Checks balance, then executes real market buy orders.
    Requires sufficient SGD balance.

Usage:
    # Dry run (default) — monitoring only, no orders
    UPBIT_ACCESS_KEY=<key> UPBIT_SECRET_KEY=<secret> uv run examples/dca.py

    # Live execution — real market buy
    DRY_RUN=false UPBIT_ACCESS_KEY=<key> UPBIT_SECRET_KEY=<secret> uv run examples/dca.py
"""

from __future__ import annotations

import os
import time
from dataclasses import dataclass
from decimal import Decimal, getcontext

from upbit import Upbit

getcontext().prec = 16

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

MARKET = "SGD-BTC"
BUY_AMOUNT = "1"  # Amount per round (SGD)
TOTAL_ROUNDS = 3  # Total rounds
INTERVAL = 5  # Interval between rounds (seconds)

# Set DRY_RUN=false to enable real order execution
DRY_RUN = os.environ.get("DRY_RUN", "true").lower() != "false"

ZERO = Decimal("0")


@dataclass
class BuyResult:
    """Single buy round result."""

    round: int
    spent: Decimal
    volume: Decimal
    success: bool


def _divider(title: str) -> None:
    print(f"\n{'=' * 60}")
    print(f"  {title}")
    print(f"{'=' * 60}")


def _current_price(client: Upbit) -> Decimal:
    """Fetch current trade price."""
    tickers = client.tickers.list_by_trading_pairs(markets=MARKET)
    return Decimal(tickers[0].trade_price)


# ---------------------------------------------------------------------------
# 1. Preflight Check + DCA Setup
# ---------------------------------------------------------------------------


def setup(client: Upbit) -> None:
    """Check buy configuration and validate balance.

    Dry run: displays current price only.
    Live: checks balance, validates total needed.
    """
    mode_label = "DRY RUN" if DRY_RUN else "LIVE"
    _divider(f"1. DCA Setup [{mode_label}]")

    current = _current_price(client)
    total_needed = Decimal(BUY_AMOUNT) * TOTAL_ROUNDS

    if DRY_RUN:
        print(f"  Current:    {current:>12,.2f} SGD")
    else:
        fiat = MARKET.split("-")[0]
        try:
            accounts = client.accounts.list()
        except Exception as e:
            raise SystemExit(f"  [ERROR] Account query failed (check API keys): {e}") from None

        fiat_account = next((a for a in accounts if a.currency == fiat), None)
        available = Decimal(fiat_account.balance) if fiat_account else ZERO

        if available < total_needed:
            raise SystemExit(
                f"  [ERROR] {fiat} balance ({available:,.2f}) is less than "
                f"total needed ({total_needed:,.2f})."
            )

        print(f"  Current:    {current:>12,.2f} SGD")
        print(f"  {fiat} Balance: {available:>12,.2f} SGD")

    print(f"  Market:     {MARKET}")
    print(f"  Per Round:  {Decimal(BUY_AMOUNT):>12,.2f} SGD")
    print(f"  Rounds:     {TOTAL_ROUNDS}")
    print(f"  Interval:   {INTERVAL}s")
    print(f"  Total:      {total_needed:>12,.2f} SGD")
    if DRY_RUN:
        print(f"\n  * Dry run mode: no orders will be placed.")


# ---------------------------------------------------------------------------
# 2. DCA Buy Execution
# ---------------------------------------------------------------------------


def execute_dca(client: Upbit) -> list[BuyResult]:
    """Execute DCA buy rounds."""
    _divider("2. DCA Buy Execution")

    if DRY_RUN:
        print("  [SKIPPED] Dry run mode — no order placed.\n")
        for r in range(1, TOTAL_ROUNDS + 1):
            current = _current_price(client)
            est_volume = Decimal(BUY_AMOUNT) / current
            print(
                f"  [{r}/{TOTAL_ROUNDS}] Price: {current:>12,.2f} SGD"
                f"  (est. volume: {est_volume:.8f})"
            )
            if r < TOTAL_ROUNDS:
                time.sleep(INTERVAL)
        return []

    results: list[BuyResult] = []
    for r in range(1, TOTAL_ROUNDS + 1):
        print(f"\n  [{r}/{TOTAL_ROUNDS}] Market buy ({BUY_AMOUNT} SGD) ...")

        try:
            result = _execute_single_buy(client, r)
        except Exception as e:
            print(f"  [ERROR] Order processing error: {e}")
            result = BuyResult(round=r, spent=ZERO, volume=ZERO, success=False)

        results.append(result)

        if r < TOTAL_ROUNDS:
            if result.success:
                print(f"  Next buy in {INTERVAL}s...")
            time.sleep(INTERVAL)

    return results


def _execute_single_buy(client: Upbit, r: int) -> BuyResult:
    """Execute a single market buy round."""
    order = client.orders.create(
        market=MARKET,
        side="bid",
        ord_type="price",
        price=BUY_AMOUNT,
    )
    print(f"  UUID:   {order.uuid}")
    print(f"  State:  {order.state}")

    # Wait for execution
    info = order  # initial value before polling
    for _ in range(20):
        info = client.orders.retrieve(uuid=order.uuid)
        if info.state in ("done", "cancel"):
            break
        time.sleep(0.5)
    else:
        print(f"  [WARN] Polling timeout (state: {info.state})")
        return BuyResult(round=r, spent=ZERO, volume=ZERO, success=False)

    if info.state == "done" and info.trades:
        spent = sum((Decimal(t.funds) for t in info.trades if t.funds), ZERO)
        volume = sum((Decimal(t.volume) for t in info.trades if t.volume), ZERO)
        avg_price = spent / volume if volume else ZERO
        print(f"  Spent:  {spent:>12,.2f} SGD")
        print(f"  Volume: {volume:.8f}")
        print(f"  Price:  {avg_price:>12,.2f} SGD")
        return BuyResult(round=r, spent=spent, volume=volume, success=True)

    print(f"  State:  {info.state}")
    return BuyResult(round=r, spent=ZERO, volume=ZERO, success=False)


# ---------------------------------------------------------------------------
# 3. Buy Summary
# ---------------------------------------------------------------------------


def show_summary(results: list[BuyResult]) -> None:
    """Summarize DCA buy results."""
    _divider("3. Buy Summary")

    if not results:
        print("  No results (Dry run mode)")
        return

    successes = [r for r in results if r.success]
    failures = [r for r in results if not r.success]

    if successes:
        total_spent = sum(r.spent for r in successes)
        total_volume = sum(r.volume for r in successes)
        avg_price = total_spent / total_volume if total_volume else ZERO

        print(f"  Successes:  {len(successes)}/{len(results)}")
        print(f"  Total Spent:  {total_spent:>12,.2f} SGD")
        print(f"  Total Volume: {total_volume:.8f}")
        print(f"  Avg Price:    {avg_price:>12,.2f} SGD")
    else:
        print("  No successful buys.")

    if failures:
        print(f"  Failures:   {len(failures)}")


# ---------------------------------------------------------------------------
# Run
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    client = Upbit(environment="sg")

    setup(client)

    results = execute_dca(client)

    show_summary(results)

    print(f"\n{'=' * 60}")
    print("  DCA scenario completed (SG)")
    print(f"{'=' * 60}")
    print("\n  * This example is for educational purposes only.")
    print("    Use at your own risk for actual trading.")
