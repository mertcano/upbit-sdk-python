# Auto-generated example — do not edit manually.
# Cancel Withdrawal (DELETE /v1/withdraws/coin)
from __future__ import annotations

import asyncio
import os

from upbit import Upbit, AsyncUpbit


# ---------------------------------------------------------------------------
# sync
# ---------------------------------------------------------------------------
def sync_cancel_withdrawal() -> None:
    client = Upbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    )
    result = client.withdraws.cancel_withdrawal(
        uuid="9f432943-54e0-40b7-825f-b6fec8b42b79",
    )
    print(result)


# ---------------------------------------------------------------------------
# async
# ---------------------------------------------------------------------------
async def async_cancel_withdrawal() -> None:
    async with AsyncUpbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    ) as client:
        result = await client.withdraws.cancel_withdrawal(
            uuid="9f432943-54e0-40b7-825f-b6fec8b42b79",
        )
        print(result)


if __name__ == "__main__":
    print("--- sync ---")
    sync_cancel_withdrawal()
    print("--- async ---")
    asyncio.run(async_cancel_withdrawal())
