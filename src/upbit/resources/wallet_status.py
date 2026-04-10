
from __future__ import annotations

import httpx

from .._types import Body, Query, Headers, NotGiven, not_given
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from .._base_client import make_request_options
from ..types.wallet_status_list_response import WalletStatusListResponse

__all__ = ["WalletStatusResource", "AsyncWalletStatusResource"]


class WalletStatusResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> WalletStatusResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/upbit-official/upbit-sdk-python#accessing-raw-response-data-eg-headers
        """
        return WalletStatusResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> WalletStatusResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/upbit-official/upbit-sdk-python#with_streaming_response
        """
        return WalletStatusResourceWithStreamingResponse(self)

    def list(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> WalletStatusListResponse:
        """
        Get Deposit/Withdrawal Service Status

        GET /v1/status/wallet

        - docs(kr): https://docs.upbit.com/kr/reference/get-service-status
        - docs(global): https://global-docs.upbit.com/reference/get-service-status
        """
        return self._get(
            "/v1/status/wallet",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=WalletStatusListResponse,
        )


class AsyncWalletStatusResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncWalletStatusResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/upbit-official/upbit-sdk-python#accessing-raw-response-data-eg-headers
        """
        return AsyncWalletStatusResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncWalletStatusResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/upbit-official/upbit-sdk-python#with_streaming_response
        """
        return AsyncWalletStatusResourceWithStreamingResponse(self)

    async def list(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> WalletStatusListResponse:
        """
        Get Deposit/Withdrawal Service Status

        GET /v1/status/wallet

        - docs(kr): https://docs.upbit.com/kr/reference/get-service-status
        - docs(global): https://global-docs.upbit.com/reference/get-service-status
        """
        return await self._get(
            "/v1/status/wallet",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=WalletStatusListResponse,
        )


class WalletStatusResourceWithRawResponse:
    def __init__(self, wallet_status: WalletStatusResource) -> None:
        self._wallet_status = wallet_status

        self.list = to_raw_response_wrapper(
            wallet_status.list,
        )


class AsyncWalletStatusResourceWithRawResponse:
    def __init__(self, wallet_status: AsyncWalletStatusResource) -> None:
        self._wallet_status = wallet_status

        self.list = async_to_raw_response_wrapper(
            wallet_status.list,
        )


class WalletStatusResourceWithStreamingResponse:
    def __init__(self, wallet_status: WalletStatusResource) -> None:
        self._wallet_status = wallet_status

        self.list = to_streamed_response_wrapper(
            wallet_status.list,
        )


class AsyncWalletStatusResourceWithStreamingResponse:
    def __init__(self, wallet_status: AsyncWalletStatusResource) -> None:
        self._wallet_status = wallet_status

        self.list = async_to_streamed_response_wrapper(
            wallet_status.list,
        )
