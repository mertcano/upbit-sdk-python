# Auto-generated example — do not edit manually.
# List Minute Candles (GET /v1/candles/minutes/{unit})
from __future__ import annotations

import asyncio

from upbit import Upbit, AsyncUpbit


# ---------------------------------------------------------------------------
# sync
# ---------------------------------------------------------------------------
def sync_list_candles_minutes() -> None:
    client = Upbit()
    result = client.candles.list_minutes(
        15,
        market="KRW-BTC",
    )
    print(result)


# ---------------------------------------------------------------------------
# async
# ---------------------------------------------------------------------------
async def async_list_candles_minutes() -> None:
    async with AsyncUpbit() as client:
        result = await client.candles.list_minutes(
            15,
            market="KRW-BTC",
        )
        print(result)


if __name__ == "__main__":
    print("--- sync ---")
    sync_list_candles_minutes()
    print("--- async ---")
    asyncio.run(async_list_candles_minutes())
