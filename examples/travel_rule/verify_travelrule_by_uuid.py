# Auto-generated example — do not edit manually.
# Verify Travel Rule by Deposit UUID (POST /v1/travel_rule/deposit/uuid)
from __future__ import annotations

import asyncio
import os

from upbit import Upbit, AsyncUpbit


# ---------------------------------------------------------------------------
# sync
# ---------------------------------------------------------------------------
def sync_verify_travelrule_by_uuid() -> None:
    client = Upbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    )
    result = client.travel_rule.verify_deposit_by_uuid(
        deposit_uuid="5b871d34-fe38-4025-8f5c-9b22028f85d3",
        vasp_uuid="8d4fe968-82b2-42e5-822f-3840a245f802",
    )
    print(result)


# ---------------------------------------------------------------------------
# async
# ---------------------------------------------------------------------------
async def async_verify_travelrule_by_uuid() -> None:
    async with AsyncUpbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    ) as client:
        result = await client.travel_rule.verify_deposit_by_uuid(
            deposit_uuid="5b871d34-fe38-4025-8f5c-9b22028f85d3",
            vasp_uuid="8d4fe968-82b2-42e5-822f-3840a245f802",
        )
        print(result)


if __name__ == "__main__":
    print("--- sync ---")
    sync_verify_travelrule_by_uuid()
    print("--- async ---")
    asyncio.run(async_verify_travelrule_by_uuid())
