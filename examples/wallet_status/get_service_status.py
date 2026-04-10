# Auto-generated example — do not edit manually.
# Get Deposit/Withdrawal Service Status (GET /v1/status/wallet)
from __future__ import annotations

import asyncio
import os

from upbit import Upbit, AsyncUpbit


# ---------------------------------------------------------------------------
# sync
# ---------------------------------------------------------------------------
def sync_get_service_status() -> None:
    client = Upbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    )
    result = client.wallet_status.list()
    print(result)


# ---------------------------------------------------------------------------
# async
# ---------------------------------------------------------------------------
async def async_get_service_status() -> None:
    async with AsyncUpbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    ) as client:
        result = await client.wallet_status.list()
        print(result)


if __name__ == "__main__":
    print("--- sync ---")
    sync_get_service_status()
    print("--- async ---")
    asyncio.run(async_get_service_status())
