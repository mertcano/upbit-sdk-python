# Auto-generated example — do not edit manually.
# List Open Orders (GET /v1/orders/open)
from __future__ import annotations

import asyncio
import os

from upbit import Upbit, AsyncUpbit


# ---------------------------------------------------------------------------
# sync
# ---------------------------------------------------------------------------
def sync_list_open_orders() -> None:
    client = Upbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    )
    result = client.orders.list_open(
        market="KRW-BTC",
        states=["wait", "watch"],
    )
    for item in result:
        print(item)


# ---------------------------------------------------------------------------
# async
# ---------------------------------------------------------------------------
async def async_list_open_orders() -> None:
    async with AsyncUpbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    ) as client:
        result = await client.orders.list_open(
            market="KRW-BTC",
            states=["wait", "watch"],
        )
        async for item in result:
            print(item)


if __name__ == "__main__":
    print("--- sync ---")
    sync_list_open_orders()
    print("--- async ---")
    asyncio.run(async_list_open_orders())
