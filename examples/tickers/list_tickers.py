# Auto-generated example — do not edit manually.
# List Tickers by Pairs (GET /v1/ticker)
from __future__ import annotations

import asyncio

from upbit import Upbit, AsyncUpbit


# ---------------------------------------------------------------------------
# sync
# ---------------------------------------------------------------------------
def sync_list_tickers() -> None:
    client = Upbit()
    result = client.tickers.list_by_trading_pairs(
        markets="KRW-BTC,KRW-ETH",
    )
    print(result)


# ---------------------------------------------------------------------------
# async
# ---------------------------------------------------------------------------
async def async_list_tickers() -> None:
    async with AsyncUpbit() as client:
        result = await client.tickers.list_by_trading_pairs(
            markets="KRW-BTC,KRW-ETH",
        )
        print(result)


if __name__ == "__main__":
    print("--- sync ---")
    sync_list_tickers()
    print("--- async ---")
    asyncio.run(async_list_tickers())
