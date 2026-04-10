# Auto-generated example — do not edit manually.
# Connect to private WebSocket (GET /websocket/v1/private)
from __future__ import annotations

import asyncio
import os

from upbit import AsyncUpbit, Upbit


# ---------------------------------------------------------------------------
# sync — myOrder
# ---------------------------------------------------------------------------
def sync_ws_connect_private_myOrder() -> None:
    client = Upbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    )
    with client.ws_stream.my_order(["KRW-BTC", "KRW-ETH"]) as stream:
        for i, event in enumerate(stream):
            print(event)
            if i >= 9:
                break


# ---------------------------------------------------------------------------
# async — myOrder
# ---------------------------------------------------------------------------
async def async_ws_connect_private_myOrder() -> None:
    async with AsyncUpbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    ) as client:
        async with client.ws_stream.my_order(["KRW-BTC", "KRW-ETH"]) as stream:
            i = 0
            async for event in stream:
                print(event)
                i += 1
                if i >= 10:
                    break


# ---------------------------------------------------------------------------
# sync — myAsset
# ---------------------------------------------------------------------------
def sync_ws_connect_private_myAsset() -> None:
    client = Upbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    )
    with client.ws_stream.my_asset() as stream:
        for i, event in enumerate(stream):
            print(event)
            if i >= 9:
                break


# ---------------------------------------------------------------------------
# async — myAsset
# ---------------------------------------------------------------------------
async def async_ws_connect_private_myAsset() -> None:
    async with AsyncUpbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    ) as client:
        async with client.ws_stream.my_asset() as stream:
            i = 0
            async for event in stream:
                print(event)
                i += 1
                if i >= 10:
                    break


# ---------------------------------------------------------------------------
# sync — multi-type
# ---------------------------------------------------------------------------
def sync_ws_connect_private() -> None:
    client = Upbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    )

    with client.ws_stream.subscribe_private(
        my_order=["KRW-BTC", "KRW-ETH"],
        my_asset=True,
    ) as stream:
        for i, event in enumerate(stream):
            print(event)
            if i >= 9:
                break


# ---------------------------------------------------------------------------
# async — multi-type
# ---------------------------------------------------------------------------
async def async_ws_connect_private() -> None:
    async with AsyncUpbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    ) as client:
        async with client.ws_stream.subscribe_private(
            my_order=["KRW-BTC", "KRW-ETH"],
            my_asset=True,
        ) as stream:
            i = 0
            async for event in stream:
                print(event)
                i += 1
                if i >= 10:
                    break


if __name__ == "__main__":
    print("--- sync myOrder ---")
    sync_ws_connect_private_myOrder()
    print("--- sync myAsset ---")
    sync_ws_connect_private_myAsset()
    print("--- sync multi-type ---")
    sync_ws_connect_private()
    print("--- async myOrder ---")
    asyncio.run(async_ws_connect_private_myOrder())
    print("--- async myAsset ---")
    asyncio.run(async_ws_connect_private_myAsset())
    print("--- async multi-type ---")
    asyncio.run(async_ws_connect_private())
