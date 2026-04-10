"""Withdrawal Management Scenario (SG — Singapore).

Demonstrates withdrawal management features using the Upbit Exchange API
on the Singapore (SG) environment.
  - List registered withdrawal addresses
  - Check wallet service status
  - Retrieve withdrawal chance
  - List withdrawal history
  - Retrieve individual withdrawal
  - Crypto withdrawal

NOTE: SG does not support fiat (SGD) withdrawal via API.
      Only crypto withdrawals are available.

Dry run (default):
    Queries withdrawal info only. No withdrawals executed.
    Safe to run immediately for testing.

Live execution (DRY_RUN=false):
    Shows withdrawal details but does not execute unless the address is set.
    Withdrawals are irreversible. Wrong address = lost funds.

Usage:
    # Dry run (default) — queries only
    UPBIT_ACCESS_KEY=<key> UPBIT_SECRET_KEY=<secret> uv run examples/withdrawals.py

    # Live execution — withdrawal info (actual withdrawal requires code edit)
    DRY_RUN=false UPBIT_ACCESS_KEY=<key> UPBIT_SECRET_KEY=<secret> uv run examples/withdrawals.py
"""

from __future__ import annotations

import os
from decimal import Decimal

from upbit import Upbit

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

# Set DRY_RUN=false to enable write operations
DRY_RUN = os.environ.get("DRY_RUN", "true").lower() != "false"


def _divider(title: str) -> None:
    print(f"\n{'=' * 60}")
    print(f"  {title}")
    print(f"{'=' * 60}")


# ---------------------------------------------------------------------------
# 1. Registered Withdrawal Addresses
# ---------------------------------------------------------------------------


def list_withdrawal_addresses(client: Upbit) -> None:
    _divider("1. Registered Withdrawal Addresses")

    addresses = client.withdraws.list_coin_addresses()
    if not addresses:
        print("  No withdrawal addresses registered.")
        print("  Register withdrawal addresses on the Upbit SG website first.")
        return

    print(f"  {'Currency':<8} {'Network':<8} {'Exchange':<12} {'Address'}")
    print(f"  {'-' * 60}")
    for addr in addresses[:10]:
        exchange = addr.exchange_name or "-"
        print(f"  {addr.currency:<8} {addr.net_type:<8} {exchange:<12} {addr.withdraw_address}")


# ---------------------------------------------------------------------------
# 2. Wallet Service Status
# ---------------------------------------------------------------------------


def check_wallet_status(client: Upbit) -> None:
    _divider("2. Wallet Service Status")

    wallets = client.wallet_status.list()

    target_currencies = {"BTC", "ETH", "USDT"}
    filtered = [w for w in wallets if w.currency in target_currencies]

    print(f"  Total wallets: {len(wallets)}")
    print(f"\n  {'Currency':<8} {'Network':<10} {'Wallet':<12} {'Block'}")
    print(f"  {'-' * 48}")
    for w in filtered:
        print(f"  {w.currency:<8} {w.net_type:<10} {w.wallet_state:<12} {w.block_state}")


# ---------------------------------------------------------------------------
# 3. Withdrawal Chance
# ---------------------------------------------------------------------------


def check_withdrawal_chance(client: Upbit, currency: str = "BTC", net_type: str = "BTC") -> None:
    _divider(f"3. {currency} Withdrawal Chance")

    chance = client.withdraws.retrieve_chance(currency=currency, net_type=net_type)
    print(f"  Balance:       {chance.account.balance}")
    print(f"  Withdraw Fee:  {chance.currency.withdraw_fee}")
    print(f"  Min Amount:    {chance.withdraw_limit.minimum}")
    print(f"  Daily Remain:  {chance.withdraw_limit.remaining_daily_fiat} {chance.withdraw_limit.fiat_currency}")


# ---------------------------------------------------------------------------
# 4. Withdrawal History
# ---------------------------------------------------------------------------


def list_withdrawals(client: Upbit) -> None:
    _divider("4. Withdrawal History")

    withdrawals = client.withdraws.list(limit=5)
    if not withdrawals:
        print("  No withdrawals found.")
        return

    print(f"  {'UUID':>10} {'Coin':<6} {'Amount':>14} {'State':<12}")
    print(f"  {'-' * 50}")
    for w in withdrawals:
        print(f"  {w.uuid[:8]}... {w.currency:<6} {w.amount:>14} {w.state:<12}")


# ---------------------------------------------------------------------------
# 5. Retrieve Individual Withdrawal
# ---------------------------------------------------------------------------


def retrieve_withdrawal(client: Upbit) -> None:
    _divider("5. Retrieve Individual Withdrawal")

    # Retrieve most recent withdrawal (called without uuid/txid)
    try:
        withdrawal = client.withdraws.retrieve()
        print(f"  UUID:     {withdrawal.uuid}")
        print(f"  Currency: {withdrawal.currency}")
        print(f"  Amount:   {withdrawal.amount}")
        print(f"  State:    {withdrawal.state}")
        if withdrawal.txid:
            print(f"  TxID:     {withdrawal.txid}")
    except Exception as e:
        print(f"  Failed to retrieve (may have no withdrawal history): {e}")


# ---------------------------------------------------------------------------
# 6. Crypto Withdrawal
# ---------------------------------------------------------------------------


def withdraw_coin(
    client: Upbit,
    currency: str = "USDT",
    net_type: str = "TRX",
    amount: str = "0.001",
    address: str = "<your_withdrawal_address>",
) -> None:
    _divider("6. Crypto Withdrawal")

    print(f"  Currency: {currency}")
    print(f"  Network:  {net_type}")
    print(f"  Amount:   {Decimal(amount)}")
    print(f"  Address:  {address}")

    if DRY_RUN:
        print("\n  [SKIPPED] Dry run mode — no withdrawal executed.")
        return

    if address.startswith("<"):
        print("\n  [SKIPPED] Withdrawal address not set.")
        print("  Edit the address in the code before running.")
        return

    result = client.withdraws.create_withdrawal(
        currency=currency,
        net_type=net_type,
        amount=amount,
        address=address,
        transaction_type="default",
    )
    print(f"\n  Withdrawal UUID: {result.uuid}")
    print(f"  State:           {result.state}")


# ---------------------------------------------------------------------------
# Run
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    client = Upbit(environment="sg")

    list_withdrawal_addresses(client)
    check_wallet_status(client)
    check_withdrawal_chance(client)
    list_withdrawals(client)
    retrieve_withdrawal(client)
    withdraw_coin(client)

    print(f"\n{'=' * 60}")
    print("  Withdrawal management scenario completed (SG)")
    print(f"{'=' * 60}")
    print("\n  * This example is for educational purposes only.")
    print("    Use at your own risk for actual trading.")
