# Auto-generated example — do not edit manually.
# Cancel Order (DELETE /v1/order)
from __future__ import annotations

import asyncio
import os

from upbit import Upbit, AsyncUpbit


# ---------------------------------------------------------------------------
# sync
# ---------------------------------------------------------------------------
def sync_cancel_order() -> None:
    client = Upbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    )
    result = client.orders.cancel(
        uuid="cdd92199-2897-4e14-9448-f923320408ad",
    )
    print(result)


# ---------------------------------------------------------------------------
# async
# ---------------------------------------------------------------------------
async def async_cancel_order() -> None:
    async with AsyncUpbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    ) as client:
        result = await client.orders.cancel(
            uuid="cdd92199-2897-4e14-9448-f923320408ad",
        )
        print(result)


if __name__ == "__main__":
    print("--- sync ---")
    sync_cancel_order()
    print("--- async ---")
    asyncio.run(async_cancel_order())
