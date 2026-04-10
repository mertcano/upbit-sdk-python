
from __future__ import annotations

from typing import List
from typing_extensions import Literal

import httpx

from ..types import (
    SideEnum,
    OrdTypeEnum,
    SmpTypeEnum,
    OpenOrderState,
    TimeInForceEnum,
    ClosedOrderState,
    order_cancel_params,
    order_create_params,
    order_retrieve_params,
    order_list_open_params,
    order_cancel_open_params,
    order_list_closed_params,
    order_test_create_params,
    order_list_by_uuids_params,
    order_cancel_and_new_params,
    order_cancel_by_uuids_params,
    order_retrieve_chance_params,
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
from ..pagination import SyncPageNumberPage, AsyncPageNumberPage
from ..types.order import Order
from .._base_client import AsyncPaginator, make_request_options
from ..types.side_enum import SideEnum
from ..types.ord_type_enum import OrdTypeEnum
from ..types.smp_type_enum import SmpTypeEnum
from ..types.open_order_state import OpenOrderState
from ..types.closed_order_state import ClosedOrderState
from ..types.time_in_force_enum import TimeInForceEnum
from ..types.batch_cancel_result import BatchCancelResult
from ..types.order_list_closed_response import OrderListClosedResponse
from ..types.order_list_by_uuids_response import OrderListByUuidsResponse
from ..types.order_retrieve_chance_response import OrderRetrieveChanceResponse

__all__ = ["OrdersResource", "AsyncOrdersResource"]


class OrdersResource(SyncAPIResource):
    @cached_property
    def with_raw_response(self) -> OrdersResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/upbit-official/upbit-sdk-python#accessing-raw-response-data-eg-headers
        """
        return OrdersResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> OrdersResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/upbit-official/upbit-sdk-python#with_streaming_response
        """
        return OrdersResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        market: str,
        ord_type: OrdTypeEnum,
        side: SideEnum,
        identifier: str | Omit = omit,
        price: str | Omit = omit,
        smp_type: SmpTypeEnum | Omit = omit,
        time_in_force: TimeInForceEnum | Omit = omit,
        volume: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Order:
        """
        Create Order

        POST /v1/orders

        - docs(kr): https://docs.upbit.com/kr/reference/new-order
        - docs(global): https://global-docs.upbit.com/reference/new-order

        Order parameter rules by `ord_type`:

        - `limit`: requires both `price` and `volume`. Optional: `time_in_force` (`ioc`,
          `fok`, `post_only`) and `smp_type`. Note: `post_only` cannot be used with
          `smp_type`.

        - `price` (market buy): requires `price`, and `volume` must be omitted.

        - `market` (market sell): requires `volume`, and `price` must be omitted.

        - `best`: `time_in_force` is required (`ioc` or `fok`).
          - `side=bid`: requires `price`, and `volume` must be omitted.
          - `side=ask`: requires `volume`, and `price` must be omitted.

        Args:
          market: Target trading pair for the order.

          ord_type: Order type

          side: Order direction (ask=sell, bid=buy)

          identifier: Client-assigned order identifier.

          price: Order price or total amount.

          smp_type: Self-Match Prevention (SMP) mode

          time_in_force: Time in force condition

          volume: Order volume.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/v1/orders",
            body=maybe_transform(
                {
                    "market": market,
                    "ord_type": ord_type,
                    "side": side,
                    "identifier": identifier,
                    "price": price,
                    "smp_type": smp_type,
                    "time_in_force": time_in_force,
                    "volume": volume,
                },
                order_create_params.OrderCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Order,
        )

    def retrieve(
        self,
        *,
        identifier: str | Omit = omit,
        uuid: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Order:
        """
        Get Order

        GET /v1/order

        - docs(kr): https://docs.upbit.com/kr/reference/get-order
        - docs(global): https://global-docs.upbit.com/reference/get-order

        **Required (one of):** `uuid` or `identifier` must be provided.

        Args:
          identifier: Client-assigned identifier of the order to query.

              Used when querying by the identifier assigned at order creation.

          uuid: UUID of the order to query.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/v1/order",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "identifier": identifier,
                        "uuid": uuid,
                    },
                    order_retrieve_params.OrderRetrieveParams,
                ),
            ),
            cast_to=Order,
        )

    def cancel(
        self,
        *,
        identifier: str | Omit = omit,
        uuid: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Order:
        """
        Cancel Order

        DELETE /v1/order

        - docs(kr): https://docs.upbit.com/kr/reference/cancel-order
        - docs(global): https://global-docs.upbit.com/reference/cancel-order

        **Required (one of):** `uuid` or `identifier` must be provided.

        Args:
          identifier: Client-assigned identifier of the order to cancel.

              Used when cancelling by the identifier assigned at order creation.

          uuid: UUID of the order to cancel.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._delete(
            "/v1/order",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "identifier": identifier,
                        "uuid": uuid,
                    },
                    order_cancel_params.OrderCancelParams,
                ),
            ),
            cast_to=Order,
        )

    def cancel_and_new(
        self,
        *,
        new_ord_type: OrdTypeEnum,
        new_identifier: str | Omit = omit,
        new_price: str | Omit = omit,
        new_smp_type: SmpTypeEnum | Omit = omit,
        new_time_in_force: TimeInForceEnum | Omit = omit,
        new_volume: str | Omit = omit,
        prev_order_identifier: str | Omit = omit,
        prev_order_uuid: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Order:
        """
        Cancel and New Order

        POST /v1/orders/cancel_and_new

        - docs(kr): https://docs.upbit.com/kr/reference/cancel-and-new-order
        - docs(global): https://global-docs.upbit.com/reference/cancel-and-new-order

        Args:
          new_ord_type: Order type

          new_identifier: Client-assigned identifier for the new order.

          new_price: Price or total amount for the new order.

          new_smp_type: Self-Match Prevention (SMP) mode

          new_time_in_force: Time in force condition

          new_volume: Volume for the new order.

          prev_order_identifier: Client-assigned identifier of the order to cancel.

          prev_order_uuid: UUID of the order to cancel.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/v1/orders/cancel_and_new",
            body=maybe_transform(
                {
                    "new_ord_type": new_ord_type,
                    "new_identifier": new_identifier,
                    "new_price": new_price,
                    "new_smp_type": new_smp_type,
                    "new_time_in_force": new_time_in_force,
                    "new_volume": new_volume,
                    "prev_order_identifier": prev_order_identifier,
                    "prev_order_uuid": prev_order_uuid,
                },
                order_cancel_and_new_params.OrderCancelAndNewParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Order,
        )

    def cancel_by_uuids(
        self,
        *,
        identifiers: SequenceNotStr[str] | Omit = omit,
        uuids: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BatchCancelResult:
        """
        Cancel Orders by IDs

        DELETE /v1/orders/uuids

        - docs(kr): https://docs.upbit.com/kr/reference/cancel-orders-by-ids
        - docs(global): https://global-docs.upbit.com/reference/cancel-orders-by-ids

        **Required (one of):** `uuids` or `identifiers` must be provided.

        Args:
          identifiers: List of client-assigned identifiers of orders to cancel. Maximum 20 orders.

              [Example] identifiers[]=id1&identifiers[]=id2…

          uuids: List of UUIDs of orders to cancel. Maximum 20 orders.

              [Example] uuids[]=uuid1&uuids[]=uuid2…

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._delete(
            "/v1/orders/uuids",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "identifiers": identifiers,
                        "uuids": uuids,
                    },
                    order_cancel_by_uuids_params.OrderCancelByUuidsParams,
                ),
            ),
            cast_to=BatchCancelResult,
        )

    def cancel_open(
        self,
        *,
        cancel_side: Literal["bid", "ask", "all"] | Omit = omit,
        count: int | Omit = omit,
        excluded_pairs: str | Omit = omit,
        order_by: Literal["asc", "desc"] | Omit = omit,
        pairs: str | Omit = omit,
        quote_currencies: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BatchCancelResult:
        """
        Batch Cancel Orders

        DELETE /v1/orders/open

        - docs(kr): https://docs.upbit.com/kr/reference/batch-cancel-orders
        - docs(global): https://global-docs.upbit.com/reference/batch-cancel-orders

        Args:
          cancel_side: Side filter. "all" (both), "ask" (sell only), "bid" (buy only).

          count: Maximum number of orders to cancel. Max 300, default 20.

          excluded_pairs: Trading pair exclusion filter. Cancels all open orders except those for the
              specified pairs. Up to 20 pairs, comma-separated.

              [Example] excluded_pairs=KRW-BTC,KRW-ETH

          order_by: Sort order for determining which orders to cancel. "desc" (newest first) or
              "asc" (oldest first). Default is "desc".

          pairs: Trading pair filter. Cancels open orders only for the specified pairs. Up to 20
              pairs, comma-separated.

              [Example] pairs=KRW-BTC,KRW-ETH

          quote_currencies: Quote currency filter (KRW, BTC, USDT). Cancels all open orders in markets with
              the specified quote currency.

              [Example] "KRW" cancels all open orders in the KRW market.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._delete(
            "/v1/orders/open",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "cancel_side": cancel_side,
                        "count": count,
                        "excluded_pairs": excluded_pairs,
                        "order_by": order_by,
                        "pairs": pairs,
                        "quote_currencies": quote_currencies,
                    },
                    order_cancel_open_params.OrderCancelOpenParams,
                ),
            ),
            cast_to=BatchCancelResult,
        )

    def list_by_uuids(
        self,
        *,
        identifiers: SequenceNotStr[str] | Omit = omit,
        market: str | Omit = omit,
        order_by: Literal["asc", "desc"] | Omit = omit,
        uuids: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> OrderListByUuidsResponse:
        """
        List Orders by IDs

        GET /v1/orders/uuids

        - docs(kr): https://docs.upbit.com/kr/reference/list-orders-by-ids
        - docs(global): https://global-docs.upbit.com/reference/list-orders-by-ids

        **Required (one of):** `uuids` or `identifiers` must be provided.

        Args:
          identifiers: List of client-assigned identifiers of orders to query. Maximum 100 orders.

              [Example] identifiers[]=id1&identifiers[]=id2…

          market: Trading pair to filter by.

          order_by: Sort order. "desc" (newest first) or "asc" (oldest first). Default is "desc".

          uuids: List of UUIDs of orders to query. Maximum 100 orders.

              [Example] uuids[]=uuid1&uuids[]=uuid2…

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/v1/orders/uuids",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "identifiers": identifiers,
                        "market": market,
                        "order_by": order_by,
                        "uuids": uuids,
                    },
                    order_list_by_uuids_params.OrderListByUuidsParams,
                ),
            ),
            cast_to=OrderListByUuidsResponse,
        )

    def list_closed(
        self,
        *,
        end_time: str | Omit = omit,
        limit: int | Omit = omit,
        market: str | Omit = omit,
        order_by: Literal["asc", "desc"] | Omit = omit,
        start_time: str | Omit = omit,
        state: ClosedOrderState | Omit = omit,
        states: List[ClosedOrderState] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> OrderListClosedResponse:
        """
        List Closed Orders

        GET /v1/orders/closed

        - docs(kr): https://docs.upbit.com/kr/reference/list-closed-orders
        - docs(global): https://global-docs.upbit.com/reference/list-closed-orders

        Args:
          end_time: End time of the query range. Max range is 7 days.

              - If only "end_time" is given, the range is 7 days before it.

              Format: ISO 8601 (2025-06-24T13:56:53+09:00) or millisecond timestamp
              (1750741013000)

          limit: Number of results per request (default: 100, max: 1,000).

          market: Trading pair to filter by.

          order_by: Sort order. "desc" (newest first) or "asc" (oldest first). Default is "desc".

          start_time: Start time of the query range. Max range is 7 days.

              - If only "start_time" is given, the range is 7 days after it.
              - If neither is given, the default is the past 7 days.

              Format: ISO 8601 (2025-06-24T13:56:53+09:00) or millisecond timestamp
              (1750741013000)

          state: Closed order state

          states: Order state filter (array form). "done" or "cancel". Default returns all states.

              [Example] states[]=done&states[]=cancel

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/v1/orders/closed",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "end_time": end_time,
                        "limit": limit,
                        "market": market,
                        "order_by": order_by,
                        "start_time": start_time,
                        "state": state,
                        "states": states,
                    },
                    order_list_closed_params.OrderListClosedParams,
                ),
            ),
            cast_to=OrderListClosedResponse,
        )

    def list_open(
        self,
        *,
        limit: int | Omit = omit,
        market: str | Omit = omit,
        order_by: Literal["asc", "desc"] | Omit = omit,
        page: int | Omit = omit,
        state: OpenOrderState | Omit = omit,
        states: List[OpenOrderState] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncPageNumberPage[Order]:
        """
        List Open Orders

        GET /v1/orders/open

        - docs(kr): https://docs.upbit.com/kr/reference/list-open-orders
        - docs(global): https://global-docs.upbit.com/reference/list-open-orders

        Args:
          limit: Number of results per request (default: 100, max: 100).

          market: Trading pair to filter by.

          order_by: Sort order. "desc" (newest first) or "asc" (oldest first). Default is "desc".

          page: Page number for pagination. Default is 1.

          state: Open order state

          states: Order state filter (array form). "wait" or "watch". Default is ["wait"].

              [Example] states[]=wait&states[]=watch

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/v1/orders/open",
            page=SyncPageNumberPage[Order],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "limit": limit,
                        "market": market,
                        "order_by": order_by,
                        "page": page,
                        "state": state,
                        "states": states,
                    },
                    order_list_open_params.OrderListOpenParams,
                ),
            ),
            model=Order,
        )

    def retrieve_chance(
        self,
        *,
        market: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> OrderRetrieveChanceResponse:
        """
        Get Available Order Info

        GET /v1/orders/chance

        - docs(kr): https://docs.upbit.com/kr/reference/available-order-information
        - docs(global):
          https://global-docs.upbit.com/reference/available-order-information

        Args:
          market: Trading pair to query.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/v1/orders/chance",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"market": market}, order_retrieve_chance_params.OrderRetrieveChanceParams),
            ),
            cast_to=OrderRetrieveChanceResponse,
        )

    def test_create(
        self,
        *,
        market: str,
        side: SideEnum,
        identifier: str | Omit = omit,
        ord_type: OrdTypeEnum | Omit = omit,
        price: str | Omit = omit,
        smp_type: SmpTypeEnum | Omit = omit,
        time_in_force: TimeInForceEnum | Omit = omit,
        volume: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Order:
        """
        Test Order Creation

        POST /v1/orders/test

        - docs(kr): https://docs.upbit.com/kr/reference/test-order
        - docs(global): https://global-docs.upbit.com/reference/test-order

        Order parameter rules by `ord_type`:

        - `limit`: requires both `price` and `volume`. Optional: `time_in_force` (`ioc`,
          `fok`, `post_only`) and `smp_type`. Note: `post_only` cannot be used with
          `smp_type`.

        - `price` (market buy): requires `price`, and `volume` must be omitted.

        - `market` (market sell): requires `volume`, and `price` must be omitted.

        - `best`: `time_in_force` is required (`ioc` or `fok`).
          - `side=bid`: requires `price`, and `volume` must be omitted.
          - `side=ask`: requires `volume`, and `price` must be omitted.

        Args:
          market: Target trading pair for the order.

          side: Order direction (ask=sell, bid=buy)

          identifier: Client-assigned order identifier.

          ord_type: Order type

          price: Order price or total amount.

          smp_type: Self-Match Prevention (SMP) mode

          time_in_force: Time in force condition

          volume: Order volume.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/v1/orders/test",
            body=maybe_transform(
                {
                    "market": market,
                    "side": side,
                    "identifier": identifier,
                    "ord_type": ord_type,
                    "price": price,
                    "smp_type": smp_type,
                    "time_in_force": time_in_force,
                    "volume": volume,
                },
                order_test_create_params.OrderTestCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Order,
        )


class AsyncOrdersResource(AsyncAPIResource):
    @cached_property
    def with_raw_response(self) -> AsyncOrdersResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/upbit-official/upbit-sdk-python#accessing-raw-response-data-eg-headers
        """
        return AsyncOrdersResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncOrdersResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/upbit-official/upbit-sdk-python#with_streaming_response
        """
        return AsyncOrdersResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        market: str,
        ord_type: OrdTypeEnum,
        side: SideEnum,
        identifier: str | Omit = omit,
        price: str | Omit = omit,
        smp_type: SmpTypeEnum | Omit = omit,
        time_in_force: TimeInForceEnum | Omit = omit,
        volume: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Order:
        """
        Create Order

        POST /v1/orders

        - docs(kr): https://docs.upbit.com/kr/reference/new-order
        - docs(global): https://global-docs.upbit.com/reference/new-order

        Order parameter rules by `ord_type`:

        - `limit`: requires both `price` and `volume`. Optional: `time_in_force` (`ioc`,
          `fok`, `post_only`) and `smp_type`. Note: `post_only` cannot be used with
          `smp_type`.

        - `price` (market buy): requires `price`, and `volume` must be omitted.

        - `market` (market sell): requires `volume`, and `price` must be omitted.

        - `best`: `time_in_force` is required (`ioc` or `fok`).
          - `side=bid`: requires `price`, and `volume` must be omitted.
          - `side=ask`: requires `volume`, and `price` must be omitted.

        Args:
          market: Target trading pair for the order.

          ord_type: Order type

          side: Order direction (ask=sell, bid=buy)

          identifier: Client-assigned order identifier.

          price: Order price or total amount.

          smp_type: Self-Match Prevention (SMP) mode

          time_in_force: Time in force condition

          volume: Order volume.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/v1/orders",
            body=await async_maybe_transform(
                {
                    "market": market,
                    "ord_type": ord_type,
                    "side": side,
                    "identifier": identifier,
                    "price": price,
                    "smp_type": smp_type,
                    "time_in_force": time_in_force,
                    "volume": volume,
                },
                order_create_params.OrderCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Order,
        )

    async def retrieve(
        self,
        *,
        identifier: str | Omit = omit,
        uuid: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Order:
        """
        Get Order

        GET /v1/order

        - docs(kr): https://docs.upbit.com/kr/reference/get-order
        - docs(global): https://global-docs.upbit.com/reference/get-order

        **Required (one of):** `uuid` or `identifier` must be provided.

        Args:
          identifier: Client-assigned identifier of the order to query.

              Used when querying by the identifier assigned at order creation.

          uuid: UUID of the order to query.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/v1/order",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "identifier": identifier,
                        "uuid": uuid,
                    },
                    order_retrieve_params.OrderRetrieveParams,
                ),
            ),
            cast_to=Order,
        )

    async def cancel(
        self,
        *,
        identifier: str | Omit = omit,
        uuid: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Order:
        """
        Cancel Order

        DELETE /v1/order

        - docs(kr): https://docs.upbit.com/kr/reference/cancel-order
        - docs(global): https://global-docs.upbit.com/reference/cancel-order

        **Required (one of):** `uuid` or `identifier` must be provided.

        Args:
          identifier: Client-assigned identifier of the order to cancel.

              Used when cancelling by the identifier assigned at order creation.

          uuid: UUID of the order to cancel.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._delete(
            "/v1/order",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "identifier": identifier,
                        "uuid": uuid,
                    },
                    order_cancel_params.OrderCancelParams,
                ),
            ),
            cast_to=Order,
        )

    async def cancel_and_new(
        self,
        *,
        new_ord_type: OrdTypeEnum,
        new_identifier: str | Omit = omit,
        new_price: str | Omit = omit,
        new_smp_type: SmpTypeEnum | Omit = omit,
        new_time_in_force: TimeInForceEnum | Omit = omit,
        new_volume: str | Omit = omit,
        prev_order_identifier: str | Omit = omit,
        prev_order_uuid: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Order:
        """
        Cancel and New Order

        POST /v1/orders/cancel_and_new

        - docs(kr): https://docs.upbit.com/kr/reference/cancel-and-new-order
        - docs(global): https://global-docs.upbit.com/reference/cancel-and-new-order

        Args:
          new_ord_type: Order type

          new_identifier: Client-assigned identifier for the new order.

          new_price: Price or total amount for the new order.

          new_smp_type: Self-Match Prevention (SMP) mode

          new_time_in_force: Time in force condition

          new_volume: Volume for the new order.

          prev_order_identifier: Client-assigned identifier of the order to cancel.

          prev_order_uuid: UUID of the order to cancel.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/v1/orders/cancel_and_new",
            body=await async_maybe_transform(
                {
                    "new_ord_type": new_ord_type,
                    "new_identifier": new_identifier,
                    "new_price": new_price,
                    "new_smp_type": new_smp_type,
                    "new_time_in_force": new_time_in_force,
                    "new_volume": new_volume,
                    "prev_order_identifier": prev_order_identifier,
                    "prev_order_uuid": prev_order_uuid,
                },
                order_cancel_and_new_params.OrderCancelAndNewParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Order,
        )

    async def cancel_by_uuids(
        self,
        *,
        identifiers: SequenceNotStr[str] | Omit = omit,
        uuids: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BatchCancelResult:
        """
        Cancel Orders by IDs

        DELETE /v1/orders/uuids

        - docs(kr): https://docs.upbit.com/kr/reference/cancel-orders-by-ids
        - docs(global): https://global-docs.upbit.com/reference/cancel-orders-by-ids

        **Required (one of):** `uuids` or `identifiers` must be provided.

        Args:
          identifiers: List of client-assigned identifiers of orders to cancel. Maximum 20 orders.

              [Example] identifiers[]=id1&identifiers[]=id2…

          uuids: List of UUIDs of orders to cancel. Maximum 20 orders.

              [Example] uuids[]=uuid1&uuids[]=uuid2…

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._delete(
            "/v1/orders/uuids",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "identifiers": identifiers,
                        "uuids": uuids,
                    },
                    order_cancel_by_uuids_params.OrderCancelByUuidsParams,
                ),
            ),
            cast_to=BatchCancelResult,
        )

    async def cancel_open(
        self,
        *,
        cancel_side: Literal["bid", "ask", "all"] | Omit = omit,
        count: int | Omit = omit,
        excluded_pairs: str | Omit = omit,
        order_by: Literal["asc", "desc"] | Omit = omit,
        pairs: str | Omit = omit,
        quote_currencies: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> BatchCancelResult:
        """
        Batch Cancel Orders

        DELETE /v1/orders/open

        - docs(kr): https://docs.upbit.com/kr/reference/batch-cancel-orders
        - docs(global): https://global-docs.upbit.com/reference/batch-cancel-orders

        Args:
          cancel_side: Side filter. "all" (both), "ask" (sell only), "bid" (buy only).

          count: Maximum number of orders to cancel. Max 300, default 20.

          excluded_pairs: Trading pair exclusion filter. Cancels all open orders except those for the
              specified pairs. Up to 20 pairs, comma-separated.

              [Example] excluded_pairs=KRW-BTC,KRW-ETH

          order_by: Sort order for determining which orders to cancel. "desc" (newest first) or
              "asc" (oldest first). Default is "desc".

          pairs: Trading pair filter. Cancels open orders only for the specified pairs. Up to 20
              pairs, comma-separated.

              [Example] pairs=KRW-BTC,KRW-ETH

          quote_currencies: Quote currency filter (KRW, BTC, USDT). Cancels all open orders in markets with
              the specified quote currency.

              [Example] "KRW" cancels all open orders in the KRW market.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._delete(
            "/v1/orders/open",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "cancel_side": cancel_side,
                        "count": count,
                        "excluded_pairs": excluded_pairs,
                        "order_by": order_by,
                        "pairs": pairs,
                        "quote_currencies": quote_currencies,
                    },
                    order_cancel_open_params.OrderCancelOpenParams,
                ),
            ),
            cast_to=BatchCancelResult,
        )

    async def list_by_uuids(
        self,
        *,
        identifiers: SequenceNotStr[str] | Omit = omit,
        market: str | Omit = omit,
        order_by: Literal["asc", "desc"] | Omit = omit,
        uuids: SequenceNotStr[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> OrderListByUuidsResponse:
        """
        List Orders by IDs

        GET /v1/orders/uuids

        - docs(kr): https://docs.upbit.com/kr/reference/list-orders-by-ids
        - docs(global): https://global-docs.upbit.com/reference/list-orders-by-ids

        **Required (one of):** `uuids` or `identifiers` must be provided.

        Args:
          identifiers: List of client-assigned identifiers of orders to query. Maximum 100 orders.

              [Example] identifiers[]=id1&identifiers[]=id2…

          market: Trading pair to filter by.

          order_by: Sort order. "desc" (newest first) or "asc" (oldest first). Default is "desc".

          uuids: List of UUIDs of orders to query. Maximum 100 orders.

              [Example] uuids[]=uuid1&uuids[]=uuid2…

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/v1/orders/uuids",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "identifiers": identifiers,
                        "market": market,
                        "order_by": order_by,
                        "uuids": uuids,
                    },
                    order_list_by_uuids_params.OrderListByUuidsParams,
                ),
            ),
            cast_to=OrderListByUuidsResponse,
        )

    async def list_closed(
        self,
        *,
        end_time: str | Omit = omit,
        limit: int | Omit = omit,
        market: str | Omit = omit,
        order_by: Literal["asc", "desc"] | Omit = omit,
        start_time: str | Omit = omit,
        state: ClosedOrderState | Omit = omit,
        states: List[ClosedOrderState] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> OrderListClosedResponse:
        """
        List Closed Orders

        GET /v1/orders/closed

        - docs(kr): https://docs.upbit.com/kr/reference/list-closed-orders
        - docs(global): https://global-docs.upbit.com/reference/list-closed-orders

        Args:
          end_time: End time of the query range. Max range is 7 days.

              - If only "end_time" is given, the range is 7 days before it.

              Format: ISO 8601 (2025-06-24T13:56:53+09:00) or millisecond timestamp
              (1750741013000)

          limit: Number of results per request (default: 100, max: 1,000).

          market: Trading pair to filter by.

          order_by: Sort order. "desc" (newest first) or "asc" (oldest first). Default is "desc".

          start_time: Start time of the query range. Max range is 7 days.

              - If only "start_time" is given, the range is 7 days after it.
              - If neither is given, the default is the past 7 days.

              Format: ISO 8601 (2025-06-24T13:56:53+09:00) or millisecond timestamp
              (1750741013000)

          state: Closed order state

          states: Order state filter (array form). "done" or "cancel". Default returns all states.

              [Example] states[]=done&states[]=cancel

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/v1/orders/closed",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "end_time": end_time,
                        "limit": limit,
                        "market": market,
                        "order_by": order_by,
                        "start_time": start_time,
                        "state": state,
                        "states": states,
                    },
                    order_list_closed_params.OrderListClosedParams,
                ),
            ),
            cast_to=OrderListClosedResponse,
        )

    def list_open(
        self,
        *,
        limit: int | Omit = omit,
        market: str | Omit = omit,
        order_by: Literal["asc", "desc"] | Omit = omit,
        page: int | Omit = omit,
        state: OpenOrderState | Omit = omit,
        states: List[OpenOrderState] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[Order, AsyncPageNumberPage[Order]]:
        """
        List Open Orders

        GET /v1/orders/open

        - docs(kr): https://docs.upbit.com/kr/reference/list-open-orders
        - docs(global): https://global-docs.upbit.com/reference/list-open-orders

        Args:
          limit: Number of results per request (default: 100, max: 100).

          market: Trading pair to filter by.

          order_by: Sort order. "desc" (newest first) or "asc" (oldest first). Default is "desc".

          page: Page number for pagination. Default is 1.

          state: Open order state

          states: Order state filter (array form). "wait" or "watch". Default is ["wait"].

              [Example] states[]=wait&states[]=watch

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/v1/orders/open",
            page=AsyncPageNumberPage[Order],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "limit": limit,
                        "market": market,
                        "order_by": order_by,
                        "page": page,
                        "state": state,
                        "states": states,
                    },
                    order_list_open_params.OrderListOpenParams,
                ),
            ),
            model=Order,
        )

    async def retrieve_chance(
        self,
        *,
        market: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> OrderRetrieveChanceResponse:
        """
        Get Available Order Info

        GET /v1/orders/chance

        - docs(kr): https://docs.upbit.com/kr/reference/available-order-information
        - docs(global):
          https://global-docs.upbit.com/reference/available-order-information

        Args:
          market: Trading pair to query.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/v1/orders/chance",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {"market": market}, order_retrieve_chance_params.OrderRetrieveChanceParams
                ),
            ),
            cast_to=OrderRetrieveChanceResponse,
        )

    async def test_create(
        self,
        *,
        market: str,
        side: SideEnum,
        identifier: str | Omit = omit,
        ord_type: OrdTypeEnum | Omit = omit,
        price: str | Omit = omit,
        smp_type: SmpTypeEnum | Omit = omit,
        time_in_force: TimeInForceEnum | Omit = omit,
        volume: str | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Order:
        """
        Test Order Creation

        POST /v1/orders/test

        - docs(kr): https://docs.upbit.com/kr/reference/test-order
        - docs(global): https://global-docs.upbit.com/reference/test-order

        Order parameter rules by `ord_type`:

        - `limit`: requires both `price` and `volume`. Optional: `time_in_force` (`ioc`,
          `fok`, `post_only`) and `smp_type`. Note: `post_only` cannot be used with
          `smp_type`.

        - `price` (market buy): requires `price`, and `volume` must be omitted.

        - `market` (market sell): requires `volume`, and `price` must be omitted.

        - `best`: `time_in_force` is required (`ioc` or `fok`).
          - `side=bid`: requires `price`, and `volume` must be omitted.
          - `side=ask`: requires `volume`, and `price` must be omitted.

        Args:
          market: Target trading pair for the order.

          side: Order direction (ask=sell, bid=buy)

          identifier: Client-assigned order identifier.

          ord_type: Order type

          price: Order price or total amount.

          smp_type: Self-Match Prevention (SMP) mode

          time_in_force: Time in force condition

          volume: Order volume.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/v1/orders/test",
            body=await async_maybe_transform(
                {
                    "market": market,
                    "side": side,
                    "identifier": identifier,
                    "ord_type": ord_type,
                    "price": price,
                    "smp_type": smp_type,
                    "time_in_force": time_in_force,
                    "volume": volume,
                },
                order_test_create_params.OrderTestCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=Order,
        )


class OrdersResourceWithRawResponse:
    def __init__(self, orders: OrdersResource) -> None:
        self._orders = orders

        self.create = to_raw_response_wrapper(
            orders.create,
        )
        self.retrieve = to_raw_response_wrapper(
            orders.retrieve,
        )
        self.cancel = to_raw_response_wrapper(
            orders.cancel,
        )
        self.cancel_and_new = to_raw_response_wrapper(
            orders.cancel_and_new,
        )
        self.cancel_by_uuids = to_raw_response_wrapper(
            orders.cancel_by_uuids,
        )
        self.cancel_open = to_raw_response_wrapper(
            orders.cancel_open,
        )
        self.list_by_uuids = to_raw_response_wrapper(
            orders.list_by_uuids,
        )
        self.list_closed = to_raw_response_wrapper(
            orders.list_closed,
        )
        self.list_open = to_raw_response_wrapper(
            orders.list_open,
        )
        self.retrieve_chance = to_raw_response_wrapper(
            orders.retrieve_chance,
        )
        self.test_create = to_raw_response_wrapper(
            orders.test_create,
        )


class AsyncOrdersResourceWithRawResponse:
    def __init__(self, orders: AsyncOrdersResource) -> None:
        self._orders = orders

        self.create = async_to_raw_response_wrapper(
            orders.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            orders.retrieve,
        )
        self.cancel = async_to_raw_response_wrapper(
            orders.cancel,
        )
        self.cancel_and_new = async_to_raw_response_wrapper(
            orders.cancel_and_new,
        )
        self.cancel_by_uuids = async_to_raw_response_wrapper(
            orders.cancel_by_uuids,
        )
        self.cancel_open = async_to_raw_response_wrapper(
            orders.cancel_open,
        )
        self.list_by_uuids = async_to_raw_response_wrapper(
            orders.list_by_uuids,
        )
        self.list_closed = async_to_raw_response_wrapper(
            orders.list_closed,
        )
        self.list_open = async_to_raw_response_wrapper(
            orders.list_open,
        )
        self.retrieve_chance = async_to_raw_response_wrapper(
            orders.retrieve_chance,
        )
        self.test_create = async_to_raw_response_wrapper(
            orders.test_create,
        )


class OrdersResourceWithStreamingResponse:
    def __init__(self, orders: OrdersResource) -> None:
        self._orders = orders

        self.create = to_streamed_response_wrapper(
            orders.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            orders.retrieve,
        )
        self.cancel = to_streamed_response_wrapper(
            orders.cancel,
        )
        self.cancel_and_new = to_streamed_response_wrapper(
            orders.cancel_and_new,
        )
        self.cancel_by_uuids = to_streamed_response_wrapper(
            orders.cancel_by_uuids,
        )
        self.cancel_open = to_streamed_response_wrapper(
            orders.cancel_open,
        )
        self.list_by_uuids = to_streamed_response_wrapper(
            orders.list_by_uuids,
        )
        self.list_closed = to_streamed_response_wrapper(
            orders.list_closed,
        )
        self.list_open = to_streamed_response_wrapper(
            orders.list_open,
        )
        self.retrieve_chance = to_streamed_response_wrapper(
            orders.retrieve_chance,
        )
        self.test_create = to_streamed_response_wrapper(
            orders.test_create,
        )


class AsyncOrdersResourceWithStreamingResponse:
    def __init__(self, orders: AsyncOrdersResource) -> None:
        self._orders = orders

        self.create = async_to_streamed_response_wrapper(
            orders.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            orders.retrieve,
        )
        self.cancel = async_to_streamed_response_wrapper(
            orders.cancel,
        )
        self.cancel_and_new = async_to_streamed_response_wrapper(
            orders.cancel_and_new,
        )
        self.cancel_by_uuids = async_to_streamed_response_wrapper(
            orders.cancel_by_uuids,
        )
        self.cancel_open = async_to_streamed_response_wrapper(
            orders.cancel_open,
        )
        self.list_by_uuids = async_to_streamed_response_wrapper(
            orders.list_by_uuids,
        )
        self.list_closed = async_to_streamed_response_wrapper(
            orders.list_closed,
        )
        self.list_open = async_to_streamed_response_wrapper(
            orders.list_open,
        )
        self.retrieve_chance = async_to_streamed_response_wrapper(
            orders.retrieve_chance,
        )
        self.test_create = async_to_streamed_response_wrapper(
            orders.test_create,
        )
