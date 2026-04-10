# Auto-generated example — do not edit manually.
# Create Order (POST /v1/orders)
from __future__ import annotations

import asyncio
import os

from upbit import Upbit, AsyncUpbit


# ---------------------------------------------------------------------------
# sync
# ---------------------------------------------------------------------------
def sync_new_order() -> None:
    client = Upbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    )
    result = client.orders.create(
        market="KRW-BTC",
        side="bid",
        volume="1",
        price="14000000",
        ord_type="limit",
    )
    print(result)


# ---------------------------------------------------------------------------
# async
# ---------------------------------------------------------------------------
async def async_new_order() -> None:
    async with AsyncUpbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    ) as client:
        result = await client.orders.create(
            market="KRW-BTC",
            side="bid",
            volume="1",
            price="14000000",
            ord_type="limit",
        )
        print(result)


# ---------------------------------------------------------------------------
# sync — market_sell
# ---------------------------------------------------------------------------
def sync_new_order_market_sell() -> None:
    client = Upbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    )
    result = client.orders.create(
        market="KRW-BTC",
        side="ask",
        volume="0.001",
        ord_type="market",
    )
    print(result)


# ---------------------------------------------------------------------------
# async — market_sell
# ---------------------------------------------------------------------------
async def async_new_order_market_sell() -> None:
    async with AsyncUpbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    ) as client:
        result = await client.orders.create(
            market="KRW-BTC",
            side="ask",
            volume="0.001",
            ord_type="market",
        )
        print(result)


# ---------------------------------------------------------------------------
# sync — market_buy
# ---------------------------------------------------------------------------
def sync_new_order_market_buy() -> None:
    client = Upbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    )
    result = client.orders.create(
        market="KRW-BTC",
        side="bid",
        price="10000",
        ord_type="price",
    )
    print(result)


# ---------------------------------------------------------------------------
# async — market_buy
# ---------------------------------------------------------------------------
async def async_new_order_market_buy() -> None:
    async with AsyncUpbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    ) as client:
        result = await client.orders.create(
            market="KRW-BTC",
            side="bid",
            price="10000",
            ord_type="price",
        )
        print(result)


# ---------------------------------------------------------------------------
# sync — best_buy
# ---------------------------------------------------------------------------
def sync_new_order_best_buy() -> None:
    client = Upbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    )
    result = client.orders.create(
        market="KRW-BTC",
        side="bid",
        price="10000",
        ord_type="best",
        time_in_force="ioc",
    )
    print(result)


# ---------------------------------------------------------------------------
# async — best_buy
# ---------------------------------------------------------------------------
async def async_new_order_best_buy() -> None:
    async with AsyncUpbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    ) as client:
        result = await client.orders.create(
            market="KRW-BTC",
            side="bid",
            price="10000",
            ord_type="best",
            time_in_force="ioc",
        )
        print(result)


# ---------------------------------------------------------------------------
# sync — best_sell
# ---------------------------------------------------------------------------
def sync_new_order_best_sell() -> None:
    client = Upbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    )
    result = client.orders.create(
        market="KRW-BTC",
        side="ask",
        volume="0.001",
        ord_type="best",
        time_in_force="ioc",
    )
    print(result)


# ---------------------------------------------------------------------------
# async — best_sell
# ---------------------------------------------------------------------------
async def async_new_order_best_sell() -> None:
    async with AsyncUpbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    ) as client:
        result = await client.orders.create(
            market="KRW-BTC",
            side="ask",
            volume="0.001",
            ord_type="best",
            time_in_force="ioc",
        )
        print(result)


# ---------------------------------------------------------------------------
# sync — limit_ioc
# ---------------------------------------------------------------------------
def sync_new_order_limit_ioc() -> None:
    client = Upbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    )
    result = client.orders.create(
        market="KRW-BTC",
        side="bid",
        volume="0.001",
        price="10000000",
        ord_type="limit",
        time_in_force="ioc",
    )
    print(result)


# ---------------------------------------------------------------------------
# async — limit_ioc
# ---------------------------------------------------------------------------
async def async_new_order_limit_ioc() -> None:
    async with AsyncUpbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    ) as client:
        result = await client.orders.create(
            market="KRW-BTC",
            side="bid",
            volume="0.001",
            price="10000000",
            ord_type="limit",
            time_in_force="ioc",
        )
        print(result)


# ---------------------------------------------------------------------------
# sync — limit_smp_reduce
# ---------------------------------------------------------------------------
def sync_new_order_limit_smp_reduce() -> None:
    client = Upbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    )
    result = client.orders.create(
        market="KRW-BTC",
        side="bid",
        volume="0.001",
        price="10000000",
        ord_type="limit",
        smp_type="reduce",
    )
    print(result)


# ---------------------------------------------------------------------------
# async — limit_smp_reduce
# ---------------------------------------------------------------------------
async def async_new_order_limit_smp_reduce() -> None:
    async with AsyncUpbit(
        access_key=os.environ.get("UPBIT_ACCESS_KEY"),
        secret_key=os.environ.get("UPBIT_SECRET_KEY"),
    ) as client:
        result = await client.orders.create(
            market="KRW-BTC",
            side="bid",
            volume="0.001",
            price="10000000",
            ord_type="limit",
            smp_type="reduce",
        )
        print(result)


if __name__ == "__main__":
    print("--- sync ---")
    sync_new_order()
    sync_new_order_market_sell()
    sync_new_order_market_buy()
    sync_new_order_best_buy()
    sync_new_order_best_sell()
    sync_new_order_limit_ioc()
    sync_new_order_limit_smp_reduce()
    print("--- async ---")
    asyncio.run(async_new_order())
    asyncio.run(async_new_order_market_sell())
    asyncio.run(async_new_order_market_buy())
    asyncio.run(async_new_order_best_buy())
    asyncio.run(async_new_order_best_sell())
    asyncio.run(async_new_order_limit_ioc())
    asyncio.run(async_new_order_limit_smp_reduce())
