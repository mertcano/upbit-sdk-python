# Auto-generated example — do not edit manually.
# Cancel Orders by IDs (DELETE /v1/orders/uuids)
from __future__ import annotations

import asyncio
import os

from upbit import Upbit, AsyncUpbit


# ---------------------------------------------------------------------------
# sync
# ---------------------------------------------------------------------------
def sync_cancel_orders_by_ids() -> None:
    client = Upbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    )
    result = client.orders.cancel_by_uuids(
        uuids=["bbbb8e07-1689-4769-af3e-a117016623f8", "4312ba49-5f1a-4a01-9f3b-2d2bce17267e", "bdb49a54-de36-4eb4-a963-9c8d4337a9da"],
    )
    print(result)


# ---------------------------------------------------------------------------
# async
# ---------------------------------------------------------------------------
async def async_cancel_orders_by_ids() -> None:
    async with AsyncUpbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    ) as client:
        result = await client.orders.cancel_by_uuids(
            uuids=["bbbb8e07-1689-4769-af3e-a117016623f8", "4312ba49-5f1a-4a01-9f3b-2d2bce17267e", "bdb49a54-de36-4eb4-a963-9c8d4337a9da"],
        )
        print(result)


if __name__ == "__main__":
    print("--- sync ---")
    sync_cancel_orders_by_ids()
    print("--- async ---")
    asyncio.run(async_cancel_orders_by_ids())
