
from __future__ import annotations

import os
from typing import Any, cast

import pytest

from upbit import Upbit, AsyncUpbit
from tests.utils import assert_matches_type
from upbit.types import (
    CandleListDaysResponse,
    CandleListWeeksResponse,
    CandleListYearsResponse,
    CandleListMonthsResponse,
    CandleListMinutesResponse,
    CandleListSecondsResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestCandles:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_days(self, client: Upbit) -> None:
        candle = client.candles.list_days(
            market="KRW-BTC",
        )
        assert_matches_type(CandleListDaysResponse, candle, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_days_with_all_params(self, client: Upbit) -> None:
        candle = client.candles.list_days(
            market="KRW-BTC",
            converting_price_unit="KRW",
            count=200,
            to="2024-01-01T00:00:00",
        )
        assert_matches_type(CandleListDaysResponse, candle, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list_days(self, client: Upbit) -> None:
        response = client.candles.with_raw_response.list_days(
            market="KRW-BTC",
        )

        assert response.is_closed is True
        candle = response.parse()
        assert_matches_type(CandleListDaysResponse, candle, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list_days(self, client: Upbit) -> None:
        with client.candles.with_streaming_response.list_days(
            market="KRW-BTC",
        ) as response:
            assert not response.is_closed

            candle = response.parse()
            assert_matches_type(CandleListDaysResponse, candle, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_minutes(self, client: Upbit) -> None:
        candle = client.candles.list_minutes(
            unit=15,
            market="KRW-BTC",
        )
        assert_matches_type(CandleListMinutesResponse, candle, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_minutes_with_all_params(self, client: Upbit) -> None:
        candle = client.candles.list_minutes(
            unit=15,
            market="KRW-BTC",
            count=200,
            to="2024-01-01T00:00:00",
        )
        assert_matches_type(CandleListMinutesResponse, candle, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list_minutes(self, client: Upbit) -> None:
        response = client.candles.with_raw_response.list_minutes(
            unit=15,
            market="KRW-BTC",
        )

        assert response.is_closed is True
        candle = response.parse()
        assert_matches_type(CandleListMinutesResponse, candle, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list_minutes(self, client: Upbit) -> None:
        with client.candles.with_streaming_response.list_minutes(
            unit=15,
            market="KRW-BTC",
        ) as response:
            assert not response.is_closed

            candle = response.parse()
            assert_matches_type(CandleListMinutesResponse, candle, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_months(self, client: Upbit) -> None:
        candle = client.candles.list_months(
            market="KRW-BTC",
        )
        assert_matches_type(CandleListMonthsResponse, candle, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_months_with_all_params(self, client: Upbit) -> None:
        candle = client.candles.list_months(
            market="KRW-BTC",
            count=200,
            to="2024-01-01T00:00:00",
        )
        assert_matches_type(CandleListMonthsResponse, candle, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list_months(self, client: Upbit) -> None:
        response = client.candles.with_raw_response.list_months(
            market="KRW-BTC",
        )

        assert response.is_closed is True
        candle = response.parse()
        assert_matches_type(CandleListMonthsResponse, candle, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list_months(self, client: Upbit) -> None:
        with client.candles.with_streaming_response.list_months(
            market="KRW-BTC",
        ) as response:
            assert not response.is_closed

            candle = response.parse()
            assert_matches_type(CandleListMonthsResponse, candle, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_seconds(self, client: Upbit) -> None:
        candle = client.candles.list_seconds(
            market="KRW-BTC",
        )
        assert_matches_type(CandleListSecondsResponse, candle, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_seconds_with_all_params(self, client: Upbit) -> None:
        candle = client.candles.list_seconds(
            market="KRW-BTC",
            count=200,
            to="2024-01-01T00:00:00",
        )
        assert_matches_type(CandleListSecondsResponse, candle, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list_seconds(self, client: Upbit) -> None:
        response = client.candles.with_raw_response.list_seconds(
            market="KRW-BTC",
        )

        assert response.is_closed is True
        candle = response.parse()
        assert_matches_type(CandleListSecondsResponse, candle, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list_seconds(self, client: Upbit) -> None:
        with client.candles.with_streaming_response.list_seconds(
            market="KRW-BTC",
        ) as response:
            assert not response.is_closed

            candle = response.parse()
            assert_matches_type(CandleListSecondsResponse, candle, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_weeks(self, client: Upbit) -> None:
        candle = client.candles.list_weeks(
            market="KRW-BTC",
        )
        assert_matches_type(CandleListWeeksResponse, candle, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_weeks_with_all_params(self, client: Upbit) -> None:
        candle = client.candles.list_weeks(
            market="KRW-BTC",
            count=200,
            to="2024-01-01T00:00:00",
        )
        assert_matches_type(CandleListWeeksResponse, candle, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list_weeks(self, client: Upbit) -> None:
        response = client.candles.with_raw_response.list_weeks(
            market="KRW-BTC",
        )

        assert response.is_closed is True
        candle = response.parse()
        assert_matches_type(CandleListWeeksResponse, candle, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list_weeks(self, client: Upbit) -> None:
        with client.candles.with_streaming_response.list_weeks(
            market="KRW-BTC",
        ) as response:
            assert not response.is_closed

            candle = response.parse()
            assert_matches_type(CandleListWeeksResponse, candle, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_years(self, client: Upbit) -> None:
        candle = client.candles.list_years(
            market="KRW-BTC",
        )
        assert_matches_type(CandleListYearsResponse, candle, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_years_with_all_params(self, client: Upbit) -> None:
        candle = client.candles.list_years(
            market="KRW-BTC",
            count=200,
            to="2024-01-01T00:00:00",
        )
        assert_matches_type(CandleListYearsResponse, candle, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list_years(self, client: Upbit) -> None:
        response = client.candles.with_raw_response.list_years(
            market="KRW-BTC",
        )

        assert response.is_closed is True
        candle = response.parse()
        assert_matches_type(CandleListYearsResponse, candle, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list_years(self, client: Upbit) -> None:
        with client.candles.with_streaming_response.list_years(
            market="KRW-BTC",
        ) as response:
            assert not response.is_closed

            candle = response.parse()
            assert_matches_type(CandleListYearsResponse, candle, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncCandles:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_days(self, async_client: AsyncUpbit) -> None:
        candle = await async_client.candles.list_days(
            market="KRW-BTC",
        )
        assert_matches_type(CandleListDaysResponse, candle, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_days_with_all_params(self, async_client: AsyncUpbit) -> None:
        candle = await async_client.candles.list_days(
            market="KRW-BTC",
            converting_price_unit="KRW",
            count=200,
            to="2024-01-01T00:00:00",
        )
        assert_matches_type(CandleListDaysResponse, candle, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list_days(self, async_client: AsyncUpbit) -> None:
        response = await async_client.candles.with_raw_response.list_days(
            market="KRW-BTC",
        )

        assert response.is_closed is True
        candle = await response.parse()
        assert_matches_type(CandleListDaysResponse, candle, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list_days(self, async_client: AsyncUpbit) -> None:
        async with async_client.candles.with_streaming_response.list_days(
            market="KRW-BTC",
        ) as response:
            assert not response.is_closed

            candle = await response.parse()
            assert_matches_type(CandleListDaysResponse, candle, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_minutes(self, async_client: AsyncUpbit) -> None:
        candle = await async_client.candles.list_minutes(
            unit=15,
            market="KRW-BTC",
        )
        assert_matches_type(CandleListMinutesResponse, candle, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_minutes_with_all_params(self, async_client: AsyncUpbit) -> None:
        candle = await async_client.candles.list_minutes(
            unit=15,
            market="KRW-BTC",
            count=200,
            to="2024-01-01T00:00:00",
        )
        assert_matches_type(CandleListMinutesResponse, candle, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list_minutes(self, async_client: AsyncUpbit) -> None:
        response = await async_client.candles.with_raw_response.list_minutes(
            unit=15,
            market="KRW-BTC",
        )

        assert response.is_closed is True
        candle = await response.parse()
        assert_matches_type(CandleListMinutesResponse, candle, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list_minutes(self, async_client: AsyncUpbit) -> None:
        async with async_client.candles.with_streaming_response.list_minutes(
            unit=15,
            market="KRW-BTC",
        ) as response:
            assert not response.is_closed

            candle = await response.parse()
            assert_matches_type(CandleListMinutesResponse, candle, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_months(self, async_client: AsyncUpbit) -> None:
        candle = await async_client.candles.list_months(
            market="KRW-BTC",
        )
        assert_matches_type(CandleListMonthsResponse, candle, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_months_with_all_params(self, async_client: AsyncUpbit) -> None:
        candle = await async_client.candles.list_months(
            market="KRW-BTC",
            count=200,
            to="2024-01-01T00:00:00",
        )
        assert_matches_type(CandleListMonthsResponse, candle, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list_months(self, async_client: AsyncUpbit) -> None:
        response = await async_client.candles.with_raw_response.list_months(
            market="KRW-BTC",
        )

        assert response.is_closed is True
        candle = await response.parse()
        assert_matches_type(CandleListMonthsResponse, candle, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list_months(self, async_client: AsyncUpbit) -> None:
        async with async_client.candles.with_streaming_response.list_months(
            market="KRW-BTC",
        ) as response:
            assert not response.is_closed

            candle = await response.parse()
            assert_matches_type(CandleListMonthsResponse, candle, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_seconds(self, async_client: AsyncUpbit) -> None:
        candle = await async_client.candles.list_seconds(
            market="KRW-BTC",
        )
        assert_matches_type(CandleListSecondsResponse, candle, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_seconds_with_all_params(self, async_client: AsyncUpbit) -> None:
        candle = await async_client.candles.list_seconds(
            market="KRW-BTC",
            count=200,
            to="2024-01-01T00:00:00",
        )
        assert_matches_type(CandleListSecondsResponse, candle, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list_seconds(self, async_client: AsyncUpbit) -> None:
        response = await async_client.candles.with_raw_response.list_seconds(
            market="KRW-BTC",
        )

        assert response.is_closed is True
        candle = await response.parse()
        assert_matches_type(CandleListSecondsResponse, candle, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list_seconds(self, async_client: AsyncUpbit) -> None:
        async with async_client.candles.with_streaming_response.list_seconds(
            market="KRW-BTC",
        ) as response:
            assert not response.is_closed

            candle = await response.parse()
            assert_matches_type(CandleListSecondsResponse, candle, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_weeks(self, async_client: AsyncUpbit) -> None:
        candle = await async_client.candles.list_weeks(
            market="KRW-BTC",
        )
        assert_matches_type(CandleListWeeksResponse, candle, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_weeks_with_all_params(self, async_client: AsyncUpbit) -> None:
        candle = await async_client.candles.list_weeks(
            market="KRW-BTC",
            count=200,
            to="2024-01-01T00:00:00",
        )
        assert_matches_type(CandleListWeeksResponse, candle, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list_weeks(self, async_client: AsyncUpbit) -> None:
        response = await async_client.candles.with_raw_response.list_weeks(
            market="KRW-BTC",
        )

        assert response.is_closed is True
        candle = await response.parse()
        assert_matches_type(CandleListWeeksResponse, candle, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list_weeks(self, async_client: AsyncUpbit) -> None:
        async with async_client.candles.with_streaming_response.list_weeks(
            market="KRW-BTC",
        ) as response:
            assert not response.is_closed

            candle = await response.parse()
            assert_matches_type(CandleListWeeksResponse, candle, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_years(self, async_client: AsyncUpbit) -> None:
        candle = await async_client.candles.list_years(
            market="KRW-BTC",
        )
        assert_matches_type(CandleListYearsResponse, candle, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_years_with_all_params(self, async_client: AsyncUpbit) -> None:
        candle = await async_client.candles.list_years(
            market="KRW-BTC",
            count=200,
            to="2024-01-01T00:00:00",
        )
        assert_matches_type(CandleListYearsResponse, candle, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list_years(self, async_client: AsyncUpbit) -> None:
        response = await async_client.candles.with_raw_response.list_years(
            market="KRW-BTC",
        )

        assert response.is_closed is True
        candle = await response.parse()
        assert_matches_type(CandleListYearsResponse, candle, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list_years(self, async_client: AsyncUpbit) -> None:
        async with async_client.candles.with_streaming_response.list_years(
            market="KRW-BTC",
        ) as response:
            assert not response.is_closed

            candle = await response.parse()
            assert_matches_type(CandleListYearsResponse, candle, path=["response"])

        assert cast(Any, response.is_closed) is True
