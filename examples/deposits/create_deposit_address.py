# Auto-generated example — do not edit manually.
# Create Deposit Address (POST /v1/deposits/generate_coin_address)
from __future__ import annotations

import asyncio
import os

from upbit import Upbit, AsyncUpbit


# ---------------------------------------------------------------------------
# sync
# ---------------------------------------------------------------------------
def sync_create_deposit_address() -> None:
    client = Upbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    )
    result = client.deposits.create_coin_address(
        currency="BTC",
        net_type="BTC",
    )
    print(result)


# ---------------------------------------------------------------------------
# async
# ---------------------------------------------------------------------------
async def async_create_deposit_address() -> None:
    async with AsyncUpbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    ) as client:
        result = await client.deposits.create_coin_address(
            currency="BTC",
            net_type="BTC",
        )
        print(result)


if __name__ == "__main__":
    print("--- sync ---")
    sync_create_deposit_address()
    print("--- async ---")
    asyncio.run(async_create_deposit_address())
