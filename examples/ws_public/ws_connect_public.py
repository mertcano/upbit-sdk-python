# Auto-generated example — do not edit manually.
# Connect to public WebSocket (GET /websocket/v1)
from __future__ import annotations

import asyncio

from upbit import AsyncUpbit, Upbit


# ---------------------------------------------------------------------------
# sync — ticker
# ---------------------------------------------------------------------------
def sync_ws_connect_public_ticker() -> None:
    client = Upbit()
    with client.ws_stream.ticker(["KRW-BTC", "KRW-ETH"]) as stream:
        for i, event in enumerate(stream):
            print(event)
            if i >= 9:
                break


# ---------------------------------------------------------------------------
# async — ticker
# ---------------------------------------------------------------------------
async def async_ws_connect_public_ticker() -> None:
    async with AsyncUpbit() as client:
        async with client.ws_stream.ticker(["KRW-BTC", "KRW-ETH"]) as stream:
            i = 0
            async for event in stream:
                print(event)
                i += 1
                if i >= 10:
                    break


# ---------------------------------------------------------------------------
# sync — trade
# ---------------------------------------------------------------------------
def sync_ws_connect_public_trade() -> None:
    client = Upbit()
    with client.ws_stream.trade(["KRW-BTC", "KRW-ETH"]) as stream:
        for i, event in enumerate(stream):
            print(event)
            if i >= 9:
                break


# ---------------------------------------------------------------------------
# async — trade
# ---------------------------------------------------------------------------
async def async_ws_connect_public_trade() -> None:
    async with AsyncUpbit() as client:
        async with client.ws_stream.trade(["KRW-BTC", "KRW-ETH"]) as stream:
            i = 0
            async for event in stream:
                print(event)
                i += 1
                if i >= 10:
                    break


# ---------------------------------------------------------------------------
# sync — orderbook
# ---------------------------------------------------------------------------
def sync_ws_connect_public_orderbook() -> None:
    client = Upbit()
    with client.ws_stream.orderbook(["KRW-BTC", "KRW-ETH"]) as stream:
        for i, event in enumerate(stream):
            print(event)
            if i >= 9:
                break


# ---------------------------------------------------------------------------
# async — orderbook
# ---------------------------------------------------------------------------
async def async_ws_connect_public_orderbook() -> None:
    async with AsyncUpbit() as client:
        async with client.ws_stream.orderbook(["KRW-BTC", "KRW-ETH"]) as stream:
            i = 0
            async for event in stream:
                print(event)
                i += 1
                if i >= 10:
                    break


# ---------------------------------------------------------------------------
# sync — candle.1s
# ---------------------------------------------------------------------------
def sync_ws_connect_public_candle_1s() -> None:
    client = Upbit()
    with client.ws_stream.candle(["KRW-BTC"], interval="1s") as stream:
        for i, event in enumerate(stream):
            print(event)
            if i >= 9:
                break


# ---------------------------------------------------------------------------
# async — candle.1s
# ---------------------------------------------------------------------------
async def async_ws_connect_public_candle_1s() -> None:
    async with AsyncUpbit() as client:
        async with client.ws_stream.candle(["KRW-BTC"], interval="1s") as stream:
            i = 0
            async for event in stream:
                print(event)
                i += 1
                if i >= 10:
                    break


# ---------------------------------------------------------------------------
# sync — candle.1m
# ---------------------------------------------------------------------------
def sync_ws_connect_public_candle_1m() -> None:
    client = Upbit()
    with client.ws_stream.candle(["KRW-BTC"], interval="1m") as stream:
        for i, event in enumerate(stream):
            print(event)
            if i >= 9:
                break


# ---------------------------------------------------------------------------
# async — candle.1m
# ---------------------------------------------------------------------------
async def async_ws_connect_public_candle_1m() -> None:
    async with AsyncUpbit() as client:
        async with client.ws_stream.candle(["KRW-BTC"], interval="1m") as stream:
            i = 0
            async for event in stream:
                print(event)
                i += 1
                if i >= 10:
                    break


# ---------------------------------------------------------------------------
# sync — candle.3m
# ---------------------------------------------------------------------------
def sync_ws_connect_public_candle_3m() -> None:
    client = Upbit()
    with client.ws_stream.candle(["KRW-BTC"], interval="3m") as stream:
        for i, event in enumerate(stream):
            print(event)
            if i >= 9:
                break


# ---------------------------------------------------------------------------
# async — candle.3m
# ---------------------------------------------------------------------------
async def async_ws_connect_public_candle_3m() -> None:
    async with AsyncUpbit() as client:
        async with client.ws_stream.candle(["KRW-BTC"], interval="3m") as stream:
            i = 0
            async for event in stream:
                print(event)
                i += 1
                if i >= 10:
                    break


# ---------------------------------------------------------------------------
# sync — candle.5m
# ---------------------------------------------------------------------------
def sync_ws_connect_public_candle_5m() -> None:
    client = Upbit()
    with client.ws_stream.candle(["KRW-BTC"], interval="5m") as stream:
        for i, event in enumerate(stream):
            print(event)
            if i >= 9:
                break


# ---------------------------------------------------------------------------
# async — candle.5m
# ---------------------------------------------------------------------------
async def async_ws_connect_public_candle_5m() -> None:
    async with AsyncUpbit() as client:
        async with client.ws_stream.candle(["KRW-BTC"], interval="5m") as stream:
            i = 0
            async for event in stream:
                print(event)
                i += 1
                if i >= 10:
                    break


# ---------------------------------------------------------------------------
# sync — candle.10m
# ---------------------------------------------------------------------------
def sync_ws_connect_public_candle_10m() -> None:
    client = Upbit()
    with client.ws_stream.candle(["KRW-BTC"], interval="10m") as stream:
        for i, event in enumerate(stream):
            print(event)
            if i >= 9:
                break


# ---------------------------------------------------------------------------
# async — candle.10m
# ---------------------------------------------------------------------------
async def async_ws_connect_public_candle_10m() -> None:
    async with AsyncUpbit() as client:
        async with client.ws_stream.candle(["KRW-BTC"], interval="10m") as stream:
            i = 0
            async for event in stream:
                print(event)
                i += 1
                if i >= 10:
                    break


# ---------------------------------------------------------------------------
# sync — candle.15m
# ---------------------------------------------------------------------------
def sync_ws_connect_public_candle_15m() -> None:
    client = Upbit()
    with client.ws_stream.candle(["KRW-BTC"], interval="15m") as stream:
        for i, event in enumerate(stream):
            print(event)
            if i >= 9:
                break


# ---------------------------------------------------------------------------
# async — candle.15m
# ---------------------------------------------------------------------------
async def async_ws_connect_public_candle_15m() -> None:
    async with AsyncUpbit() as client:
        async with client.ws_stream.candle(["KRW-BTC"], interval="15m") as stream:
            i = 0
            async for event in stream:
                print(event)
                i += 1
                if i >= 10:
                    break


# ---------------------------------------------------------------------------
# sync — candle.30m
# ---------------------------------------------------------------------------
def sync_ws_connect_public_candle_30m() -> None:
    client = Upbit()
    with client.ws_stream.candle(["KRW-BTC"], interval="30m") as stream:
        for i, event in enumerate(stream):
            print(event)
            if i >= 9:
                break


# ---------------------------------------------------------------------------
# async — candle.30m
# ---------------------------------------------------------------------------
async def async_ws_connect_public_candle_30m() -> None:
    async with AsyncUpbit() as client:
        async with client.ws_stream.candle(["KRW-BTC"], interval="30m") as stream:
            i = 0
            async for event in stream:
                print(event)
                i += 1
                if i >= 10:
                    break


# ---------------------------------------------------------------------------
# sync — candle.60m
# ---------------------------------------------------------------------------
def sync_ws_connect_public_candle_60m() -> None:
    client = Upbit()
    with client.ws_stream.candle(["KRW-BTC"], interval="60m") as stream:
        for i, event in enumerate(stream):
            print(event)
            if i >= 9:
                break


# ---------------------------------------------------------------------------
# async — candle.60m
# ---------------------------------------------------------------------------
async def async_ws_connect_public_candle_60m() -> None:
    async with AsyncUpbit() as client:
        async with client.ws_stream.candle(["KRW-BTC"], interval="60m") as stream:
            i = 0
            async for event in stream:
                print(event)
                i += 1
                if i >= 10:
                    break


# ---------------------------------------------------------------------------
# sync — candle.240m
# ---------------------------------------------------------------------------
def sync_ws_connect_public_candle_240m() -> None:
    client = Upbit()
    with client.ws_stream.candle(["KRW-BTC"], interval="240m") as stream:
        for i, event in enumerate(stream):
            print(event)
            if i >= 9:
                break


# ---------------------------------------------------------------------------
# async — candle.240m
# ---------------------------------------------------------------------------
async def async_ws_connect_public_candle_240m() -> None:
    async with AsyncUpbit() as client:
        async with client.ws_stream.candle(["KRW-BTC"], interval="240m") as stream:
            i = 0
            async for event in stream:
                print(event)
                i += 1
                if i >= 10:
                    break


# ---------------------------------------------------------------------------
# sync — multi-type
# ---------------------------------------------------------------------------
def sync_ws_connect_public() -> None:
    client = Upbit()

    with client.ws_stream.subscribe(
        ticker=["KRW-BTC", "KRW-ETH"],
        trade=["KRW-BTC", "KRW-ETH"],
        orderbook=["KRW-BTC", "KRW-ETH"],
        candle={"1s": ["KRW-BTC"]},
    ) as stream:
        for i, event in enumerate(stream):
            print(event)
            if i >= 9:
                break


# ---------------------------------------------------------------------------
# async — multi-type
# ---------------------------------------------------------------------------
async def async_ws_connect_public() -> None:
    async with AsyncUpbit() as client:
        async with client.ws_stream.subscribe(
            ticker=["KRW-BTC", "KRW-ETH"],
            trade=["KRW-BTC", "KRW-ETH"],
            orderbook=["KRW-BTC", "KRW-ETH"],
            candle={"1s": ["KRW-BTC"]},
        ) as stream:
            i = 0
            async for event in stream:
                print(event)
                i += 1
                if i >= 10:
                    break


if __name__ == "__main__":
    print("--- sync ticker ---")
    sync_ws_connect_public_ticker()
    print("--- sync trade ---")
    sync_ws_connect_public_trade()
    print("--- sync orderbook ---")
    sync_ws_connect_public_orderbook()
    print("--- sync candle.1s ---")
    sync_ws_connect_public_candle_1s()
    print("--- sync candle.1m ---")
    sync_ws_connect_public_candle_1m()
    print("--- sync candle.3m ---")
    sync_ws_connect_public_candle_3m()
    print("--- sync candle.5m ---")
    sync_ws_connect_public_candle_5m()
    print("--- sync candle.10m ---")
    sync_ws_connect_public_candle_10m()
    print("--- sync candle.15m ---")
    sync_ws_connect_public_candle_15m()
    print("--- sync candle.30m ---")
    sync_ws_connect_public_candle_30m()
    print("--- sync candle.60m ---")
    sync_ws_connect_public_candle_60m()
    print("--- sync candle.240m ---")
    sync_ws_connect_public_candle_240m()
    print("--- sync multi-type ---")
    sync_ws_connect_public()
    print("--- async ticker ---")
    asyncio.run(async_ws_connect_public_ticker())
    print("--- async trade ---")
    asyncio.run(async_ws_connect_public_trade())
    print("--- async orderbook ---")
    asyncio.run(async_ws_connect_public_orderbook())
    print("--- async candle.1s ---")
    asyncio.run(async_ws_connect_public_candle_1s())
    print("--- async candle.1m ---")
    asyncio.run(async_ws_connect_public_candle_1m())
    print("--- async candle.3m ---")
    asyncio.run(async_ws_connect_public_candle_3m())
    print("--- async candle.5m ---")
    asyncio.run(async_ws_connect_public_candle_5m())
    print("--- async candle.10m ---")
    asyncio.run(async_ws_connect_public_candle_10m())
    print("--- async candle.15m ---")
    asyncio.run(async_ws_connect_public_candle_15m())
    print("--- async candle.30m ---")
    asyncio.run(async_ws_connect_public_candle_30m())
    print("--- async candle.60m ---")
    asyncio.run(async_ws_connect_public_candle_60m())
    print("--- async candle.240m ---")
    asyncio.run(async_ws_connect_public_candle_240m())
    print("--- async multi-type ---")
    asyncio.run(async_ws_connect_public())
