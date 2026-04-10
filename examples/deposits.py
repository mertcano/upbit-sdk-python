"""Deposit Management Scenario (SG — Singapore).

Demonstrates deposit management features using the Upbit Exchange API
on the Singapore (SG) environment.
  - List deposit addresses
  - Retrieve specific deposit address
  - Create deposit address
  - Retrieve deposit chance
  - List deposit history
  - Retrieve individual deposit (by UUID/TxID)
  - List Travel Rule supported VASPs
  - Verify Travel Rule (by deposit UUID)

Dry run (default):
    Queries deposit info only. No addresses created.
    Safe to run immediately for testing.

Live execution (DRY_RUN=false):
    Creates a deposit address and runs Travel Rule verification.
    (Travel Rule verification requires an actual deposit UUID and VASP UUID.)

Usage:
    # Dry run (default) — queries only
    UPBIT_ACCESS_KEY=<key> UPBIT_SECRET_KEY=<secret> uv run examples/deposits.py

    # Live execution — includes address creation and travel rule verification
    DRY_RUN=false UPBIT_ACCESS_KEY=<key> UPBIT_SECRET_KEY=<secret> uv run examples/deposits.py
"""

from __future__ import annotations

import os

from upbit import Upbit
from upbit.types import DepositAddress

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
# 1. List Deposit Addresses
# ---------------------------------------------------------------------------


def list_deposit_addresses(client: Upbit) -> None:
    _divider("1. Deposit Addresses")

    addresses = client.deposits.list_coin_addresses()
    if not addresses:
        print("  No deposit addresses found.")
        return

    print(f"  {'Currency':<8} {'Network':<8} {'Address'}")
    print(f"  {'-' * 50}")
    for addr in addresses[:10]:
        deposit_addr = addr.deposit_address or "(not created)"
        print(f"  {addr.currency:<8} {addr.net_type:<8} {deposit_addr}")


# ---------------------------------------------------------------------------
# 2. Retrieve Deposit Address
# ---------------------------------------------------------------------------


def retrieve_deposit_address(client: Upbit, currency: str = "BTC", net_type: str = "BTC") -> None:
    _divider(f"2. {currency} Deposit Address")

    try:
        address = client.deposits.retrieve_coin_address(
            currency=currency,
            net_type=net_type,
        )
        if address.deposit_address:
            print(f"  Currency: {address.currency}")
            print(f"  Network:  {address.net_type}")
            print(f"  Address:  {address.deposit_address}")
            if address.secondary_address:
                print(f"  Memo/Tag: {address.secondary_address}")
        else:
            print(f"  {currency} deposit address has not been created yet.")
    except Exception as e:
        print(f"  Failed to retrieve deposit address: {e}")


# ---------------------------------------------------------------------------
# 3. Create Deposit Address
# ---------------------------------------------------------------------------


def create_deposit_address(client: Upbit, currency: str = "USDT", net_type: str = "TRX") -> None:
    _divider(f"3. Create {currency}({net_type}) Deposit Address")

    if DRY_RUN:
        print("  [SKIPPED] Dry run mode — no address created.")
        print(f"  Target: {currency} ({net_type})")
        return

    try:
        result = client.deposits.create_coin_address(
            currency=currency,
            net_type=net_type,
        )

        if isinstance(result, DepositAddress):
            # Address returned immediately
            print(f"  Currency: {result.currency}")
            print(f"  Network:  {result.net_type}")
            print(f"  Address:  {result.deposit_address}")
            if result.secondary_address:
                print(f"  Memo/Tag: {result.secondary_address}")
        else:
            # Address creation requested asynchronously (GenerateCoinAddressResponse)
            print(f"  Request status: {result.success}")
            print(f"  Message:        {result.message}")
    except Exception as e:
        print(f"  Failed to create deposit address: {e}")


# ---------------------------------------------------------------------------
# 4. Deposit Chance
# ---------------------------------------------------------------------------


def retrieve_deposit_chance(client: Upbit, currency: str = "BTC", net_type: str = "BTC") -> None:
    _divider(f"4. {currency} Deposit Chance")

    chance = client.deposits.retrieve_chance(
        currency=currency,
        net_type=net_type,
    )
    print(f"  Depositable:    {'Yes' if chance.is_deposit_possible else 'No'}")
    print(f"  Min Amount:     {chance.minimum_deposit_amount}")
    print(f"  Confirmations:  {chance.minimum_deposit_confirmations}")
    if not chance.is_deposit_possible:
        print(f"  Reason:         {chance.deposit_impossible_reason}")


# ---------------------------------------------------------------------------
# 5. Deposit History
# ---------------------------------------------------------------------------


def list_deposits(client: Upbit) -> None:
    _divider("5. Deposit History")

    deposits = client.deposits.list(limit=5)
    if not deposits:
        print("  No deposits found.")
        return

    print(f"  {'UUID':>10} {'Coin':<6} {'Amount':>14} {'State':<24}")
    print(f"  {'-' * 60}")
    for d in deposits:
        print(f"  {d.uuid[:8]}... {d.currency:<6} {d.amount:>14} {d.state:<24}")


# ---------------------------------------------------------------------------
# 6. Retrieve Individual Deposit
# ---------------------------------------------------------------------------


def retrieve_deposit(client: Upbit) -> None:
    _divider("6. Retrieve Individual Deposit")

    # Retrieve most recent deposit (called without uuid/txid)
    try:
        deposit = client.deposits.retrieve()
        print(f"  UUID:     {deposit.uuid}")
        print(f"  Currency: {deposit.currency}")
        print(f"  Amount:   {deposit.amount}")
        print(f"  State:    {deposit.state}")
        if deposit.txid:
            print(f"  TxID:     {deposit.txid}")

        # Re-retrieve by UUID
        print()
        same = client.deposits.retrieve(uuid=deposit.uuid)
        print(f"  Re-query by UUID state: {same.state}")

        # Re-retrieve by TxID
        if deposit.txid:
            same_by_txid = client.deposits.retrieve(txid=deposit.txid, currency=deposit.currency)
            print(f"  Re-query by TxID state: {same_by_txid.state}")
    except Exception as e:
        print(f"  Failed to retrieve deposit: {e}")


# ---------------------------------------------------------------------------
# 7. Travel Rule VASPs
# ---------------------------------------------------------------------------


def list_travel_rule_vasps(client: Upbit) -> None:
    _divider("7. Travel Rule Supported VASPs")

    vasps = client.travel_rule.list_vasps()
    print(f"  Total VASPs: {len(vasps)}\n")

    print(f"  {'VASP Name':<20} {'UUID'}")
    print(f"  {'-' * 50}")
    for v in vasps[:10]:
        print(f"  {v.vasp_name:<20} {v.vasp_uuid}")

    if len(vasps) > 10:
        print(f"  ... and {len(vasps) - 10} more")


# ---------------------------------------------------------------------------
# 8. Verify Travel Rule
# ---------------------------------------------------------------------------


def verify_travel_rule(
    client: Upbit,
    deposit_uuid: str = "<your_deposit_uuid>",
    vasp_uuid: str = "<deposit_vasp_uuid>",
) -> None:
    _divider("8. Verify Travel Rule")

    print(f"  Deposit UUID: {deposit_uuid}")
    print(f"  VASP UUID:    {vasp_uuid}")

    if DRY_RUN:
        print("\n  [SKIPPED] Dry run mode — travel rule verification skipped.")
        return

    if deposit_uuid.startswith("<"):
        print("\n  [SKIPPED] Deposit UUID not set.")
        print("  Update the deposit_uuid in the code before running.")
        return

    if vasp_uuid.startswith("<"):
        print("\n  [SKIPPED] VASP UUID not set.")
        print("  Update the vasp_uuid in the code before running.")
        return

    try:
        result = client.travel_rule.verify_deposit_by_uuid(
            deposit_uuid=deposit_uuid,
            vasp_uuid=vasp_uuid,
        )
        print(f"  Deposit UUID:        {result.deposit_uuid}")
        print(f"  Deposit State:       {result.deposit_state}")
        print(f"  Verification Result: {result.verification_result}")
    except Exception as e:
        print(f"  Failed to verify travel rule: {e}")


# ---------------------------------------------------------------------------
# Run
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    client = Upbit(environment="sg")

    list_deposit_addresses(client)
    retrieve_deposit_address(client)
    create_deposit_address(client)
    retrieve_deposit_chance(client)
    list_deposits(client)
    retrieve_deposit(client)
    list_travel_rule_vasps(client)
    verify_travel_rule(client)

    print(f"\n{'=' * 60}")
    print("  Deposit management scenario completed (SG)")
    print(f"{'=' * 60}")
    print("\n  * This example is for educational purposes only.")
    print("    Use at your own risk for actual trading.")
