# Auto-generated example — do not edit manually.
# Deposit KRW (POST /v1/deposits/krw)
from __future__ import annotations

import asyncio
import os

from upbit import Upbit, AsyncUpbit


# ---------------------------------------------------------------------------
# sync
# ---------------------------------------------------------------------------
def sync_deposit_krw() -> None:
    client = Upbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    )
    result = client.deposits.deposit_krw(
        amount="10000",
        two_factor_type="naver",
    )
    print(result)


# ---------------------------------------------------------------------------
# async
# ---------------------------------------------------------------------------
async def async_deposit_krw() -> None:
    async with AsyncUpbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    ) as client:
        result = await client.deposits.deposit_krw(
            amount="10000",
            two_factor_type="naver",
        )
        print(result)


if __name__ == "__main__":
    print("--- sync ---")
    sync_deposit_krw()
    print("--- async ---")
    asyncio.run(async_deposit_krw())
