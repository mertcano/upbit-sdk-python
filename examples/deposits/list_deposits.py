# Auto-generated example — do not edit manually.
# List Deposits (GET /v1/deposits)
from __future__ import annotations

import asyncio
import os

from upbit import Upbit, AsyncUpbit


# ---------------------------------------------------------------------------
# sync
# ---------------------------------------------------------------------------
def sync_list_deposits() -> None:
    client = Upbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    )
    result = client.deposits.list(
        currency="KRW",
    )
    for item in result:
        print(item)


# ---------------------------------------------------------------------------
# async
# ---------------------------------------------------------------------------
async def async_list_deposits() -> None:
    async with AsyncUpbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    ) as client:
        result = await client.deposits.list(
            currency="KRW",
        )
        async for item in result:
            print(item)


if __name__ == "__main__":
    print("--- sync ---")
    sync_list_deposits()
    print("--- async ---")
    asyncio.run(async_list_deposits())
