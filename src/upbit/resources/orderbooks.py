
from __future__ import annotations

import httpx

from ..types import orderbook_list_params, orderbook_list_instruments_params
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
from ..types.orderbook_list_response import OrderbookListResponse
from ..types.orderbook_list_instruments_response import OrderbookListInstrumentsResponse

__all__ = ["OrderbooksResource", "AsyncOrderbooksResource"]


class OrderbooksResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> OrderbooksResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/upbit-official/upbit-sdk-python#accessing-raw-response-data-eg-headers
        """
        return OrderbooksResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> OrderbooksResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/upbit-official/upbit-sdk-python#with_streaming_response
        """
        return OrderbooksResourceWithStreamingResponse(self)

    def list(
        self,
        *,
        markets: str,
        count: int | Omit = omit,
        level: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> OrderbookListResponse:
        """
        Get Orderbook

        GET /v1/orderbook

        - docs(kr): https://docs.upbit.com/kr/reference/list-orderbooks
        - docs(global): https://global-docs.upbit.com/reference/list-orderbooks

        Args:
          markets: List of trading pairs to query.

              For multiple pairs, use comma-separated format.

          count: Number of orderbook entries to retrieve.

              Based on the best bid-ask pair, returns the specified number of pairs.
              Default: 30.

          level: Orderbook aggregation level. Only supported for KRW markets. Groups ask/bid
              price and size by the specified unit. Provide as a numeric string. Use an
              integer string for units >= 1, or a double string for fractional units. Defaults
              to 0 if not specified.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/v1/orderbook",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "markets": markets,
                        "count": count,
                        "level": level,
                    },
                    orderbook_list_params.OrderbookListParams,
                ),
                security={},
            ),
            cast_to=OrderbookListResponse,
        )

    def list_instruments(
        self,
        *,
        markets: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> OrderbookListInstrumentsResponse:
        """
        List Orderbook Instruments

        GET /v1/orderbook/instruments

        - docs(kr): https://docs.upbit.com/kr/reference/list-orderbook-instruments
        - docs(global):
          https://global-docs.upbit.com/reference/list-orderbook-instruments

        Args:
          markets: List of trading pairs to query.

              For multiple pairs, use comma-separated format.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/v1/orderbook/instruments",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {"markets": markets}, orderbook_list_instruments_params.OrderbookListInstrumentsParams
                ),
                security={},
            ),
            cast_to=OrderbookListInstrumentsResponse,
        )


class AsyncOrderbooksResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncOrderbooksResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/upbit-official/upbit-sdk-python#accessing-raw-response-data-eg-headers
        """
        return AsyncOrderbooksResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncOrderbooksResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/upbit-official/upbit-sdk-python#with_streaming_response
        """
        return AsyncOrderbooksResourceWithStreamingResponse(self)

    async def list(
        self,
        *,
        markets: str,
        count: int | Omit = omit,
        level: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> OrderbookListResponse:
        """
        Get Orderbook

        GET /v1/orderbook

        - docs(kr): https://docs.upbit.com/kr/reference/list-orderbooks
        - docs(global): https://global-docs.upbit.com/reference/list-orderbooks

        Args:
          markets: List of trading pairs to query.

              For multiple pairs, use comma-separated format.

          count: Number of orderbook entries to retrieve.

              Based on the best bid-ask pair, returns the specified number of pairs.
              Default: 30.

          level: Orderbook aggregation level. Only supported for KRW markets. Groups ask/bid
              price and size by the specified unit. Provide as a numeric string. Use an
              integer string for units >= 1, or a double string for fractional units. Defaults
              to 0 if not specified.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/v1/orderbook",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "markets": markets,
                        "count": count,
                        "level": level,
                    },
                    orderbook_list_params.OrderbookListParams,
                ),
                security={},
            ),
            cast_to=OrderbookListResponse,
        )

    async def list_instruments(
        self,
        *,
        markets: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> OrderbookListInstrumentsResponse:
        """
        List Orderbook Instruments

        GET /v1/orderbook/instruments

        - docs(kr): https://docs.upbit.com/kr/reference/list-orderbook-instruments
        - docs(global):
          https://global-docs.upbit.com/reference/list-orderbook-instruments

        Args:
          markets: List of trading pairs to query.

              For multiple pairs, use comma-separated format.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/v1/orderbook/instruments",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {"markets": markets}, orderbook_list_instruments_params.OrderbookListInstrumentsParams
                ),
                security={},
            ),
            cast_to=OrderbookListInstrumentsResponse,
        )


class OrderbooksResourceWithRawResponse:
    def __init__(self, orderbooks: OrderbooksResource) -> None:
        self._orderbooks = orderbooks

        self.list = to_raw_response_wrapper(
            orderbooks.list,
        )
        self.list_instruments = to_raw_response_wrapper(
            orderbooks.list_instruments,
        )


class AsyncOrderbooksResourceWithRawResponse:
    def __init__(self, orderbooks: AsyncOrderbooksResource) -> None:
        self._orderbooks = orderbooks

        self.list = async_to_raw_response_wrapper(
            orderbooks.list,
        )
        self.list_instruments = async_to_raw_response_wrapper(
            orderbooks.list_instruments,
        )


class OrderbooksResourceWithStreamingResponse:
    def __init__(self, orderbooks: OrderbooksResource) -> None:
        self._orderbooks = orderbooks

        self.list = to_streamed_response_wrapper(
            orderbooks.list,
        )
        self.list_instruments = to_streamed_response_wrapper(
            orderbooks.list_instruments,
        )


class AsyncOrderbooksResourceWithStreamingResponse:
    def __init__(self, orderbooks: AsyncOrderbooksResource) -> None:
        self._orderbooks = orderbooks

        self.list = async_to_streamed_response_wrapper(
            orderbooks.list,
        )
        self.list_instruments = async_to_streamed_response_wrapper(
            orderbooks.list_instruments,
        )
