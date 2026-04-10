
from __future__ import annotations

import httpx

from ..types import trading_pair_list_params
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
from ..types.trading_pair_list_response import TradingPairListResponse

__all__ = ["TradingPairsResource", "AsyncTradingPairsResource"]


class TradingPairsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> TradingPairsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/upbit-official/upbit-sdk-python#accessing-raw-response-data-eg-headers
        """
        return TradingPairsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> TradingPairsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/upbit-official/upbit-sdk-python#with_streaming_response
        """
        return TradingPairsResourceWithStreamingResponse(self)

    def list(
        self,
        *,
        is_details: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TradingPairListResponse:
        """
        List Trading Pairs

        GET /v1/market/all

        - docs(kr): https://docs.upbit.com/kr/reference/list-trading-pairs
        - docs(global): https://global-docs.upbit.com/reference/list-trading-pairs

        Args:
          is_details: Whether to include detailed information in the query. If true, the response
              includes detail fields such as caution or warning designation. Default: false.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/v1/market/all",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"is_details": is_details}, trading_pair_list_params.TradingPairListParams),
                security={},
            ),
            cast_to=TradingPairListResponse,
        )


class AsyncTradingPairsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncTradingPairsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/upbit-official/upbit-sdk-python#accessing-raw-response-data-eg-headers
        """
        return AsyncTradingPairsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncTradingPairsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/upbit-official/upbit-sdk-python#with_streaming_response
        """
        return AsyncTradingPairsResourceWithStreamingResponse(self)

    async def list(
        self,
        *,
        is_details: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TradingPairListResponse:
        """
        List Trading Pairs

        GET /v1/market/all

        - docs(kr): https://docs.upbit.com/kr/reference/list-trading-pairs
        - docs(global): https://global-docs.upbit.com/reference/list-trading-pairs

        Args:
          is_details: Whether to include detailed information in the query. If true, the response
              includes detail fields such as caution or warning designation. Default: false.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/v1/market/all",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {"is_details": is_details}, trading_pair_list_params.TradingPairListParams
                ),
                security={},
            ),
            cast_to=TradingPairListResponse,
        )


class TradingPairsResourceWithRawResponse:
    def __init__(self, trading_pairs: TradingPairsResource) -> None:
        self._trading_pairs = trading_pairs

        self.list = to_raw_response_wrapper(
            trading_pairs.list,
        )


class AsyncTradingPairsResourceWithRawResponse:
    def __init__(self, trading_pairs: AsyncTradingPairsResource) -> None:
        self._trading_pairs = trading_pairs

        self.list = async_to_raw_response_wrapper(
            trading_pairs.list,
        )


class TradingPairsResourceWithStreamingResponse:
    def __init__(self, trading_pairs: TradingPairsResource) -> None:
        self._trading_pairs = trading_pairs

        self.list = to_streamed_response_wrapper(
            trading_pairs.list,
        )


class AsyncTradingPairsResourceWithStreamingResponse:
    def __init__(self, trading_pairs: AsyncTradingPairsResource) -> None:
        self._trading_pairs = trading_pairs

        self.list = async_to_streamed_response_wrapper(
            trading_pairs.list,
        )
