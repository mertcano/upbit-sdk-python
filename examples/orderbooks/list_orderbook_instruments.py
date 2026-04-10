# Auto-generated example — do not edit manually.
# List Orderbook Instruments (GET /v1/orderbook/instruments)
from __future__ import annotations

import asyncio

from upbit import Upbit, AsyncUpbit


# ---------------------------------------------------------------------------
# sync
# ---------------------------------------------------------------------------
def sync_list_orderbook_instruments() -> None:
    client = Upbit()
    result = client.orderbooks.list_instruments(
        markets="KRW-BTC,KRW-ETH",
    )
    print(result)


# ---------------------------------------------------------------------------
# async
# ---------------------------------------------------------------------------
async def async_list_orderbook_instruments() -> None:
    async with AsyncUpbit() as client:
        result = await client.orderbooks.list_instruments(
            markets="KRW-BTC,KRW-ETH",
        )
        print(result)


if __name__ == "__main__":
    print("--- sync ---")
    sync_list_orderbook_instruments()
    print("--- async ---")
    asyncio.run(async_list_orderbook_instruments())
