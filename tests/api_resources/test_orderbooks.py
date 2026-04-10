
from __future__ import annotations

import os
from typing import Any, cast

import pytest

from upbit import Upbit, AsyncUpbit
from tests.utils import assert_matches_type
from upbit.types import (
    OrderbookListResponse,
    OrderbookListInstrumentsResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestOrderbooks:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Upbit) -> None:
        orderbook = client.orderbooks.list(
            markets="KRW-BTC,KRW-ETH",
        )
        assert_matches_type(OrderbookListResponse, orderbook, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: Upbit) -> None:
        orderbook = client.orderbooks.list(
            markets="KRW-BTC,KRW-ETH",
            count=10,
            level="1",
        )
        assert_matches_type(OrderbookListResponse, orderbook, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Upbit) -> None:
        response = client.orderbooks.with_raw_response.list(
            markets="KRW-BTC,KRW-ETH",
        )

        assert response.is_closed is True
        orderbook = response.parse()
        assert_matches_type(OrderbookListResponse, orderbook, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Upbit) -> None:
        with client.orderbooks.with_streaming_response.list(
            markets="KRW-BTC,KRW-ETH",
        ) as response:
            assert not response.is_closed

            orderbook = response.parse()
            assert_matches_type(OrderbookListResponse, orderbook, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_instruments(self, client: Upbit) -> None:
        orderbook = client.orderbooks.list_instruments(
            markets="KRW-BTC,KRW-ETH",
        )
        assert_matches_type(OrderbookListInstrumentsResponse, orderbook, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list_instruments(self, client: Upbit) -> None:
        response = client.orderbooks.with_raw_response.list_instruments(
            markets="KRW-BTC,KRW-ETH",
        )

        assert response.is_closed is True
        orderbook = response.parse()
        assert_matches_type(OrderbookListInstrumentsResponse, orderbook, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list_instruments(self, client: Upbit) -> None:
        with client.orderbooks.with_streaming_response.list_instruments(
            markets="KRW-BTC,KRW-ETH",
        ) as response:
            assert not response.is_closed

            orderbook = response.parse()
            assert_matches_type(OrderbookListInstrumentsResponse, orderbook, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncOrderbooks:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncUpbit) -> None:
        orderbook = await async_client.orderbooks.list(
            markets="KRW-BTC,KRW-ETH",
        )
        assert_matches_type(OrderbookListResponse, orderbook, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncUpbit) -> None:
        orderbook = await async_client.orderbooks.list(
            markets="KRW-BTC,KRW-ETH",
            count=10,
            level="1",
        )
        assert_matches_type(OrderbookListResponse, orderbook, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncUpbit) -> None:
        response = await async_client.orderbooks.with_raw_response.list(
            markets="KRW-BTC,KRW-ETH",
        )

        assert response.is_closed is True
        orderbook = await response.parse()
        assert_matches_type(OrderbookListResponse, orderbook, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncUpbit) -> None:
        async with async_client.orderbooks.with_streaming_response.list(
            markets="KRW-BTC,KRW-ETH",
        ) as response:
            assert not response.is_closed

            orderbook = await response.parse()
            assert_matches_type(OrderbookListResponse, orderbook, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_instruments(self, async_client: AsyncUpbit) -> None:
        orderbook = await async_client.orderbooks.list_instruments(
            markets="KRW-BTC,KRW-ETH",
        )
        assert_matches_type(OrderbookListInstrumentsResponse, orderbook, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list_instruments(self, async_client: AsyncUpbit) -> None:
        response = await async_client.orderbooks.with_raw_response.list_instruments(
            markets="KRW-BTC,KRW-ETH",
        )

        assert response.is_closed is True
        orderbook = await response.parse()
        assert_matches_type(OrderbookListInstrumentsResponse, orderbook, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list_instruments(self, async_client: AsyncUpbit) -> None:
        async with async_client.orderbooks.with_streaming_response.list_instruments(
            markets="KRW-BTC,KRW-ETH",
        ) as response:
            assert not response.is_closed

            orderbook = await response.parse()
            assert_matches_type(OrderbookListInstrumentsResponse, orderbook, path=["response"])

        assert cast(Any, response.is_closed) is True
