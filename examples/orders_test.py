"""Order Test Scenario (SG — Singapore).

Validates various order types without placing real orders using the Upbit Exchange API
on the Singapore (SG) environment.
  - Check order conditions
  - Test limit buy/sell orders
  - Test market buy/sell orders
  - Test best buy/sell orders (IOC)
  - Validate error handling for invalid requests

The Order Creation Test API performs the same validation as a real order but
does not actually create the order. No fees are charged.
The UUID returned in the response cannot be used for order queries or cancellations.

NOTE: SG has only SGD + USDT markets. SGD-BTC is used as the default market.
      Trade data is very sparse — orderbook may have low liquidity.

Usage:
    UPBIT_ACCESS_KEY=<key> UPBIT_SECRET_KEY=<secret> uv run examples/orders_test.py
"""

from __future__ import annotations

from decimal import ROUND_DOWN, Decimal, getcontext

from upbit import Upbit

getcontext().prec = 16

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

MARKET = "SGD-BTC"
TEST_VOLUME = "0.0001"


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
# 2. Limit Buy/Sell Test
# ---------------------------------------------------------------------------


def test_limit_orders(client: Upbit) -> None:
    _divider("2. Limit Buy/Sell Test")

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

    # --- Limit Buy (3% discount) ---
    bid_price = _round_price(best_bid * Decimal("0.97"), tick_size)
    print(f"\n  [Limit Buy]")
    print(f"  Order Price:   {Decimal(bid_price):,.2f} SGD (3% discount)")
    print(f"  Order Volume:  {TEST_VOLUME}")

    bid_order = client.orders.test_create(
        market=MARKET,
        side="bid",
        ord_type="limit",
        price=bid_price,
        volume=TEST_VOLUME,
    )
    print(f"  -> UUID:  {bid_order.uuid}")
    print(f"  -> State: {bid_order.state}")
    print(f"  -> Type:  {bid_order.ord_type}")

    # --- Limit Sell (3% premium) ---
    ask_price = _round_price(best_bid * Decimal("1.03"), tick_size)
    print(f"\n  [Limit Sell]")
    print(f"  Order Price:   {Decimal(ask_price):,.2f} SGD (3% premium)")
    print(f"  Order Volume:  {TEST_VOLUME}")

    ask_order = client.orders.test_create(
        market=MARKET,
        side="ask",
        ord_type="limit",
        price=ask_price,
        volume=TEST_VOLUME,
    )
    print(f"  -> UUID:  {ask_order.uuid}")
    print(f"  -> State: {ask_order.state}")
    print(f"  -> Type:  {ask_order.ord_type}")


# ---------------------------------------------------------------------------
# 3. Market Buy/Sell Test
# ---------------------------------------------------------------------------


def test_market_orders(client: Upbit) -> None:
    _divider("3. Market Buy/Sell Test")

    # Query minimum order total
    chance = client.orders.retrieve_chance(market=MARKET)
    min_total = Decimal(chance.market.bid.min_total)

    # --- Market Buy (total amount) ---
    print(f"  [Market Buy]")
    print(f"  Order Amount:  {min_total:,.2f} SGD (minimum total)")

    buy_order = client.orders.test_create(
        market=MARKET,
        side="bid",
        ord_type="price",
        price=str(min_total),
    )
    print(f"  -> UUID:  {buy_order.uuid}")
    print(f"  -> State: {buy_order.state}")
    print(f"  -> Type:  {buy_order.ord_type}")

    # --- Market Sell (volume) ---
    print(f"\n  [Market Sell]")
    print(f"  Order Volume:  {TEST_VOLUME}")

    sell_order = client.orders.test_create(
        market=MARKET,
        side="ask",
        ord_type="market",
        volume=TEST_VOLUME,
    )
    print(f"  -> UUID:  {sell_order.uuid}")
    print(f"  -> State: {sell_order.state}")
    print(f"  -> Type:  {sell_order.ord_type}")


# ---------------------------------------------------------------------------
# 4. Best Buy/Sell Test (IOC)
# ---------------------------------------------------------------------------


def test_best_orders(client: Upbit) -> None:
    _divider("4. Best Buy/Sell Test (IOC)")

    # Query minimum order total
    chance = client.orders.retrieve_chance(market=MARKET)
    min_total = Decimal(chance.market.bid.min_total)

    # --- Best Buy (total amount, IOC) ---
    print(f"  [Best Buy — IOC]")
    print(f"  Order Amount:  {min_total:,.2f} SGD (minimum total)")

    bid_order = client.orders.test_create(
        market=MARKET,
        side="bid",
        ord_type="best",
        price=str(min_total),
        time_in_force="ioc",
    )
    print(f"  -> UUID:  {bid_order.uuid}")
    print(f"  -> State: {bid_order.state}")
    print(f"  -> Type:  {bid_order.ord_type}")

    # --- Best Sell (volume, IOC) ---
    print(f"\n  [Best Sell — IOC]")
    print(f"  Order Volume:  {TEST_VOLUME}")

    ask_order = client.orders.test_create(
        market=MARKET,
        side="ask",
        ord_type="best",
        volume=TEST_VOLUME,
        time_in_force="ioc",
    )
    print(f"  -> UUID:  {ask_order.uuid}")
    print(f"  -> State: {ask_order.state}")
    print(f"  -> Type:  {ask_order.ord_type}")


# ---------------------------------------------------------------------------
# 5. Validate Error Handling
# ---------------------------------------------------------------------------


def test_validation(client: Upbit) -> None:
    _divider("5. Validate Error Handling")

    # --- Invalid market ---
    print(f"  [Validate] Non-existent market (SGD-INVALID)")
    try:
        client.orders.test_create(
            market="SGD-INVALID",
            side="bid",
            ord_type="limit",
            price="10000",
            volume="1",
        )
        print("  -> Unexpectedly succeeded.")
    except Exception as e:
        print(f"  -> Error (expected): {e}")

    # --- Missing price for limit order ---
    print(f"\n  [Validate] Missing price for limit order")
    try:
        client.orders.test_create(
            market=MARKET,
            side="bid",
            ord_type="limit",
            volume=TEST_VOLUME,
        )
        print("  -> Unexpectedly succeeded.")
    except Exception as e:
        print(f"  -> Error (expected): {e}")


# ---------------------------------------------------------------------------
# Run
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    client = Upbit(environment="sg")

    check_order_chance(client)
    test_limit_orders(client)
    test_market_orders(client)
    test_best_orders(client)
    test_validation(client)

    print(f"\n{'=' * 60}")
    print("  Order test scenario completed (SG)")
    print(f"{'=' * 60}")
    print("\n  * The Order Creation Test API does not place real orders.")
    print("    The returned UUID cannot be used for queries or cancellations.")