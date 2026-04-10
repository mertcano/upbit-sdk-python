
from __future__ import annotations

import httpx

from ..types import trade_list_params
from .._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from .._utils import maybe_transform, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from .._base_client import make_request_options
from ..types.trade_list_response import TradeListResponse

__all__ = ["TradesResource", "AsyncTradesResource"]


class TradesResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> TradesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/upbit-official/upbit-sdk-python#accessing-raw-response-data-eg-headers
        """
        return TradesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> TradesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/upbit-official/upbit-sdk-python#with_streaming_response
        """
        return TradesResourceWithStreamingResponse(self)

    def list(
        self,
        *,
        market: str,
        count: int | Omit = omit,
        cursor: str | Omit = omit,
        days_ago: int | Omit = omit,
        to: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TradeListResponse:
        """
        Recent Trades History

        GET /v1/trades/ticks

        - docs(kr): https://docs.upbit.com/kr/reference/recent-trades-history
        - docs(global): https://global-docs.upbit.com/reference/recent-trades-history

        Args:
          market: Trading pair code to query.

          count: Number of trade records to retrieve.

              Up to 500 supported. Default: 1.

          cursor: Cursor for pagination. Enter the "sequential_id" from the response to retrieve
              the previous "count" trade records prior to that trade.

          days_ago: Day offset between the query date and the request date. Must specify the target
              date; up to 7 days of history is supported (UTC-based).

              Integer between 1 and 7. If omitted, returns trades for the current date. If 7,
              returns trades from 7 days ago in reverse chronological order.

          to: End time within the query date range (UTC). Optional parameter to retrieve
              trades within a specific time of the query date.

              Accepts HHmmss or HH:mm:ss format. Trade list is returned in reverse
              chronological order from the specified time.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/v1/trades/ticks",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "market": market,
                        "count": count,
                        "cursor": cursor,
                        "days_ago": days_ago,
                        "to": to,
                    },
                    trade_list_params.TradeListParams,
                ),
                security={},
            ),
            cast_to=TradeListResponse,
        )


class AsyncTradesResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncTradesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/upbit-official/upbit-sdk-python#accessing-raw-response-data-eg-headers
        """
        return AsyncTradesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncTradesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/upbit-official/upbit-sdk-python#with_streaming_response
        """
        return AsyncTradesResourceWithStreamingResponse(self)

    async def list(
        self,
        *,
        market: str,
        count: int | Omit = omit,
        cursor: str | Omit = omit,
        days_ago: int | Omit = omit,
        to: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TradeListResponse:
        """
        Recent Trades History

        GET /v1/trades/ticks

        - docs(kr): https://docs.upbit.com/kr/reference/recent-trades-history
        - docs(global): https://global-docs.upbit.com/reference/recent-trades-history

        Args:
          market: Trading pair code to query.

          count: Number of trade records to retrieve.

              Up to 500 supported. Default: 1.

          cursor: Cursor for pagination. Enter the "sequential_id" from the response to retrieve
              the previous "count" trade records prior to that trade.

          days_ago: Day offset between the query date and the request date. Must specify the target
              date; up to 7 days of history is supported (UTC-based).

              Integer between 1 and 7. If omitted, returns trades for the current date. If 7,
              returns trades from 7 days ago in reverse chronological order.

          to: End time within the query date range (UTC). Optional parameter to retrieve
              trades within a specific time of the query date.

              Accepts HHmmss or HH:mm:ss format. Trade list is returned in reverse
              chronological order from the specified time.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/v1/trades/ticks",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "market": market,
                        "count": count,
                        "cursor": cursor,
                        "days_ago": days_ago,
                        "to": to,
                    },
                    trade_list_params.TradeListParams,
                ),
                security={},
            ),
            cast_to=TradeListResponse,
        )


class TradesResourceWithRawResponse:
    def __init__(self, trades: TradesResource) -> None:
        self._trades = trades

        self.list = to_raw_response_wrapper(
            trades.list,
        )


class AsyncTradesResourceWithRawResponse:
    def __init__(self, trades: AsyncTradesResource) -> None:
        self._trades = trades

        self.list = async_to_raw_response_wrapper(
            trades.list,
        )


class TradesResourceWithStreamingResponse:
    def __init__(self, trades: TradesResource) -> None:
        self._trades = trades

        self.list = to_streamed_response_wrapper(
            trades.list,
        )


class AsyncTradesResourceWithStreamingResponse:
    def __init__(self, trades: AsyncTradesResource) -> None:
        self._trades = trades

        self.list = async_to_streamed_response_wrapper(
            trades.list,
        )
