# Auto-generated example — do not edit manually.
# List Second Candles (GET /v1/candles/seconds)
from __future__ import annotations

import asyncio

from upbit import Upbit, AsyncUpbit


# ---------------------------------------------------------------------------
# sync
# ---------------------------------------------------------------------------
def sync_list_candles_seconds() -> None:
    client = Upbit()
    result = client.candles.list_seconds(
        market="KRW-BTC",
    )
    print(result)


# ---------------------------------------------------------------------------
# async
# ---------------------------------------------------------------------------
async def async_list_candles_seconds() -> None:
    async with AsyncUpbit() as client:
        result = await client.candles.list_seconds(
            market="KRW-BTC",
        )
        print(result)


if __name__ == "__main__":
    print("--- sync ---")
    sync_list_candles_seconds()
    print("--- async ---")
    asyncio.run(async_list_candles_seconds())
