# Auto-generated example — do not edit manually.
# Cancel and New Order (POST /v1/orders/cancel_and_new)
from __future__ import annotations

import asyncio
import os

from upbit import Upbit, AsyncUpbit


# ---------------------------------------------------------------------------
# sync
# ---------------------------------------------------------------------------
def sync_cancel_and_new_order() -> None:
    client = Upbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    )
    result = client.orders.cancel_and_new(
        prev_order_uuid="ad217e24-ed02-469c-9b30-c08dbbda6908",
        new_ord_type="limit",
        new_price="100000000",
    )
    print(result)


# ---------------------------------------------------------------------------
# async
# ---------------------------------------------------------------------------
async def async_cancel_and_new_order() -> None:
    async with AsyncUpbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    ) as client:
        result = await client.orders.cancel_and_new(
            prev_order_uuid="ad217e24-ed02-469c-9b30-c08dbbda6908",
            new_ord_type="limit",
            new_price="100000000",
        )
        print(result)


if __name__ == "__main__":
    print("--- sync ---")
    sync_cancel_and_new_order()
    print("--- async ---")
    asyncio.run(async_cancel_and_new_order())
