# Auto-generated example — do not edit manually.
# List Closed Orders (GET /v1/orders/closed)
from __future__ import annotations

import asyncio
import os

from upbit import Upbit, AsyncUpbit


# ---------------------------------------------------------------------------
# sync
# ---------------------------------------------------------------------------
def sync_list_closed_orders() -> None:
    client = Upbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    )
    result = client.orders.list_closed(
        market="KRW-BTC",
        states=["done", "cancel"],
    )
    print(result)


# ---------------------------------------------------------------------------
# async
# ---------------------------------------------------------------------------
async def async_list_closed_orders() -> None:
    async with AsyncUpbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    ) as client:
        result = await client.orders.list_closed(
            market="KRW-BTC",
            states=["done", "cancel"],
        )
        print(result)


if __name__ == "__main__":
    print("--- sync ---")
    sync_list_closed_orders()
    print("--- async ---")
    asyncio.run(async_list_closed_orders())
