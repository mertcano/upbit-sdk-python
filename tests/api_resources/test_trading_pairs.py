
from __future__ import annotations

import os
from typing import Any, cast

import pytest

from upbit import Upbit, AsyncUpbit
from tests.utils import assert_matches_type
from upbit.types import TradingPairListResponse

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestTradingPairs:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Upbit) -> None:
        trading_pair = client.trading_pairs.list()
        assert_matches_type(TradingPairListResponse, trading_pair, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: Upbit) -> None:
        trading_pair = client.trading_pairs.list(
            is_details=True,
        )
        assert_matches_type(TradingPairListResponse, trading_pair, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Upbit) -> None:
        response = client.trading_pairs.with_raw_response.list()

        assert response.is_closed is True
        trading_pair = response.parse()
        assert_matches_type(TradingPairListResponse, trading_pair, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Upbit) -> None:
        with client.trading_pairs.with_streaming_response.list() as response:
            assert not response.is_closed

            trading_pair = response.parse()
            assert_matches_type(TradingPairListResponse, trading_pair, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncTradingPairs:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncUpbit) -> None:
        trading_pair = await async_client.trading_pairs.list()
        assert_matches_type(TradingPairListResponse, trading_pair, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncUpbit) -> None:
        trading_pair = await async_client.trading_pairs.list(
            is_details=True,
        )
        assert_matches_type(TradingPairListResponse, trading_pair, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncUpbit) -> None:
        response = await async_client.trading_pairs.with_raw_response.list()

        assert response.is_closed is True
        trading_pair = await response.parse()
        assert_matches_type(TradingPairListResponse, trading_pair, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncUpbit) -> None:
        async with async_client.trading_pairs.with_streaming_response.list() as response:
            assert not response.is_closed

            trading_pair = await response.parse()
            assert_matches_type(TradingPairListResponse, trading_pair, path=["response"])

        assert cast(Any, response.is_closed) is True
