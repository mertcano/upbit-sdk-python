# Auto-generated example — do not edit manually.
# Batch Cancel Orders (DELETE /v1/orders/open)
from __future__ import annotations

import asyncio
import os

from upbit import Upbit, AsyncUpbit


# ---------------------------------------------------------------------------
# sync
# ---------------------------------------------------------------------------
def sync_batch_cancel_orders() -> None:
    client = Upbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    )
    result = client.orders.cancel_open(
        quote_currencies="KRW,BTC",
        cancel_side="all",
        excluded_pairs="KRW-ETH,ETH-XRP",
    )
    print(result)


# ---------------------------------------------------------------------------
# async
# ---------------------------------------------------------------------------
async def async_batch_cancel_orders() -> None:
    async with AsyncUpbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    ) as client:
        result = await client.orders.cancel_open(
            quote_currencies="KRW,BTC",
            cancel_side="all",
            excluded_pairs="KRW-ETH,ETH-XRP",
        )
        print(result)


if __name__ == "__main__":
    print("--- sync ---")
    sync_batch_cancel_orders()
    print("--- async ---")
    asyncio.run(async_batch_cancel_orders())
