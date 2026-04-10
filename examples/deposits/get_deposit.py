# Auto-generated example — do not edit manually.
# Get Deposit (GET /v1/deposit)
from __future__ import annotations

import asyncio
import os

from upbit import Upbit, AsyncUpbit


# ---------------------------------------------------------------------------
# sync
# ---------------------------------------------------------------------------
def sync_get_deposit() -> None:
    client = Upbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    )
    result = client.deposits.retrieve(
        uuid="94332e99-3a87-4a35-ad98-28b0c969f830",
    )
    print(result)


# ---------------------------------------------------------------------------
# async
# ---------------------------------------------------------------------------
async def async_get_deposit() -> None:
    async with AsyncUpbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    ) as client:
        result = await client.deposits.retrieve(
            uuid="94332e99-3a87-4a35-ad98-28b0c969f830",
        )
        print(result)


if __name__ == "__main__":
    print("--- sync ---")
    sync_get_deposit()
    print("--- async ---")
    asyncio.run(async_get_deposit())
