# Auto-generated example — do not edit manually.
# Get Order (GET /v1/order)
from __future__ import annotations

import asyncio
import os

from upbit import Upbit, AsyncUpbit


# ---------------------------------------------------------------------------
# sync
# ---------------------------------------------------------------------------
def sync_get_order() -> None:
    client = Upbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    )
    result = client.orders.retrieve(
        uuid="9ca023a5-851b-4fec-9f0a-48cd83c2eaae",
    )
    print(result)


# ---------------------------------------------------------------------------
# async
# ---------------------------------------------------------------------------
async def async_get_order() -> None:
    async with AsyncUpbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    ) as client:
        result = await client.orders.retrieve(
            uuid="9ca023a5-851b-4fec-9f0a-48cd83c2eaae",
        )
        print(result)


# ---------------------------------------------------------------------------
# sync — by_identifier
# ---------------------------------------------------------------------------
def sync_get_order_by_identifier() -> None:
    client = Upbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    )
    result = client.orders.retrieve(
        identifier="9ca023a5-851b-4fec-9f0a-48cd83c2eaae",
    )
    print(result)


# ---------------------------------------------------------------------------
# async — by_identifier
# ---------------------------------------------------------------------------
async def async_get_order_by_identifier() -> None:
    async with AsyncUpbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    ) as client:
        result = await client.orders.retrieve(
            identifier="9ca023a5-851b-4fec-9f0a-48cd83c2eaae",
        )
        print(result)


if __name__ == "__main__":
    print("--- sync ---")
    sync_get_order()
    sync_get_order_by_identifier()
    print("--- async ---")
    asyncio.run(async_get_order())
    asyncio.run(async_get_order_by_identifier())
