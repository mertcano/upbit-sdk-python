# Auto-generated example — do not edit manually.
# List Trading Pairs (GET /v1/market/all)
from __future__ import annotations

import asyncio

from upbit import Upbit, AsyncUpbit


# ---------------------------------------------------------------------------
# sync — deafult
# ---------------------------------------------------------------------------
def sync_list_trading_pairs_deafult() -> None:
    client = Upbit()
    result = client.trading_pairs.list(
        is_details=False,
    )
    print(result)


# ---------------------------------------------------------------------------
# async — deafult
# ---------------------------------------------------------------------------
async def async_list_trading_pairs_deafult() -> None:
    async with AsyncUpbit() as client:
        result = await client.trading_pairs.list(
            is_details=False,
        )
        print(result)


if __name__ == "__main__":
    print("--- sync ---")
    sync_list_trading_pairs_deafult()
    print("--- async ---")
    asyncio.run(async_list_trading_pairs_deafult())
