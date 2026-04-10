
from __future__ import annotations

from typing_extensions import Literal

import httpx

from ..types import (
    candle_list_days_params,
    candle_list_weeks_params,
    candle_list_years_params,
    candle_list_months_params,
    candle_list_minutes_params,
    candle_list_seconds_params,
)
from .._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from .._utils import path_template, maybe_transform, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from .._base_client import make_request_options
from ..types.candle_list_days_response import CandleListDaysResponse
from ..types.candle_list_weeks_response import CandleListWeeksResponse
from ..types.candle_list_years_response import CandleListYearsResponse
from ..types.candle_list_months_response import CandleListMonthsResponse
from ..types.candle_list_minutes_response import CandleListMinutesResponse
from ..types.candle_list_seconds_response import CandleListSecondsResponse

__all__ = ["CandlesResource", "AsyncCandlesResource"]


class CandlesResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> CandlesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/upbit-official/upbit-sdk-python#accessing-raw-response-data-eg-headers
        """
        return CandlesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> CandlesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/upbit-official/upbit-sdk-python#with_streaming_response
        """
        return CandlesResourceWithStreamingResponse(self)

    def list_days(
        self,
        *,
        market: str,
        converting_price_unit: str | Omit = omit,
        count: int | Omit = omit,
        to: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CandleListDaysResponse:
        """
        List Day Candles

        GET /v1/candles/days

        - docs(kr): https://docs.upbit.com/kr/reference/list-candles-days
        - docs(global): https://global-docs.upbit.com/reference/list-candles-days

        Args:
          market: Trading pair code to query.

          converting_price_unit: Currency to convert the closing price into. When specified, the response
              includes a "converted_trade_price" field with the closing price converted to the
              given currency.

              [Example] Specifying "KRW" returns the closing price converted to KRW.

          count: Number of candles to retrieve.

              Up to 200 candles are supported. Default: 1.

          to: End time of the query range. Retrieves candles before the specified time. If not
              specified, the most recent candles are returned.

              Accepts ISO 8601 datetime format.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/v1/candles/days",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "market": market,
                        "converting_price_unit": converting_price_unit,
                        "count": count,
                        "to": to,
                    },
                    candle_list_days_params.CandleListDaysParams,
                ),
                security={},
            ),
            cast_to=CandleListDaysResponse,
        )

    def list_minutes(
        self,
        unit: Literal[1, 3, 5, 10, 15, 30, 60, 240],
        *,
        market: str,
        count: int | Omit = omit,
        to: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CandleListMinutesResponse:
        """
        List Minute Candles

        GET /v1/candles/minutes/{unit}

        - docs(kr): https://docs.upbit.com/kr/reference/list-candles-minutes
        - docs(global): https://global-docs.upbit.com/reference/list-candles-minutes

        Args:
          unit: Candle unit in minutes.

              Specify the candle unit to retrieve. Up to 240 minutes (4 hours) is supported.

          market: Trading pair code to query.

          count: Number of candles to retrieve.

              Up to 200 candles are supported. Default: 1.

          to: End time of the query range. Retrieves candles before the specified time. If not
              specified, the most recent candles are returned.

              Accepts ISO 8601 datetime format.

              [Example] 2025-06-24T04:56:53Z 2025-06-24 04:56:53 2025-06-24T13:56:53+08:00

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            path_template("/v1/candles/minutes/{unit}", unit=unit),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "market": market,
                        "count": count,
                        "to": to,
                    },
                    candle_list_minutes_params.CandleListMinutesParams,
                ),
                security={},
            ),
            cast_to=CandleListMinutesResponse,
        )

    def list_months(
        self,
        *,
        market: str,
        count: int | Omit = omit,
        to: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CandleListMonthsResponse:
        """
        List Month Candles

        GET /v1/candles/months

        - docs(kr): https://docs.upbit.com/kr/reference/list-candles-months
        - docs(global): https://global-docs.upbit.com/reference/list-candles-months

        Args:
          market: Trading pair code to query.

          count: Number of candles to retrieve. Up to 200, default: 1.

          to: End time of the query range. If not specified, the most recent candles are
              returned.

              Accepts ISO 8601 datetime format.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/v1/candles/months",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "market": market,
                        "count": count,
                        "to": to,
                    },
                    candle_list_months_params.CandleListMonthsParams,
                ),
                security={},
            ),
            cast_to=CandleListMonthsResponse,
        )

    def list_seconds(
        self,
        *,
        market: str,
        count: int | Omit = omit,
        to: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CandleListSecondsResponse:
        """
        List Second Candles

        GET /v1/candles/seconds

        - docs(kr): https://docs.upbit.com/kr/reference/list-candles-seconds
        - docs(global): https://global-docs.upbit.com/reference/list-candles-seconds

        Args:
          market: Trading pair code to query.

          count: Number of candles to retrieve.

              Up to 200 candles are supported. Default: 1.

          to: End time of the query range. Retrieves candles before the specified time. If not
              specified, the most recent candles are returned.

              Accepts ISO 8601 datetime format. URL encoding is required for spaces and
              special characters.

              [Example] 2025-06-24T04:56:53Z 2025-06-24 04:56:53 2025-06-24T13:56:53+08:00

              Second candles only support data up to 3 months prior. An empty array is
              returned for older times.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/v1/candles/seconds",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "market": market,
                        "count": count,
                        "to": to,
                    },
                    candle_list_seconds_params.CandleListSecondsParams,
                ),
                security={},
            ),
            cast_to=CandleListSecondsResponse,
        )

    def list_weeks(
        self,
        *,
        market: str,
        count: int | Omit = omit,
        to: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CandleListWeeksResponse:
        """
        List Week Candles

        GET /v1/candles/weeks

        - docs(kr): https://docs.upbit.com/kr/reference/list-candles-weeks
        - docs(global): https://global-docs.upbit.com/reference/list-candles-weeks

        Args:
          market: Trading pair code to query.

          count: Number of candles to retrieve. Up to 200, default: 1.

          to: End time of the query range. Retrieves candles before the specified time. If not
              specified, the most recent candles are returned.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/v1/candles/weeks",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "market": market,
                        "count": count,
                        "to": to,
                    },
                    candle_list_weeks_params.CandleListWeeksParams,
                ),
                security={},
            ),
            cast_to=CandleListWeeksResponse,
        )

    def list_years(
        self,
        *,
        market: str,
        count: int | Omit = omit,
        to: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CandleListYearsResponse:
        """
        List Year Candles

        GET /v1/candles/years

        - docs(kr): https://docs.upbit.com/kr/reference/list-candles-years
        - docs(global): https://global-docs.upbit.com/reference/list-candles-years

        Args:
          market: Trading pair code to query.

          count: Number of candles to retrieve. Up to 200, default: 1.

          to: End time of the query range. ISO 8601 format.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/v1/candles/years",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "market": market,
                        "count": count,
                        "to": to,
                    },
                    candle_list_years_params.CandleListYearsParams,
                ),
                security={},
            ),
            cast_to=CandleListYearsResponse,
        )


class AsyncCandlesResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncCandlesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/upbit-official/upbit-sdk-python#accessing-raw-response-data-eg-headers
        """
        return AsyncCandlesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncCandlesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/upbit-official/upbit-sdk-python#with_streaming_response
        """
        return AsyncCandlesResourceWithStreamingResponse(self)

    async def list_days(
        self,
        *,
        market: str,
        converting_price_unit: str | Omit = omit,
        count: int | Omit = omit,
        to: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CandleListDaysResponse:
        """
        List Day Candles

        GET /v1/candles/days

        - docs(kr): https://docs.upbit.com/kr/reference/list-candles-days
        - docs(global): https://global-docs.upbit.com/reference/list-candles-days

        Args:
          market: Trading pair code to query.

          converting_price_unit: Currency to convert the closing price into. When specified, the response
              includes a "converted_trade_price" field with the closing price converted to the
              given currency.

              [Example] Specifying "KRW" returns the closing price converted to KRW.

          count: Number of candles to retrieve.

              Up to 200 candles are supported. Default: 1.

          to: End time of the query range. Retrieves candles before the specified time. If not
              specified, the most recent candles are returned.

              Accepts ISO 8601 datetime format.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/v1/candles/days",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "market": market,
                        "converting_price_unit": converting_price_unit,
                        "count": count,
                        "to": to,
                    },
                    candle_list_days_params.CandleListDaysParams,
                ),
                security={},
            ),
            cast_to=CandleListDaysResponse,
        )

    async def list_minutes(
        self,
        unit: Literal[1, 3, 5, 10, 15, 30, 60, 240],
        *,
        market: str,
        count: int | Omit = omit,
        to: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CandleListMinutesResponse:
        """
        List Minute Candles

        GET /v1/candles/minutes/{unit}

        - docs(kr): https://docs.upbit.com/kr/reference/list-candles-minutes
        - docs(global): https://global-docs.upbit.com/reference/list-candles-minutes

        Args:
          unit: Candle unit in minutes.

              Specify the candle unit to retrieve. Up to 240 minutes (4 hours) is supported.

          market: Trading pair code to query.

          count: Number of candles to retrieve.

              Up to 200 candles are supported. Default: 1.

          to: End time of the query range. Retrieves candles before the specified time. If not
              specified, the most recent candles are returned.

              Accepts ISO 8601 datetime format.

              [Example] 2025-06-24T04:56:53Z 2025-06-24 04:56:53 2025-06-24T13:56:53+08:00

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            path_template("/v1/candles/minutes/{unit}", unit=unit),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "market": market,
                        "count": count,
                        "to": to,
                    },
                    candle_list_minutes_params.CandleListMinutesParams,
                ),
                security={},
            ),
            cast_to=CandleListMinutesResponse,
        )

    async def list_months(
        self,
        *,
        market: str,
        count: int | Omit = omit,
        to: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CandleListMonthsResponse:
        """
        List Month Candles

        GET /v1/candles/months

        - docs(kr): https://docs.upbit.com/kr/reference/list-candles-months
        - docs(global): https://global-docs.upbit.com/reference/list-candles-months

        Args:
          market: Trading pair code to query.

          count: Number of candles to retrieve. Up to 200, default: 1.

          to: End time of the query range. If not specified, the most recent candles are
              returned.

              Accepts ISO 8601 datetime format.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/v1/candles/months",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "market": market,
                        "count": count,
                        "to": to,
                    },
                    candle_list_months_params.CandleListMonthsParams,
                ),
                security={},
            ),
            cast_to=CandleListMonthsResponse,
        )

    async def list_seconds(
        self,
        *,
        market: str,
        count: int | Omit = omit,
        to: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CandleListSecondsResponse:
        """
        List Second Candles

        GET /v1/candles/seconds

        - docs(kr): https://docs.upbit.com/kr/reference/list-candles-seconds
        - docs(global): https://global-docs.upbit.com/reference/list-candles-seconds

        Args:
          market: Trading pair code to query.

          count: Number of candles to retrieve.

              Up to 200 candles are supported. Default: 1.

          to: End time of the query range. Retrieves candles before the specified time. If not
              specified, the most recent candles are returned.

              Accepts ISO 8601 datetime format. URL encoding is required for spaces and
              special characters.

              [Example] 2025-06-24T04:56:53Z 2025-06-24 04:56:53 2025-06-24T13:56:53+08:00

              Second candles only support data up to 3 months prior. An empty array is
              returned for older times.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/v1/candles/seconds",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "market": market,
                        "count": count,
                        "to": to,
                    },
                    candle_list_seconds_params.CandleListSecondsParams,
                ),
                security={},
            ),
            cast_to=CandleListSecondsResponse,
        )

    async def list_weeks(
        self,
        *,
        market: str,
        count: int | Omit = omit,
        to: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CandleListWeeksResponse:
        """
        List Week Candles

        GET /v1/candles/weeks

        - docs(kr): https://docs.upbit.com/kr/reference/list-candles-weeks
        - docs(global): https://global-docs.upbit.com/reference/list-candles-weeks

        Args:
          market: Trading pair code to query.

          count: Number of candles to retrieve. Up to 200, default: 1.

          to: End time of the query range. Retrieves candles before the specified time. If not
              specified, the most recent candles are returned.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/v1/candles/weeks",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "market": market,
                        "count": count,
                        "to": to,
                    },
                    candle_list_weeks_params.CandleListWeeksParams,
                ),
                security={},
            ),
            cast_to=CandleListWeeksResponse,
        )

    async def list_years(
        self,
        *,
        market: str,
        count: int | Omit = omit,
        to: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> CandleListYearsResponse:
        """
        List Year Candles

        GET /v1/candles/years

        - docs(kr): https://docs.upbit.com/kr/reference/list-candles-years
        - docs(global): https://global-docs.upbit.com/reference/list-candles-years

        Args:
          market: Trading pair code to query.

          count: Number of candles to retrieve. Up to 200, default: 1.

          to: End time of the query range. ISO 8601 format.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/v1/candles/years",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "market": market,
                        "count": count,
                        "to": to,
                    },
                    candle_list_years_params.CandleListYearsParams,
                ),
                security={},
            ),
            cast_to=CandleListYearsResponse,
        )


class CandlesResourceWithRawResponse:
    def __init__(self, candles: CandlesResource) -> None:
        self._candles = candles

        self.list_days = to_raw_response_wrapper(
            candles.list_days,
        )
        self.list_minutes = to_raw_response_wrapper(
            candles.list_minutes,
        )
        self.list_months = to_raw_response_wrapper(
            candles.list_months,
        )
        self.list_seconds = to_raw_response_wrapper(
            candles.list_seconds,
        )
        self.list_weeks = to_raw_response_wrapper(
            candles.list_weeks,
        )
        self.list_years = to_raw_response_wrapper(
            candles.list_years,
        )


class AsyncCandlesResourceWithRawResponse:
    def __init__(self, candles: AsyncCandlesResource) -> None:
        self._candles = candles

        self.list_days = async_to_raw_response_wrapper(
            candles.list_days,
        )
        self.list_minutes = async_to_raw_response_wrapper(
            candles.list_minutes,
        )
        self.list_months = async_to_raw_response_wrapper(
            candles.list_months,
        )
        self.list_seconds = async_to_raw_response_wrapper(
            candles.list_seconds,
        )
        self.list_weeks = async_to_raw_response_wrapper(
            candles.list_weeks,
        )
        self.list_years = async_to_raw_response_wrapper(
            candles.list_years,
        )


class CandlesResourceWithStreamingResponse:
    def __init__(self, candles: CandlesResource) -> None:
        self._candles = candles

        self.list_days = to_streamed_response_wrapper(
            candles.list_days,
        )
        self.list_minutes = to_streamed_response_wrapper(
            candles.list_minutes,
        )
        self.list_months = to_streamed_response_wrapper(
            candles.list_months,
        )
        self.list_seconds = to_streamed_response_wrapper(
            candles.list_seconds,
        )
        self.list_weeks = to_streamed_response_wrapper(
            candles.list_weeks,
        )
        self.list_years = to_streamed_response_wrapper(
            candles.list_years,
        )


class AsyncCandlesResourceWithStreamingResponse:
    def __init__(self, candles: AsyncCandlesResource) -> None:
        self._candles = candles

        self.list_days = async_to_streamed_response_wrapper(
            candles.list_days,
        )
        self.list_minutes = async_to_streamed_response_wrapper(
            candles.list_minutes,
        )
        self.list_months = async_to_streamed_response_wrapper(
            candles.list_months,
        )
        self.list_seconds = async_to_streamed_response_wrapper(
            candles.list_seconds,
        )
        self.list_weeks = async_to_streamed_response_wrapper(
            candles.list_weeks,
        )
        self.list_years = async_to_streamed_response_wrapper(
            candles.list_years,
        )
