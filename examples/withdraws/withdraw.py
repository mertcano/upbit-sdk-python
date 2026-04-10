# Auto-generated example — do not edit manually.
# Withdraw Digital Asset (POST /v1/withdraws/coin)
from __future__ import annotations

import asyncio
import os

from upbit import Upbit, AsyncUpbit


# ---------------------------------------------------------------------------
# sync
# ---------------------------------------------------------------------------
def sync_withdraw() -> None:
    client = Upbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    )
    result = client.withdraws.create_withdrawal(
        currency="BTC",
        net_type="BTC",
        amount="0.01",
        address="1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa",
    )
    print(result)


# ---------------------------------------------------------------------------
# async
# ---------------------------------------------------------------------------
async def async_withdraw() -> None:
    async with AsyncUpbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    ) as client:
        result = await client.withdraws.create_withdrawal(
            currency="BTC",
            net_type="BTC",
            amount="0.01",
            address="1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa",
        )
        print(result)


if __name__ == "__main__":
    print("--- sync ---")
    sync_withdraw()
    print("--- async ---")
    asyncio.run(async_withdraw())
