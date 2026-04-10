# Auto-generated example — do not edit manually.
# Get Available Deposit Information (GET /v1/deposits/chance/coin)
from __future__ import annotations

import asyncio
import os

from upbit import Upbit, AsyncUpbit


# ---------------------------------------------------------------------------
# sync
# ---------------------------------------------------------------------------
def sync_available_deposit_information() -> None:
    client = Upbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    )
    result = client.deposits.retrieve_chance(
        currency="BTC",
        net_type="BTC",
    )
    print(result)


# ---------------------------------------------------------------------------
# async
# ---------------------------------------------------------------------------
async def async_available_deposit_information() -> None:
    async with AsyncUpbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    ) as client:
        result = await client.deposits.retrieve_chance(
            currency="BTC",
            net_type="BTC",
        )
        print(result)


if __name__ == "__main__":
    print("--- sync ---")
    sync_available_deposit_information()
    print("--- async ---")
    asyncio.run(async_available_deposit_information())
