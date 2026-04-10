# Auto-generated example — do not edit manually.
# Get Withdrawal (GET /v1/withdraw)
from __future__ import annotations

import asyncio
import os

from upbit import Upbit, AsyncUpbit


# ---------------------------------------------------------------------------
# sync
# ---------------------------------------------------------------------------
def sync_get_withdrawal() -> None:
    client = Upbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    )
    result = client.withdraws.retrieve(
        currency="BTC",
    )
    print(result)


# ---------------------------------------------------------------------------
# async
# ---------------------------------------------------------------------------
async def async_get_withdrawal() -> None:
    async with AsyncUpbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    ) as client:
        result = await client.withdraws.retrieve(
            currency="BTC",
        )
        print(result)


if __name__ == "__main__":
    print("--- sync ---")
    sync_get_withdrawal()
    print("--- async ---")
    asyncio.run(async_get_withdrawal())
