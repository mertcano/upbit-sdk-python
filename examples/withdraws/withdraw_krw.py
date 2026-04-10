# Auto-generated example — do not edit manually.
# Withdraw KRW (POST /v1/withdraws/krw)
from __future__ import annotations

import asyncio
import os

from upbit import Upbit, AsyncUpbit


# ---------------------------------------------------------------------------
# sync
# ---------------------------------------------------------------------------
def sync_withdraw_krw() -> None:
    client = Upbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    )
    result = client.withdraws.create_krw_withdrawal(
        amount="10000",
        two_factor_type="naver",
    )
    print(result)


# ---------------------------------------------------------------------------
# async
# ---------------------------------------------------------------------------
async def async_withdraw_krw() -> None:
    async with AsyncUpbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    ) as client:
        result = await client.withdraws.create_krw_withdrawal(
            amount="10000",
            two_factor_type="naver",
        )
        print(result)


if __name__ == "__main__":
    print("--- sync ---")
    sync_withdraw_krw()
    print("--- async ---")
    asyncio.run(async_withdraw_krw())
