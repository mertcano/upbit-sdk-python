# Auto-generated example — do not edit manually.
# List Withdrawals (GET /v1/withdraws)
from __future__ import annotations

import asyncio
import os

from upbit import Upbit, AsyncUpbit


# ---------------------------------------------------------------------------
# sync
# ---------------------------------------------------------------------------
def sync_list_withdrawals() -> None:
    client = Upbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    )
    result = client.withdraws.list(
        currency="XRP",
        state="DONE",
    )
    for item in result:
        print(item)


# ---------------------------------------------------------------------------
# async
# ---------------------------------------------------------------------------
async def async_list_withdrawals() -> None:
    async with AsyncUpbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    ) as client:
        result = await client.withdraws.list(
            currency="XRP",
            state="DONE",
        )
        async for item in result:
            print(item)


if __name__ == "__main__":
    print("--- sync ---")
    sync_list_withdrawals()
    print("--- async ---")
    asyncio.run(async_list_withdrawals())
