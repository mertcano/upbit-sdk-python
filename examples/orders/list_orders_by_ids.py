# Auto-generated example — do not edit manually.
# List Orders by IDs (GET /v1/orders/uuids)
from __future__ import annotations

import asyncio
import os

from upbit import Upbit, AsyncUpbit


# ---------------------------------------------------------------------------
# sync
# ---------------------------------------------------------------------------
def sync_list_orders_by_ids() -> None:
    client = Upbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    )
    result = client.orders.list_by_uuids(
        uuids=["5d303952-8be9-41e6-915b-121a90026248", "3944c2c1-bd8c-441a-aa25-2370d08217a9", "5b95451b-971e-4e76-8f61-5ff441f078d5", "3b67e543-8ad3-48d0-8451-0dad315cae73"],
    )
    print(result)


# ---------------------------------------------------------------------------
# async
# ---------------------------------------------------------------------------
async def async_list_orders_by_ids() -> None:
    async with AsyncUpbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    ) as client:
        result = await client.orders.list_by_uuids(
            uuids=["5d303952-8be9-41e6-915b-121a90026248", "3944c2c1-bd8c-441a-aa25-2370d08217a9", "5b95451b-971e-4e76-8f61-5ff441f078d5", "3b67e543-8ad3-48d0-8451-0dad315cae73"],
        )
        print(result)


if __name__ == "__main__":
    print("--- sync ---")
    sync_list_orders_by_ids()
    print("--- async ---")
    asyncio.run(async_list_orders_by_ids())
