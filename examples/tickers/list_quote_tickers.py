# Auto-generated example — do not edit manually.
# List Tickers by Market (GET /v1/ticker/all)
from __future__ import annotations

import asyncio

from upbit import Upbit, AsyncUpbit


# ---------------------------------------------------------------------------
# sync
# ---------------------------------------------------------------------------
def sync_list_quote_tickers() -> None:
    client = Upbit()
    result = client.tickers.list_by_quote_currencies(
        quote_currencies="KRW,BTC,USDT",
    )
    print(result)


# ---------------------------------------------------------------------------
# async
# ---------------------------------------------------------------------------
async def async_list_quote_tickers() -> None:
    async with AsyncUpbit() as client:
        result = await client.tickers.list_by_quote_currencies(
            quote_currencies="KRW,BTC,USDT",
        )
        print(result)


if __name__ == "__main__":
    print("--- sync ---")
    sync_list_quote_tickers()
    print("--- async ---")
    asyncio.run(async_list_quote_tickers())
