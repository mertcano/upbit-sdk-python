
from __future__ import annotations

import httpx

from ..types import ticker_list_by_trading_pairs_params, ticker_list_by_quote_currencies_params
from .._types import Body, Query, Headers, NotGiven, not_given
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
from ..types.ticker_list_by_trading_pairs_response import TickerListByTradingPairsResponse
from ..types.ticker_list_by_quote_currencies_response import TickerListByQuoteCurrenciesResponse

__all__ = ["TickersResource", "AsyncTickersResource"]


class TickersResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> TickersResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/upbit-official/upbit-sdk-python#accessing-raw-response-data-eg-headers
        """
        return TickersResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> TickersResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/upbit-official/upbit-sdk-python#with_streaming_response
        """
        return TickersResourceWithStreamingResponse(self)

    def list_by_quote_currencies(
        self,
        *,
        quote_currencies: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TickerListByQuoteCurrenciesResponse:
        """
        List Tickers by Market

        GET /v1/ticker/all

        - docs(kr): https://docs.upbit.com/kr/reference/list-quote-tickers
        - docs(global): https://global-docs.upbit.com/reference/list-quote-tickers

        Args:
          quote_currencies: List of quote currencies to query. For multiple markets, use comma-separated
              format.

              [Example] SGD,BTC

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/v1/ticker/all",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {"quote_currencies": quote_currencies},
                    ticker_list_by_quote_currencies_params.TickerListByQuoteCurrenciesParams,
                ),
                security={},
            ),
            cast_to=TickerListByQuoteCurrenciesResponse,
        )

    def list_by_trading_pairs(
        self,
        *,
        markets: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TickerListByTradingPairsResponse:
        """
        List Tickers by Pairs

        GET /v1/ticker

        - docs(kr): https://docs.upbit.com/kr/reference/list-tickers
        - docs(global): https://global-docs.upbit.com/reference/list-tickers

        Args:
          markets: List of trading pairs to query.

              For multiple pairs, use comma-separated format.

              [Example] SGD-BTC,SGD-ETH

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/v1/ticker",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {"markets": markets}, ticker_list_by_trading_pairs_params.TickerListByTradingPairsParams
                ),
                security={},
            ),
            cast_to=TickerListByTradingPairsResponse,
        )


class AsyncTickersResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncTickersResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/upbit-official/upbit-sdk-python#accessing-raw-response-data-eg-headers
        """
        return AsyncTickersResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncTickersResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/upbit-official/upbit-sdk-python#with_streaming_response
        """
        return AsyncTickersResourceWithStreamingResponse(self)

    async def list_by_quote_currencies(
        self,
        *,
        quote_currencies: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TickerListByQuoteCurrenciesResponse:
        """
        List Tickers by Market

        GET /v1/ticker/all

        - docs(kr): https://docs.upbit.com/kr/reference/list-quote-tickers
        - docs(global): https://global-docs.upbit.com/reference/list-quote-tickers

        Args:
          quote_currencies: List of quote currencies to query. For multiple markets, use comma-separated
              format.

              [Example] SGD,BTC

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/v1/ticker/all",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {"quote_currencies": quote_currencies},
                    ticker_list_by_quote_currencies_params.TickerListByQuoteCurrenciesParams,
                ),
                security={},
            ),
            cast_to=TickerListByQuoteCurrenciesResponse,
        )

    async def list_by_trading_pairs(
        self,
        *,
        markets: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TickerListByTradingPairsResponse:
        """
        List Tickers by Pairs

        GET /v1/ticker

        - docs(kr): https://docs.upbit.com/kr/reference/list-tickers
        - docs(global): https://global-docs.upbit.com/reference/list-tickers

        Args:
          markets: List of trading pairs to query.

              For multiple pairs, use comma-separated format.

              [Example] SGD-BTC,SGD-ETH

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/v1/ticker",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {"markets": markets}, ticker_list_by_trading_pairs_params.TickerListByTradingPairsParams
                ),
                security={},
            ),
            cast_to=TickerListByTradingPairsResponse,
        )


class TickersResourceWithRawResponse:
    def __init__(self, tickers: TickersResource) -> None:
        self._tickers = tickers

        self.list_by_quote_currencies = to_raw_response_wrapper(
            tickers.list_by_quote_currencies,
        )
        self.list_by_trading_pairs = to_raw_response_wrapper(
            tickers.list_by_trading_pairs,
        )


class AsyncTickersResourceWithRawResponse:
    def __init__(self, tickers: AsyncTickersResource) -> None:
        self._tickers = tickers

        self.list_by_quote_currencies = async_to_raw_response_wrapper(
            tickers.list_by_quote_currencies,
        )
        self.list_by_trading_pairs = async_to_raw_response_wrapper(
            tickers.list_by_trading_pairs,
        )


class TickersResourceWithStreamingResponse:
    def __init__(self, tickers: TickersResource) -> None:
        self._tickers = tickers

        self.list_by_quote_currencies = to_streamed_response_wrapper(
            tickers.list_by_quote_currencies,
        )
        self.list_by_trading_pairs = to_streamed_response_wrapper(
            tickers.list_by_trading_pairs,
        )


class AsyncTickersResourceWithStreamingResponse:
    def __init__(self, tickers: AsyncTickersResource) -> None:
        self._tickers = tickers

        self.list_by_quote_currencies = async_to_streamed_response_wrapper(
            tickers.list_by_quote_currencies,
        )
        self.list_by_trading_pairs = async_to_streamed_response_wrapper(
            tickers.list_by_trading_pairs,
        )
