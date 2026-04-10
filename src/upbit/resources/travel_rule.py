
from __future__ import annotations

import httpx

from ..types import travel_rule_verify_deposit_by_txid_params, travel_rule_verify_deposit_by_uuid_params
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
from ..types.verification_result import VerificationResult
from ..types.travel_rule_list_vasps_response import TravelRuleListVaspsResponse

__all__ = ["TravelRuleResource", "AsyncTravelRuleResource"]


class TravelRuleResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> TravelRuleResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/upbit-official/upbit-sdk-python#accessing-raw-response-data-eg-headers
        """
        return TravelRuleResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> TravelRuleResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/upbit-official/upbit-sdk-python#with_streaming_response
        """
        return TravelRuleResourceWithStreamingResponse(self)

    def list_vasps(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TravelRuleListVaspsResponse:
        """
        List Travel Rule Supporting VASPs

        GET /v1/travel_rule/vasps

        - docs(kr): https://docs.upbit.com/kr/reference/list-travelrule-vasps
        - docs(global): https://global-docs.upbit.com/reference/list-travelrule-vasps
        """
        return self._get(
            "/v1/travel_rule/vasps",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=TravelRuleListVaspsResponse,
        )

    def verify_deposit_by_txid(
        self,
        *,
        currency: str,
        net_type: str,
        txid: str,
        vasp_uuid: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> VerificationResult:
        """
        Verify Travel Rule by Deposit TxID

        POST /v1/travel_rule/deposit/txid

        - docs(kr): https://docs.upbit.com/kr/reference/verify-travelrule-by-txid
        - docs(global):
          https://global-docs.upbit.com/reference/verify-travelrule-by-txid

        Args:
          currency: Currency code to be queried.

          net_type: Blockchain network identifier for deposit/withdrawal of digital assets. Used as
              a filter parameter to specify the network.

          txid: Transaction ID of the deposit to be verified.

          vasp_uuid: Unique identifier (UUID) of the counterparty exchange from which the asset was
              withdrawn.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/v1/travel_rule/deposit/txid",
            body=maybe_transform(
                {
                    "currency": currency,
                    "net_type": net_type,
                    "txid": txid,
                    "vasp_uuid": vasp_uuid,
                },
                travel_rule_verify_deposit_by_txid_params.TravelRuleVerifyDepositByTxidParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=VerificationResult,
        )

    def verify_deposit_by_uuid(
        self,
        *,
        deposit_uuid: str,
        vasp_uuid: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> VerificationResult:
        """
        Verify Travel Rule by Deposit UUID

        POST /v1/travel_rule/deposit/uuid

        - docs(kr): https://docs.upbit.com/kr/reference/verify-travelrule-by-uuid
        - docs(global):
          https://global-docs.upbit.com/reference/verify-travelrule-by-uuid

        Args:
          deposit_uuid: Unique identifier (UUID) for the deposit to verify.

          vasp_uuid: Unique identifier (UUID) of the counterparty exchange from which the asset was
              withdrawn.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/v1/travel_rule/deposit/uuid",
            body=maybe_transform(
                {
                    "deposit_uuid": deposit_uuid,
                    "vasp_uuid": vasp_uuid,
                },
                travel_rule_verify_deposit_by_uuid_params.TravelRuleVerifyDepositByUuidParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=VerificationResult,
        )


class AsyncTravelRuleResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncTravelRuleResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/upbit-official/upbit-sdk-python#accessing-raw-response-data-eg-headers
        """
        return AsyncTravelRuleResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncTravelRuleResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/upbit-official/upbit-sdk-python#with_streaming_response
        """
        return AsyncTravelRuleResourceWithStreamingResponse(self)

    async def list_vasps(
        self,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> TravelRuleListVaspsResponse:
        """
        List Travel Rule Supporting VASPs

        GET /v1/travel_rule/vasps

        - docs(kr): https://docs.upbit.com/kr/reference/list-travelrule-vasps
        - docs(global): https://global-docs.upbit.com/reference/list-travelrule-vasps
        """
        return await self._get(
            "/v1/travel_rule/vasps",
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=TravelRuleListVaspsResponse,
        )

    async def verify_deposit_by_txid(
        self,
        *,
        currency: str,
        net_type: str,
        txid: str,
        vasp_uuid: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> VerificationResult:
        """
        Verify Travel Rule by Deposit TxID

        POST /v1/travel_rule/deposit/txid

        - docs(kr): https://docs.upbit.com/kr/reference/verify-travelrule-by-txid
        - docs(global):
          https://global-docs.upbit.com/reference/verify-travelrule-by-txid

        Args:
          currency: Currency code to be queried.

          net_type: Blockchain network identifier for deposit/withdrawal of digital assets. Used as
              a filter parameter to specify the network.

          txid: Transaction ID of the deposit to be verified.

          vasp_uuid: Unique identifier (UUID) of the counterparty exchange from which the asset was
              withdrawn.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/v1/travel_rule/deposit/txid",
            body=await async_maybe_transform(
                {
                    "currency": currency,
                    "net_type": net_type,
                    "txid": txid,
                    "vasp_uuid": vasp_uuid,
                },
                travel_rule_verify_deposit_by_txid_params.TravelRuleVerifyDepositByTxidParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=VerificationResult,
        )

    async def verify_deposit_by_uuid(
        self,
        *,
        deposit_uuid: str,
        vasp_uuid: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> VerificationResult:
        """
        Verify Travel Rule by Deposit UUID

        POST /v1/travel_rule/deposit/uuid

        - docs(kr): https://docs.upbit.com/kr/reference/verify-travelrule-by-uuid
        - docs(global):
          https://global-docs.upbit.com/reference/verify-travelrule-by-uuid

        Args:
          deposit_uuid: Unique identifier (UUID) for the deposit to verify.

          vasp_uuid: Unique identifier (UUID) of the counterparty exchange from which the asset was
              withdrawn.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/v1/travel_rule/deposit/uuid",
            body=await async_maybe_transform(
                {
                    "deposit_uuid": deposit_uuid,
                    "vasp_uuid": vasp_uuid,
                },
                travel_rule_verify_deposit_by_uuid_params.TravelRuleVerifyDepositByUuidParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=VerificationResult,
        )


class TravelRuleResourceWithRawResponse:
    def __init__(self, travel_rule: TravelRuleResource) -> None:
        self._travel_rule = travel_rule

        self.list_vasps = to_raw_response_wrapper(
            travel_rule.list_vasps,
        )
        self.verify_deposit_by_txid = to_raw_response_wrapper(
            travel_rule.verify_deposit_by_txid,
        )
        self.verify_deposit_by_uuid = to_raw_response_wrapper(
            travel_rule.verify_deposit_by_uuid,
        )


class AsyncTravelRuleResourceWithRawResponse:
    def __init__(self, travel_rule: AsyncTravelRuleResource) -> None:
        self._travel_rule = travel_rule

        self.list_vasps = async_to_raw_response_wrapper(
            travel_rule.list_vasps,
        )
        self.verify_deposit_by_txid = async_to_raw_response_wrapper(
            travel_rule.verify_deposit_by_txid,
        )
        self.verify_deposit_by_uuid = async_to_raw_response_wrapper(
            travel_rule.verify_deposit_by_uuid,
        )


class TravelRuleResourceWithStreamingResponse:
    def __init__(self, travel_rule: TravelRuleResource) -> None:
        self._travel_rule = travel_rule

        self.list_vasps = to_streamed_response_wrapper(
            travel_rule.list_vasps,
        )
        self.verify_deposit_by_txid = to_streamed_response_wrapper(
            travel_rule.verify_deposit_by_txid,
        )
        self.verify_deposit_by_uuid = to_streamed_response_wrapper(
            travel_rule.verify_deposit_by_uuid,
        )


class AsyncTravelRuleResourceWithStreamingResponse:
    def __init__(self, travel_rule: AsyncTravelRuleResource) -> None:
        self._travel_rule = travel_rule

        self.list_vasps = async_to_streamed_response_wrapper(
            travel_rule.list_vasps,
        )
        self.verify_deposit_by_txid = async_to_streamed_response_wrapper(
            travel_rule.verify_deposit_by_txid,
        )
        self.verify_deposit_by_uuid = async_to_streamed_response_wrapper(
            travel_rule.verify_deposit_by_uuid,
        )
