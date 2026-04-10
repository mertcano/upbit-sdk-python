
from __future__ import annotations

from typing import Optional
from typing_extensions import Literal

import httpx

from ..types import (
    withdraw_list_params,
    withdraw_retrieve_params,
    withdraw_retrieve_chance_params,
    withdraw_cancel_withdrawal_params,
    withdraw_create_withdrawal_params,
    withdraw_create_krw_withdrawal_params,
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
from ..types.withdraw import Withdraw
from ..types.withdraw_retrieve_chance_response import WithdrawRetrieveChanceResponse
from ..types.withdraw_list_coin_addresses_response import WithdrawListCoinAddressesResponse
from ..types.withdraw_create_krw_withdrawal_response import WithdrawCreateKrwWithdrawalResponse

__all__ = ["WithdrawsResource", "AsyncWithdrawsResource"]


class WithdrawsResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> WithdrawsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/upbit-official/upbit-sdk-python#accessing-raw-response-data-eg-headers
        """
        return WithdrawsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> WithdrawsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/upbit-official/upbit-sdk-python#with_streaming_response
        """
        return WithdrawsResourceWithStreamingResponse(self)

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
    ) -> Withdraw:
        """
        Get Withdrawal

        GET /v1/withdraw

        - docs(kr): https://docs.upbit.com/kr/reference/get-withdrawal
        - docs(global): https://global-docs.upbit.com/reference/get-withdrawal

        Args:
          currency: Currency code filter. If not specified, the latest withdrawal is returned.

          txid: Transaction ID of the withdrawal to query.

              If neither uuid nor txid is provided, the latest withdrawal is returned.

          uuid: UUID of the withdrawal to query.

              If neither uuid nor txid is provided, the latest withdrawal is returned.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/v1/withdraw",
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
                    withdraw_retrieve_params.WithdrawRetrieveParams,
                ),
            ),
            cast_to=Withdraw,
        )

    def list(
        self,
        *,
        currency: str | Omit = omit,
        from_: str | Omit = omit,
        limit: int | Omit = omit,
        order_by: Literal["asc", "desc"] | Omit = omit,
        page: int | Omit = omit,
        state: Literal["WAITING", "PROCESSING", "DONE", "FAILED", "CANCELLED", "REJECTED"] | Omit = omit,
        to: str | Omit = omit,
        txids: SequenceNotStr[str] | Omit = omit,
        uuids: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncUuidCursorIDPage[Withdraw]:
        """
        List Withdrawals

        GET /v1/withdraws

        - docs(kr): https://docs.upbit.com/kr/reference/list-withdrawals
        - docs(global): https://global-docs.upbit.com/reference/list-withdrawals

        Args:
          currency: Currency code filter. If not specified, all currencies are returned.

          from_: Cursor for pagination. Enter a "uuid" from the response to retrieve "limit"
              withdrawals after that timestamp.

          limit: Number of results per request (default: 100, max: 100).

          order_by: Sort order. "desc" (newest first) or "asc" (oldest first). Default is "desc".

          page: Page number for pagination. Default is 1.

          state: Withdrawal state filter.

              - `WAITING`: Waiting
              - `PROCESSING`: Processing
              - `DONE`: Completed
              - `FAILED`: Failed
              - `CANCELLED`: Cancelled
              - `REJECTED`: Rejected

          to: Cursor for pagination. Enter a "uuid" from the response to retrieve "limit"
              withdrawals before that timestamp.

          txids: List of transaction IDs to query. Maximum 100. Cannot be used together with
              uuids.

              [Example] txids[]=txid1&txids[]=txid2

          uuids: List of UUIDs to query. Maximum 100. Cannot be used together with txids.

              [Example] uuids[]=uuid1&uuids[]=uuid2

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/v1/withdraws",
            page=SyncUuidCursorIDPage[Withdraw],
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
                    withdraw_list_params.WithdrawListParams,
                ),
            ),
            model=Withdraw,
        )

    def cancel_withdrawal(
        self,
        *,
        uuid: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Withdraw:
        """
        Cancel Withdrawal

        DELETE /v1/withdraws/coin

        - docs(kr): https://docs.upbit.com/kr/reference/cancel-withdrawal
        - docs(global): https://global-docs.upbit.com/reference/cancel-withdrawal

        Args:
          uuid: UUID of the withdrawal to cancel.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._delete(
            "/v1/withdraws/coin",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"uuid": uuid}, withdraw_cancel_withdrawal_params.WithdrawCancelWithdrawalParams),
            ),
            cast_to=Withdraw,
        )

    def create_krw_withdrawal(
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
    ) -> WithdrawCreateKrwWithdrawalResponse:
        """
        Withdraw KRW

        POST /v1/withdraws/krw

        - docs(kr): https://docs.upbit.com/kr/reference/withdraw-krw
        - docs(global): https://global-docs.upbit.com/reference/withdraw-krw

        Args:
          amount: KRW amount to withdraw.

              Must be a numeric string.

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
            "/v1/withdraws/krw",
            body=maybe_transform(
                {
                    "amount": amount,
                    "two_factor_type": two_factor_type,
                },
                withdraw_create_krw_withdrawal_params.WithdrawCreateKrwWithdrawalParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=WithdrawCreateKrwWithdrawalResponse,
        )

    def create_withdrawal(
        self,
        *,
        address: str,
        amount: str,
        currency: str,
        net_type: str,
        secondary_address: Optional[str] | Omit = omit,
        transaction_type: Literal["default", "internal"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Withdraw:
        """
        Withdraw Digital Asset

        POST /v1/withdraws/coin

        - docs(kr): https://docs.upbit.com/kr/reference/withdraw
        - docs(global): https://global-docs.upbit.com/reference/withdraw

        Args:
          address: Recipient address for digital asset withdrawal.

              Only addresses registered in the allowed withdrawal address list can be used.

          amount: Amount of the asset to withdraw.

              Must be a numeric string.

          currency: Currency code of the digital asset to withdraw.

          net_type: Check the allowed withdrawal addresses API response to find the available
              "net_type" value for each address.

          secondary_address: Secondary withdrawal address (Destination Tag, Memo, or Message). If the
              recipient address includes a secondary address, this field must be included.

          transaction_type: Withdrawal transaction type.

              - `default`: Standard withdrawal
              - `internal`: Internal (instant) withdrawal

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/v1/withdraws/coin",
            body=maybe_transform(
                {
                    "address": address,
                    "amount": amount,
                    "currency": currency,
                    "net_type": net_type,
                    "secondary_address": secondary_address,
                    "transaction_type": transaction_type,
                },
                withdraw_create_withdrawal_params.WithdrawCreateWithdrawalParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Withdraw,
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
    ) -> WithdrawListCoinAddressesResponse:
        """
        List Withdrawal Allowed Addresses

        GET /v1/withdraws/coin_addresses

        - docs(kr): https://docs.upbit.com/kr/reference/list-withdrawal-addresses
        - docs(global):
          https://global-docs.upbit.com/reference/list-withdrawal-addresses
        """
        return self._get(
            "/v1/withdraws/coin_addresses",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=WithdrawListCoinAddressesResponse,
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
    ) -> WithdrawRetrieveChanceResponse:
        """
        Get Available Withdrawal Information

        GET /v1/withdraws/chance

        - docs(kr): https://docs.upbit.com/kr/reference/available-withdrawal-information
        - docs(global):
          https://global-docs.upbit.com/reference/available-withdrawal-information

        Args:
          currency: Currency code to query withdrawal availability for.

          net_type: Blockchain network identifier for digital asset withdrawal. Required for digital
              assets.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/v1/withdraws/chance",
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
                    withdraw_retrieve_chance_params.WithdrawRetrieveChanceParams,
                ),
            ),
            cast_to=WithdrawRetrieveChanceResponse,
        )


class AsyncWithdrawsResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncWithdrawsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/upbit-official/upbit-sdk-python#accessing-raw-response-data-eg-headers
        """
        return AsyncWithdrawsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncWithdrawsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/upbit-official/upbit-sdk-python#with_streaming_response
        """
        return AsyncWithdrawsResourceWithStreamingResponse(self)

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
    ) -> Withdraw:
        """
        Get Withdrawal

        GET /v1/withdraw

        - docs(kr): https://docs.upbit.com/kr/reference/get-withdrawal
        - docs(global): https://global-docs.upbit.com/reference/get-withdrawal

        Args:
          currency: Currency code filter. If not specified, the latest withdrawal is returned.

          txid: Transaction ID of the withdrawal to query.

              If neither uuid nor txid is provided, the latest withdrawal is returned.

          uuid: UUID of the withdrawal to query.

              If neither uuid nor txid is provided, the latest withdrawal is returned.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/v1/withdraw",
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
                    withdraw_retrieve_params.WithdrawRetrieveParams,
                ),
            ),
            cast_to=Withdraw,
        )

    def list(
        self,
        *,
        currency: str | Omit = omit,
        from_: str | Omit = omit,
        limit: int | Omit = omit,
        order_by: Literal["asc", "desc"] | Omit = omit,
        page: int | Omit = omit,
        state: Literal["WAITING", "PROCESSING", "DONE", "FAILED", "CANCELLED", "REJECTED"] | Omit = omit,
        to: str | Omit = omit,
        txids: SequenceNotStr[str] | Omit = omit,
        uuids: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[Withdraw, AsyncUuidCursorIDPage[Withdraw]]:
        """
        List Withdrawals

        GET /v1/withdraws

        - docs(kr): https://docs.upbit.com/kr/reference/list-withdrawals
        - docs(global): https://global-docs.upbit.com/reference/list-withdrawals

        Args:
          currency: Currency code filter. If not specified, all currencies are returned.

          from_: Cursor for pagination. Enter a "uuid" from the response to retrieve "limit"
              withdrawals after that timestamp.

          limit: Number of results per request (default: 100, max: 100).

          order_by: Sort order. "desc" (newest first) or "asc" (oldest first). Default is "desc".

          page: Page number for pagination. Default is 1.

          state: Withdrawal state filter.

              - `WAITING`: Waiting
              - `PROCESSING`: Processing
              - `DONE`: Completed
              - `FAILED`: Failed
              - `CANCELLED`: Cancelled
              - `REJECTED`: Rejected

          to: Cursor for pagination. Enter a "uuid" from the response to retrieve "limit"
              withdrawals before that timestamp.

          txids: List of transaction IDs to query. Maximum 100. Cannot be used together with
              uuids.

              [Example] txids[]=txid1&txids[]=txid2

          uuids: List of UUIDs to query. Maximum 100. Cannot be used together with txids.

              [Example] uuids[]=uuid1&uuids[]=uuid2

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/v1/withdraws",
            page=AsyncUuidCursorIDPage[Withdraw],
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
                    withdraw_list_params.WithdrawListParams,
                ),
            ),
            model=Withdraw,
        )

    async def cancel_withdrawal(
        self,
        *,
        uuid: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Withdraw:
        """
        Cancel Withdrawal

        DELETE /v1/withdraws/coin

        - docs(kr): https://docs.upbit.com/kr/reference/cancel-withdrawal
        - docs(global): https://global-docs.upbit.com/reference/cancel-withdrawal

        Args:
          uuid: UUID of the withdrawal to cancel.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._delete(
            "/v1/withdraws/coin",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {"uuid": uuid}, withdraw_cancel_withdrawal_params.WithdrawCancelWithdrawalParams
                ),
            ),
            cast_to=Withdraw,
        )

    async def create_krw_withdrawal(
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
    ) -> WithdrawCreateKrwWithdrawalResponse:
        """
        Withdraw KRW

        POST /v1/withdraws/krw

        - docs(kr): https://docs.upbit.com/kr/reference/withdraw-krw
        - docs(global): https://global-docs.upbit.com/reference/withdraw-krw

        Args:
          amount: KRW amount to withdraw.

              Must be a numeric string.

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
            "/v1/withdraws/krw",
            body=await async_maybe_transform(
                {
                    "amount": amount,
                    "two_factor_type": two_factor_type,
                },
                withdraw_create_krw_withdrawal_params.WithdrawCreateKrwWithdrawalParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=WithdrawCreateKrwWithdrawalResponse,
        )

    async def create_withdrawal(
        self,
        *,
        address: str,
        amount: str,
        currency: str,
        net_type: str,
        secondary_address: Optional[str] | Omit = omit,
        transaction_type: Literal["default", "internal"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Withdraw:
        """
        Withdraw Digital Asset

        POST /v1/withdraws/coin

        - docs(kr): https://docs.upbit.com/kr/reference/withdraw
        - docs(global): https://global-docs.upbit.com/reference/withdraw

        Args:
          address: Recipient address for digital asset withdrawal.

              Only addresses registered in the allowed withdrawal address list can be used.

          amount: Amount of the asset to withdraw.

              Must be a numeric string.

          currency: Currency code of the digital asset to withdraw.

          net_type: Check the allowed withdrawal addresses API response to find the available
              "net_type" value for each address.

          secondary_address: Secondary withdrawal address (Destination Tag, Memo, or Message). If the
              recipient address includes a secondary address, this field must be included.

          transaction_type: Withdrawal transaction type.

              - `default`: Standard withdrawal
              - `internal`: Internal (instant) withdrawal

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/v1/withdraws/coin",
            body=await async_maybe_transform(
                {
                    "address": address,
                    "amount": amount,
                    "currency": currency,
                    "net_type": net_type,
                    "secondary_address": secondary_address,
                    "transaction_type": transaction_type,
                },
                withdraw_create_withdrawal_params.WithdrawCreateWithdrawalParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Withdraw,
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
    ) -> WithdrawListCoinAddressesResponse:
        """
        List Withdrawal Allowed Addresses

        GET /v1/withdraws/coin_addresses

        - docs(kr): https://docs.upbit.com/kr/reference/list-withdrawal-addresses
        - docs(global):
          https://global-docs.upbit.com/reference/list-withdrawal-addresses
        """
        return await self._get(
            "/v1/withdraws/coin_addresses",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=WithdrawListCoinAddressesResponse,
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
    ) -> WithdrawRetrieveChanceResponse:
        """
        Get Available Withdrawal Information

        GET /v1/withdraws/chance

        - docs(kr): https://docs.upbit.com/kr/reference/available-withdrawal-information
        - docs(global):
          https://global-docs.upbit.com/reference/available-withdrawal-information

        Args:
          currency: Currency code to query withdrawal availability for.

          net_type: Blockchain network identifier for digital asset withdrawal. Required for digital
              assets.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/v1/withdraws/chance",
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
                    withdraw_retrieve_chance_params.WithdrawRetrieveChanceParams,
                ),
            ),
            cast_to=WithdrawRetrieveChanceResponse,
        )


class WithdrawsResourceWithRawResponse:
    def __init__(self, withdraws: WithdrawsResource) -> None:
        self._withdraws = withdraws

        self.retrieve = to_raw_response_wrapper(
            withdraws.retrieve,
        )
        self.list = to_raw_response_wrapper(
            withdraws.list,
        )
        self.cancel_withdrawal = to_raw_response_wrapper(
            withdraws.cancel_withdrawal,
        )
        self.create_krw_withdrawal = to_raw_response_wrapper(
            withdraws.create_krw_withdrawal,
        )
        self.create_withdrawal = to_raw_response_wrapper(
            withdraws.create_withdrawal,
        )
        self.list_coin_addresses = to_raw_response_wrapper(
            withdraws.list_coin_addresses,
        )
        self.retrieve_chance = to_raw_response_wrapper(
            withdraws.retrieve_chance,
        )


class AsyncWithdrawsResourceWithRawResponse:
    def __init__(self, withdraws: AsyncWithdrawsResource) -> None:
        self._withdraws = withdraws

        self.retrieve = async_to_raw_response_wrapper(
            withdraws.retrieve,
        )
        self.list = async_to_raw_response_wrapper(
            withdraws.list,
        )
        self.cancel_withdrawal = async_to_raw_response_wrapper(
            withdraws.cancel_withdrawal,
        )
        self.create_krw_withdrawal = async_to_raw_response_wrapper(
            withdraws.create_krw_withdrawal,
        )
        self.create_withdrawal = async_to_raw_response_wrapper(
            withdraws.create_withdrawal,
        )
        self.list_coin_addresses = async_to_raw_response_wrapper(
            withdraws.list_coin_addresses,
        )
        self.retrieve_chance = async_to_raw_response_wrapper(
            withdraws.retrieve_chance,
        )


class WithdrawsResourceWithStreamingResponse:
    def __init__(self, withdraws: WithdrawsResource) -> None:
        self._withdraws = withdraws

        self.retrieve = to_streamed_response_wrapper(
            withdraws.retrieve,
        )
        self.list = to_streamed_response_wrapper(
            withdraws.list,
        )
        self.cancel_withdrawal = to_streamed_response_wrapper(
            withdraws.cancel_withdrawal,
        )
        self.create_krw_withdrawal = to_streamed_response_wrapper(
            withdraws.create_krw_withdrawal,
        )
        self.create_withdrawal = to_streamed_response_wrapper(
            withdraws.create_withdrawal,
        )
        self.list_coin_addresses = to_streamed_response_wrapper(
            withdraws.list_coin_addresses,
        )
        self.retrieve_chance = to_streamed_response_wrapper(
            withdraws.retrieve_chance,
        )


class AsyncWithdrawsResourceWithStreamingResponse:
    def __init__(self, withdraws: AsyncWithdrawsResource) -> None:
        self._withdraws = withdraws

        self.retrieve = async_to_streamed_response_wrapper(
            withdraws.retrieve,
        )
        self.list = async_to_streamed_response_wrapper(
            withdraws.list,
        )
        self.cancel_withdrawal = async_to_streamed_response_wrapper(
            withdraws.cancel_withdrawal,
        )
        self.create_krw_withdrawal = async_to_streamed_response_wrapper(
            withdraws.create_krw_withdrawal,
        )
        self.create_withdrawal = async_to_streamed_response_wrapper(
            withdraws.create_withdrawal,
        )
        self.list_coin_addresses = async_to_streamed_response_wrapper(
            withdraws.list_coin_addresses,
        )
        self.retrieve_chance = async_to_streamed_response_wrapper(
            withdraws.retrieve_chance,
        )
