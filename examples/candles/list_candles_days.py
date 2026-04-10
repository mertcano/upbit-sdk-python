# Auto-generated example — do not edit manually.
# List Day Candles (GET /v1/candles/days)
from __future__ import annotations

import asyncio

from upbit import Upbit, AsyncUpbit


# ---------------------------------------------------------------------------
# sync
# ---------------------------------------------------------------------------
def sync_list_candles_days() -> None:
    client = Upbit()
    result = client.candles.list_days(
        market="KRW-BTC",
    )
    print(result)


# ---------------------------------------------------------------------------
# async
# ---------------------------------------------------------------------------
async def async_list_candles_days() -> None:
    async with AsyncUpbit() as client:
        result = await client.candles.list_days(
            market="KRW-BTC",
        )
        print(result)


if __name__ == "__main__":
    print("--- sync ---")
    sync_list_candles_days()
    print("--- async ---")
    asyncio.run(async_list_candles_days())
