# Auto-generated example — do not edit manually.
# Get Orderbook (GET /v1/orderbook)
from __future__ import annotations

import asyncio

from upbit import Upbit, AsyncUpbit


# ---------------------------------------------------------------------------
# sync
# ---------------------------------------------------------------------------
def sync_list_orderbooks() -> None:
    client = Upbit()
    result = client.orderbooks.list(
        markets="KRW-BTC,KRW-ETH",
    )
    print(result)


# ---------------------------------------------------------------------------
# async
# ---------------------------------------------------------------------------
async def async_list_orderbooks() -> None:
    async with AsyncUpbit() as client:
        result = await client.orderbooks.list(
            markets="KRW-BTC,KRW-ETH",
        )
        print(result)


if __name__ == "__main__":
    print("--- sync ---")
    sync_list_orderbooks()
    print("--- async ---")
    asyncio.run(async_list_orderbooks())
