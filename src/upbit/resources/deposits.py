
from __future__ import annotations

from typing import Any, cast
from typing_extensions import Literal

import httpx

from ..types import (
    deposit_list_params,
    deposit_retrieve_params,
    deposit_deposit_krw_params,
    deposit_retrieve_chance_params,
    deposit_create_coin_address_params,
    deposit_retrieve_coin_address_params,
)
from .._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
from .._utils import maybe_transform, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..pagination import SyncUuidCursorIDPage, AsyncUuidCursorIDPage
from .._base_client import AsyncPaginator, make_request_options
from ..types.deposit import Deposit
from ..types.deposit_address import DepositAddress
from ..types.deposit_retrieve_chance_response import DepositRetrieveChanceResponse
from ..types.deposit_create_coin_address_response import DepositCreateCoinAddressResponse
from ..types.deposit_list_coin_addresses_response import DepositListCoinAddressesResponse

__all__ = ["DepositsResource", "AsyncDepositsResource"]


class DepositsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> DepositsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/upbit-official/upbit-sdk-python#accessing-raw-response-data-eg-headers
        """
        return DepositsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> DepositsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/upbit-official/upbit-sdk-python#with_streaming_response
        """
        return DepositsResourceWithStreamingResponse(self)

    def retrieve(
        self,
        *,
        currency: str | Omit = omit,
        txid: str | Omit = omit,
        uuid: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Deposit:
        """
        Get Deposit

        GET /v1/deposit

        - docs(kr): https://docs.upbit.com/kr/reference/get-deposit
        - docs(global): https://global-docs.upbit.com/reference/get-deposit

        Args:
          currency: Currency code filter.

          txid: Transaction ID of the deposit to query.

              If neither uuid nor txid is provided, the latest deposit is returned.

          uuid: UUID of the deposit to query.

              If neither uuid nor txid is provided, the latest deposit is returned.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/v1/deposit",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "currency": currency,
                        "txid": txid,
                        "uuid": uuid,
                    },
                    deposit_retrieve_params.DepositRetrieveParams,
                ),
            ),
            cast_to=Deposit,
        )

    def list(
        self,
        *,
        currency: str | Omit = omit,
        from_: str | Omit = omit,
        limit: int | Omit = omit,
        order_by: Literal["asc", "desc"] | Omit = omit,
        page: int | Omit = omit,
        state: Literal[
            "PROCESSING", "ACCEPTED", "CANCELLED", "REJECTED", "TRAVEL_RULE_SUSPECTED", "REFUNDING", "REFUNDED"
        ]
        | Omit = omit,
        to: str | Omit = omit,
        txids: SequenceNotStr[str] | Omit = omit,
        uuids: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncUuidCursorIDPage[Deposit]:
        """
        List Deposits

        GET /v1/deposits

        - docs(kr): https://docs.upbit.com/kr/reference/list-deposits
        - docs(global): https://global-docs.upbit.com/reference/list-deposits

        Args:
          currency: Currency code filter. If not specified, the latest deposits are returned.

          from_: Cursor for pagination. Enter a "uuid" from the response to retrieve "limit"
              deposits after that timestamp.

          limit: Number of results per request (default: 100, max: 100).

          order_by: Sort order. "desc" (newest first) or "asc" (oldest first). Default is "desc".

          page: Page number for pagination. Default is 1.

          state: Deposit state filter.

              - `PROCESSING`: Processing
              - `ACCEPTED`: Completed
              - `CANCELLED`: Cancelled
              - `REJECTED`: Rejected
              - `TRAVEL_RULE_SUSPECTED`: Pending Travel Rule verification
              - `REFUNDING`: Refund in progress
              - `REFUNDED`: Refunded

          to: Cursor for pagination. Enter a "uuid" from the response to retrieve "limit"
              deposits before that timestamp.

          txids: List of transaction IDs to query.

              [Example] txids[]=txid1&txids[]=txid2

          uuids: List of UUIDs to query.

              [Example] uuids[]=uuid1&uuids[]=uuid2

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/v1/deposits",
            page=SyncUuidCursorIDPage[Deposit],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "currency": currency,
                        "from_": from_,
                        "limit": limit,
                        "order_by": order_by,
                        "page": page,
                        "state": state,
                        "to": to,
                        "txids": txids,
                        "uuids": uuids,
                    },
                    deposit_list_params.DepositListParams,
                ),
            ),
            model=Deposit,
        )

    def create_coin_address(
        self,
        *,
        currency: str,
        net_type: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DepositCreateCoinAddressResponse:
        """
        Create Deposit Address

        POST /v1/deposits/generate_coin_address

        - docs(kr): https://docs.upbit.com/kr/reference/create-deposit-address
        - docs(global): https://global-docs.upbit.com/reference/create-deposit-address

        Args:
          currency: Currency code for which to create a deposit address.

          net_type: Network type.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return cast(
            DepositCreateCoinAddressResponse,
            self._post(
                "/v1/deposits/generate_coin_address",
                body=maybe_transform(
                    {
                        "currency": currency,
                        "net_type": net_type,
                    },
                    deposit_create_coin_address_params.DepositCreateCoinAddressParams,
                ),
                options=make_request_options(
                    extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
                ),
                cast_to=cast(
                    Any, DepositCreateCoinAddressResponse
                ),  # Union types cannot be passed in as arguments in the type system
            ),
        )

    def deposit_krw(
        self,
        *,
        amount: str,
        two_factor_type: Literal["kakao", "naver", "hana"],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Deposit:
        """
        Deposit KRW

        POST /v1/deposits/krw

        - docs(kr): https://docs.upbit.com/kr/reference/deposit-krw
        - docs(global): https://global-docs.upbit.com/reference/deposit-krw

        Args:
          amount: KRW amount to deposit.

          two_factor_type: Two-factor authentication method for KRW transactions.

              - `kakao`: Kakao authentication
              - `naver`: Naver authentication
              - `hana`: Hana certificate authentication

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/v1/deposits/krw",
            body=maybe_transform(
                {
                    "amount": amount,
                    "two_factor_type": two_factor_type,
                },
                deposit_deposit_krw_params.DepositDepositKrwParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Deposit,
        )

    def list_coin_addresses(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DepositListCoinAddressesResponse:
        """
        List Deposit Addresses

        GET /v1/deposits/coin_addresses

        - docs(kr): https://docs.upbit.com/kr/reference/list-deposit-addresses
        - docs(global): https://global-docs.upbit.com/reference/list-deposit-addresses
        """
        return self._get(
            "/v1/deposits/coin_addresses",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DepositListCoinAddressesResponse,
        )

    def retrieve_chance(
        self,
        *,
        currency: str,
        net_type: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DepositRetrieveChanceResponse:
        """
        Get Available Deposit Information

        GET /v1/deposits/chance/coin

        - docs(kr): https://docs.upbit.com/kr/reference/available-deposit-information
        - docs(global):
          https://global-docs.upbit.com/reference/available-deposit-information

        Args:
          currency: Currency code to query deposit availability for.

          net_type: Blockchain network identifier for digital asset deposit.

              Used to filter by network.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/v1/deposits/chance/coin",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "currency": currency,
                        "net_type": net_type,
                    },
                    deposit_retrieve_chance_params.DepositRetrieveChanceParams,
                ),
            ),
            cast_to=DepositRetrieveChanceResponse,
        )

    def retrieve_coin_address(
        self,
        *,
        currency: str,
        net_type: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DepositAddress:
        """
        Get Deposit Address

        GET /v1/deposits/coin_address

        - docs(kr): https://docs.upbit.com/kr/reference/get-deposit-address
        - docs(global): https://global-docs.upbit.com/reference/get-deposit-address

        Args:
          currency: Currency code to query.

          net_type: Blockchain network identifier.

              Used to filter by network.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/v1/deposits/coin_address",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "currency": currency,
                        "net_type": net_type,
                    },
                    deposit_retrieve_coin_address_params.DepositRetrieveCoinAddressParams,
                ),
            ),
            cast_to=DepositAddress,
        )


class AsyncDepositsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncDepositsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/upbit-official/upbit-sdk-python#accessing-raw-response-data-eg-headers
        """
        return AsyncDepositsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncDepositsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/upbit-official/upbit-sdk-python#with_streaming_response
        """
        return AsyncDepositsResourceWithStreamingResponse(self)

    async def retrieve(
        self,
        *,
        currency: str | Omit = omit,
        txid: str | Omit = omit,
        uuid: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Deposit:
        """
        Get Deposit

        GET /v1/deposit

        - docs(kr): https://docs.upbit.com/kr/reference/get-deposit
        - docs(global): https://global-docs.upbit.com/reference/get-deposit

        Args:
          currency: Currency code filter.

          txid: Transaction ID of the deposit to query.

              If neither uuid nor txid is provided, the latest deposit is returned.

          uuid: UUID of the deposit to query.

              If neither uuid nor txid is provided, the latest deposit is returned.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/v1/deposit",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "currency": currency,
                        "txid": txid,
                        "uuid": uuid,
                    },
                    deposit_retrieve_params.DepositRetrieveParams,
                ),
            ),
            cast_to=Deposit,
        )

    def list(
        self,
        *,
        currency: str | Omit = omit,
        from_: str | Omit = omit,
        limit: int | Omit = omit,
        order_by: Literal["asc", "desc"] | Omit = omit,
        page: int | Omit = omit,
        state: Literal[
            "PROCESSING", "ACCEPTED", "CANCELLED", "REJECTED", "TRAVEL_RULE_SUSPECTED", "REFUNDING", "REFUNDED"
        ]
        | Omit = omit,
        to: str | Omit = omit,
        txids: SequenceNotStr[str] | Omit = omit,
        uuids: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[Deposit, AsyncUuidCursorIDPage[Deposit]]:
        """
        List Deposits

        GET /v1/deposits

        - docs(kr): https://docs.upbit.com/kr/reference/list-deposits
        - docs(global): https://global-docs.upbit.com/reference/list-deposits

        Args:
          currency: Currency code filter. If not specified, the latest deposits are returned.

          from_: Cursor for pagination. Enter a "uuid" from the response to retrieve "limit"
              deposits after that timestamp.

          limit: Number of results per request (default: 100, max: 100).

          order_by: Sort order. "desc" (newest first) or "asc" (oldest first). Default is "desc".

          page: Page number for pagination. Default is 1.

          state: Deposit state filter.

              - `PROCESSING`: Processing
              - `ACCEPTED`: Completed
              - `CANCELLED`: Cancelled
              - `REJECTED`: Rejected
              - `TRAVEL_RULE_SUSPECTED`: Pending Travel Rule verification
              - `REFUNDING`: Refund in progress
              - `REFUNDED`: Refunded

          to: Cursor for pagination. Enter a "uuid" from the response to retrieve "limit"
              deposits before that timestamp.

          txids: List of transaction IDs to query.

              [Example] txids[]=txid1&txids[]=txid2

          uuids: List of UUIDs to query.

              [Example] uuids[]=uuid1&uuids[]=uuid2

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/v1/deposits",
            page=AsyncUuidCursorIDPage[Deposit],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "currency": currency,
                        "from_": from_,
                        "limit": limit,
                        "order_by": order_by,
                        "page": page,
                        "state": state,
                        "to": to,
                        "txids": txids,
                        "uuids": uuids,
                    },
                    deposit_list_params.DepositListParams,
                ),
            ),
            model=Deposit,
        )

    async def create_coin_address(
        self,
        *,
        currency: str,
        net_type: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DepositCreateCoinAddressResponse:
        """
        Create Deposit Address

        POST /v1/deposits/generate_coin_address

        - docs(kr): https://docs.upbit.com/kr/reference/create-deposit-address
        - docs(global): https://global-docs.upbit.com/reference/create-deposit-address

        Args:
          currency: Currency code for which to create a deposit address.

          net_type: Network type.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return cast(
            DepositCreateCoinAddressResponse,
            await self._post(
                "/v1/deposits/generate_coin_address",
                body=await async_maybe_transform(
                    {
                        "currency": currency,
                        "net_type": net_type,
                    },
                    deposit_create_coin_address_params.DepositCreateCoinAddressParams,
                ),
                options=make_request_options(
                    extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
                ),
                cast_to=cast(
                    Any, DepositCreateCoinAddressResponse
                ),  # Union types cannot be passed in as arguments in the type system
            ),
        )

    async def deposit_krw(
        self,
        *,
        amount: str,
        two_factor_type: Literal["kakao", "naver", "hana"],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Deposit:
        """
        Deposit KRW

        POST /v1/deposits/krw

        - docs(kr): https://docs.upbit.com/kr/reference/deposit-krw
        - docs(global): https://global-docs.upbit.com/reference/deposit-krw

        Args:
          amount: KRW amount to deposit.

          two_factor_type: Two-factor authentication method for KRW transactions.

              - `kakao`: Kakao authentication
              - `naver`: Naver authentication
              - `hana`: Hana certificate authentication

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/v1/deposits/krw",
            body=await async_maybe_transform(
                {
                    "amount": amount,
                    "two_factor_type": two_factor_type,
                },
                deposit_deposit_krw_params.DepositDepositKrwParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Deposit,
        )

    async def list_coin_addresses(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DepositListCoinAddressesResponse:
        """
        List Deposit Addresses

        GET /v1/deposits/coin_addresses

        - docs(kr): https://docs.upbit.com/kr/reference/list-deposit-addresses
        - docs(global): https://global-docs.upbit.com/reference/list-deposit-addresses
        """
        return await self._get(
            "/v1/deposits/coin_addresses",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DepositListCoinAddressesResponse,
        )

    async def retrieve_chance(
        self,
        *,
        currency: str,
        net_type: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DepositRetrieveChanceResponse:
        """
        Get Available Deposit Information

        GET /v1/deposits/chance/coin

        - docs(kr): https://docs.upbit.com/kr/reference/available-deposit-information
        - docs(global):
          https://global-docs.upbit.com/reference/available-deposit-information

        Args:
          currency: Currency code to query deposit availability for.

          net_type: Blockchain network identifier for digital asset deposit.

              Used to filter by network.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/v1/deposits/chance/coin",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "currency": currency,
                        "net_type": net_type,
                    },
                    deposit_retrieve_chance_params.DepositRetrieveChanceParams,
                ),
            ),
            cast_to=DepositRetrieveChanceResponse,
        )

    async def retrieve_coin_address(
        self,
        *,
        currency: str,
        net_type: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DepositAddress:
        """
        Get Deposit Address

        GET /v1/deposits/coin_address

        - docs(kr): https://docs.upbit.com/kr/reference/get-deposit-address
        - docs(global): https://global-docs.upbit.com/reference/get-deposit-address

        Args:
          currency: Currency code to query.

          net_type: Blockchain network identifier.

              Used to filter by network.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/v1/deposits/coin_address",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "currency": currency,
                        "net_type": net_type,
                    },
                    deposit_retrieve_coin_address_params.DepositRetrieveCoinAddressParams,
                ),
            ),
            cast_to=DepositAddress,
        )


class DepositsResourceWithRawResponse:
    def __init__(self, deposits: DepositsResource) -> None:
        self._deposits = deposits

        self.retrieve = to_raw_response_wrapper(
            deposits.retrieve,
        )
        self.list = to_raw_response_wrapper(
            deposits.list,
        )
        self.create_coin_address = to_raw_response_wrapper(
            deposits.create_coin_address,
        )
        self.deposit_krw = to_raw_response_wrapper(
            deposits.deposit_krw,
        )
        self.list_coin_addresses = to_raw_response_wrapper(
            deposits.list_coin_addresses,
        )
        self.retrieve_chance = to_raw_response_wrapper(
            deposits.retrieve_chance,
        )
        self.retrieve_coin_address = to_raw_response_wrapper(
            deposits.retrieve_coin_address,
        )


class AsyncDepositsResourceWithRawResponse:
    def __init__(self, deposits: AsyncDepositsResource) -> None:
        self._deposits = deposits

        self.retrieve = async_to_raw_response_wrapper(
            deposits.retrieve,
        )
        self.list = async_to_raw_response_wrapper(
            deposits.list,
        )
        self.create_coin_address = async_to_raw_response_wrapper(
            deposits.create_coin_address,
        )
        self.deposit_krw = async_to_raw_response_wrapper(
            deposits.deposit_krw,
        )
        self.list_coin_addresses = async_to_raw_response_wrapper(
            deposits.list_coin_addresses,
        )
        self.retrieve_chance = async_to_raw_response_wrapper(
            deposits.retrieve_chance,
        )
        self.retrieve_coin_address = async_to_raw_response_wrapper(
            deposits.retrieve_coin_address,
        )


class DepositsResourceWithStreamingResponse:
    def __init__(self, deposits: DepositsResource) -> None:
        self._deposits = deposits

        self.retrieve = to_streamed_response_wrapper(
            deposits.retrieve,
        )
        self.list = to_streamed_response_wrapper(
            deposits.list,
        )
        self.create_coin_address = to_streamed_response_wrapper(
            deposits.create_coin_address,
        )
        self.deposit_krw = to_streamed_response_wrapper(
            deposits.deposit_krw,
        )
        self.list_coin_addresses = to_streamed_response_wrapper(
            deposits.list_coin_addresses,
        )
        self.retrieve_chance = to_streamed_response_wrapper(
            deposits.retrieve_chance,
        )
        self.retrieve_coin_address = to_streamed_response_wrapper(
            deposits.retrieve_coin_address,
        )


class AsyncDepositsResourceWithStreamingResponse:
    def __init__(self, deposits: AsyncDepositsResource) -> None:
        self._deposits = deposits

        self.retrieve = async_to_streamed_response_wrapper(
            deposits.retrieve,
        )
        self.list = async_to_streamed_response_wrapper(
            deposits.list,
        )
        self.create_coin_address = async_to_streamed_response_wrapper(
            deposits.create_coin_address,
        )
        self.deposit_krw = async_to_streamed_response_wrapper(
            deposits.deposit_krw,
        )
        self.list_coin_addresses = async_to_streamed_response_wrapper(
            deposits.list_coin_addresses,
        )
        self.retrieve_chance = async_to_streamed_response_wrapper(
            deposits.retrieve_chance,
        )
        self.retrieve_coin_address = async_to_streamed_response_wrapper(
            deposits.retrieve_coin_address,
        )
