# Auto-generated example — do not edit manually.
# Test Order Creation (POST /v1/orders/test)
from __future__ import annotations

import asyncio
import os

from upbit import Upbit, AsyncUpbit


# ---------------------------------------------------------------------------
# sync
# ---------------------------------------------------------------------------
def sync_test_order() -> None:
    client = Upbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    )
    result = client.orders.test_create(
        market="KRW-BTC",
        side="bid",
        volume="1",
        price="14000000",
        ord_type="limit",
    )
    print(result)


# ---------------------------------------------------------------------------
# async
# ---------------------------------------------------------------------------
async def async_test_order() -> None:
    async with AsyncUpbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    ) as client:
        result = await client.orders.test_create(
            market="KRW-BTC",
            side="bid",
            volume="1",
            price="14000000",
            ord_type="limit",
        )
        print(result)


if __name__ == "__main__":
    print("--- sync ---")
    sync_test_order()
    print("--- async ---")
    asyncio.run(async_test_order())
