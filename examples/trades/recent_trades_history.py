# Auto-generated example — do not edit manually.
# Recent Trades History (GET /v1/trades/ticks)
from __future__ import annotations

import asyncio

from upbit import Upbit, AsyncUpbit


# ---------------------------------------------------------------------------
# sync
# ---------------------------------------------------------------------------
def sync_recent_trades_history() -> None:
    client = Upbit()
    result = client.trades.list(
        market="KRW-BTC",
    )
    print(result)


# ---------------------------------------------------------------------------
# async
# ---------------------------------------------------------------------------
async def async_recent_trades_history() -> None:
    async with AsyncUpbit() as client:
        result = await client.trades.list(
            market="KRW-BTC",
        )
        print(result)


if __name__ == "__main__":
    print("--- sync ---")
    sync_recent_trades_history()
    print("--- async ---")
    asyncio.run(async_recent_trades_history())
