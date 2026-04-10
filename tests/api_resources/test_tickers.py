
from __future__ import annotations

import os
from typing import Any, cast

import pytest

from upbit import Upbit, AsyncUpbit
from tests.utils import assert_matches_type
from upbit.types import (
    TickerListByTradingPairsResponse,
    TickerListByQuoteCurrenciesResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestTickers:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_by_quote_currencies(self, client: Upbit) -> None:
        ticker = client.tickers.list_by_quote_currencies(
            quote_currencies="KRW,BTC,USDT",
        )
        assert_matches_type(TickerListByQuoteCurrenciesResponse, ticker, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list_by_quote_currencies(self, client: Upbit) -> None:
        response = client.tickers.with_raw_response.list_by_quote_currencies(
            quote_currencies="KRW,BTC,USDT",
        )

        assert response.is_closed is True
        ticker = response.parse()
        assert_matches_type(TickerListByQuoteCurrenciesResponse, ticker, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list_by_quote_currencies(self, client: Upbit) -> None:
        with client.tickers.with_streaming_response.list_by_quote_currencies(
            quote_currencies="KRW,BTC,USDT",
        ) as response:
            assert not response.is_closed

            ticker = response.parse()
            assert_matches_type(TickerListByQuoteCurrenciesResponse, ticker, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_by_trading_pairs(self, client: Upbit) -> None:
        ticker = client.tickers.list_by_trading_pairs(
            markets="KRW-BTC,KRW-ETH",
        )
        assert_matches_type(TickerListByTradingPairsResponse, ticker, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list_by_trading_pairs(self, client: Upbit) -> None:
        response = client.tickers.with_raw_response.list_by_trading_pairs(
            markets="KRW-BTC,KRW-ETH",
        )

        assert response.is_closed is True
        ticker = response.parse()
        assert_matches_type(TickerListByTradingPairsResponse, ticker, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list_by_trading_pairs(self, client: Upbit) -> None:
        with client.tickers.with_streaming_response.list_by_trading_pairs(
            markets="KRW-BTC,KRW-ETH",
        ) as response:
            assert not response.is_closed

            ticker = response.parse()
            assert_matches_type(TickerListByTradingPairsResponse, ticker, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncTickers:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_by_quote_currencies(self, async_client: AsyncUpbit) -> None:
        ticker = await async_client.tickers.list_by_quote_currencies(
            quote_currencies="KRW,BTC,USDT",
        )
        assert_matches_type(TickerListByQuoteCurrenciesResponse, ticker, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list_by_quote_currencies(self, async_client: AsyncUpbit) -> None:
        response = await async_client.tickers.with_raw_response.list_by_quote_currencies(
            quote_currencies="KRW,BTC,USDT",
        )

        assert response.is_closed is True
        ticker = await response.parse()
        assert_matches_type(TickerListByQuoteCurrenciesResponse, ticker, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list_by_quote_currencies(self, async_client: AsyncUpbit) -> None:
        async with async_client.tickers.with_streaming_response.list_by_quote_currencies(
            quote_currencies="KRW,BTC,USDT",
        ) as response:
            assert not response.is_closed

            ticker = await response.parse()
            assert_matches_type(TickerListByQuoteCurrenciesResponse, ticker, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_by_trading_pairs(self, async_client: AsyncUpbit) -> None:
        ticker = await async_client.tickers.list_by_trading_pairs(
            markets="KRW-BTC,KRW-ETH",
        )
        assert_matches_type(TickerListByTradingPairsResponse, ticker, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list_by_trading_pairs(self, async_client: AsyncUpbit) -> None:
        response = await async_client.tickers.with_raw_response.list_by_trading_pairs(
            markets="KRW-BTC,KRW-ETH",
        )

        assert response.is_closed is True
        ticker = await response.parse()
        assert_matches_type(TickerListByTradingPairsResponse, ticker, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list_by_trading_pairs(self, async_client: AsyncUpbit) -> None:
        async with async_client.tickers.with_streaming_response.list_by_trading_pairs(
            markets="KRW-BTC,KRW-ETH",
        ) as response:
            assert not response.is_closed

            ticker = await response.parse()
            assert_matches_type(TickerListByTradingPairsResponse, ticker, path=["response"])

        assert cast(Any, response.is_closed) is True
