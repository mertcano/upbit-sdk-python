# Auto-generated example — do not edit manually.
# List Travel Rule Supporting VASPs (GET /v1/travel_rule/vasps)
from __future__ import annotations

import asyncio
import os

from upbit import Upbit, AsyncUpbit


# ---------------------------------------------------------------------------
# sync
# ---------------------------------------------------------------------------
def sync_list_travelrule_vasps() -> None:
    client = Upbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    )
    result = client.travel_rule.list_vasps()
    print(result)


# ---------------------------------------------------------------------------
# async
# ---------------------------------------------------------------------------
async def async_list_travelrule_vasps() -> None:
    async with AsyncUpbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    ) as client:
        result = await client.travel_rule.list_vasps()
        print(result)


if __name__ == "__main__":
    print("--- sync ---")
    sync_list_travelrule_vasps()
    print("--- async ---")
    asyncio.run(async_list_travelrule_vasps())
