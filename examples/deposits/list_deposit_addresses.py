# Auto-generated example — do not edit manually.
# List Deposit Addresses (GET /v1/deposits/coin_addresses)
from __future__ import annotations

import asyncio
import os

from upbit import Upbit, AsyncUpbit


# ---------------------------------------------------------------------------
# sync
# ---------------------------------------------------------------------------
def sync_list_deposit_addresses() -> None:
    client = Upbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    )
    result = client.deposits.list_coin_addresses()
    print(result)


# ---------------------------------------------------------------------------
# async
# ---------------------------------------------------------------------------
async def async_list_deposit_addresses() -> None:
    async with AsyncUpbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    ) as client:
        result = await client.deposits.list_coin_addresses()
        print(result)


if __name__ == "__main__":
    print("--- sync ---")
    sync_list_deposit_addresses()
    print("--- async ---")
    asyncio.run(async_list_deposit_addresses())
