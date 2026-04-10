
from __future__ import annotations

import os
from typing import Any, cast

import pytest

from upbit import Upbit, AsyncUpbit
from tests.utils import assert_matches_type
from upbit.types import TradeListResponse

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestTrades:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Upbit) -> None:
        trade = client.trades.list(
            market="KRW-BTC",
        )
        assert_matches_type(TradeListResponse, trade, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: Upbit) -> None:
        trade = client.trades.list(
            market="KRW-BTC",
            count=500,
            cursor="cursor",
            days_ago=1,
            to="134501",
        )
        assert_matches_type(TradeListResponse, trade, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Upbit) -> None:
        response = client.trades.with_raw_response.list(
            market="KRW-BTC",
        )

        assert response.is_closed is True
        trade = response.parse()
        assert_matches_type(TradeListResponse, trade, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Upbit) -> None:
        with client.trades.with_streaming_response.list(
            market="KRW-BTC",
        ) as response:
            assert not response.is_closed

            trade = response.parse()
            assert_matches_type(TradeListResponse, trade, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncTrades:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncUpbit) -> None:
        trade = await async_client.trades.list(
            market="KRW-BTC",
        )
        assert_matches_type(TradeListResponse, trade, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncUpbit) -> None:
        trade = await async_client.trades.list(
            market="KRW-BTC",
            count=500,
            cursor="cursor",
            days_ago=1,
            to="134501",
        )
        assert_matches_type(TradeListResponse, trade, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncUpbit) -> None:
        response = await async_client.trades.with_raw_response.list(
            market="KRW-BTC",
        )

        assert response.is_closed is True
        trade = await response.parse()
        assert_matches_type(TradeListResponse, trade, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncUpbit) -> None:
        async with async_client.trades.with_streaming_response.list(
            market="KRW-BTC",
        ) as response:
            assert not response.is_closed

            trade = await response.parse()
            assert_matches_type(TradeListResponse, trade, path=["response"])

        assert cast(Any, response.is_closed) is True
