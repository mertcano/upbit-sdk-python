
from __future__ import annotations

import os
from typing import Any, cast

import pytest

from upbit import Upbit, AsyncUpbit
from tests.utils import assert_matches_type
from upbit.types import (
    Order,
    BatchCancelResult,
    OrderListClosedResponse,
    OrderListByUuidsResponse,
    OrderRetrieveChanceResponse,
)
from upbit.pagination import SyncPageNumberPage, AsyncPageNumberPage

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestOrders:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create(self, client: Upbit) -> None:
        order = client.orders.create(
            market="KRW-BTC",
            ord_type="limit",
            side="bid",
        )
        assert_matches_type(Order, order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_with_all_params(self, client: Upbit) -> None:
        order = client.orders.create(
            market="KRW-BTC",
            ord_type="limit",
            side="bid",
            identifier="9ca023a5-851b-4fec-9f0a-48cd83c2eaae",
            price="14000000",
            smp_type="cancel_maker",
            time_in_force="fok",
            volume="1",
        )
        assert_matches_type(Order, order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create(self, client: Upbit) -> None:
        response = client.orders.with_raw_response.create(
            market="KRW-BTC",
            ord_type="limit",
            side="bid",
        )

        assert response.is_closed is True
        order = response.parse()
        assert_matches_type(Order, order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create(self, client: Upbit) -> None:
        with client.orders.with_streaming_response.create(
            market="KRW-BTC",
            ord_type="limit",
            side="bid",
        ) as response:
            assert not response.is_closed

            order = response.parse()
            assert_matches_type(Order, order, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve(self, client: Upbit) -> None:
        order = client.orders.retrieve()
        assert_matches_type(Order, order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_with_all_params(self, client: Upbit) -> None:
        order = client.orders.retrieve(
            identifier="9ca023a5-851b-4fec-9f0a-48cd83c2eaae",
            uuid="9ca023a5-851b-4fec-9f0a-48cd83c2eaae",
        )
        assert_matches_type(Order, order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve(self, client: Upbit) -> None:
        response = client.orders.with_raw_response.retrieve()

        assert response.is_closed is True
        order = response.parse()
        assert_matches_type(Order, order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve(self, client: Upbit) -> None:
        with client.orders.with_streaming_response.retrieve() as response:
            assert not response.is_closed

            order = response.parse()
            assert_matches_type(Order, order, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_cancel(self, client: Upbit) -> None:
        order = client.orders.cancel()
        assert_matches_type(Order, order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_cancel_with_all_params(self, client: Upbit) -> None:
        order = client.orders.cancel(
            identifier="9ca023a5-851b-4fec-9f0a-48cd83c2eaae",
            uuid="9ca023a5-851b-4fec-9f0a-48cd83c2eaae",
        )
        assert_matches_type(Order, order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_cancel(self, client: Upbit) -> None:
        response = client.orders.with_raw_response.cancel()

        assert response.is_closed is True
        order = response.parse()
        assert_matches_type(Order, order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_cancel(self, client: Upbit) -> None:
        with client.orders.with_streaming_response.cancel() as response:
            assert not response.is_closed

            order = response.parse()
            assert_matches_type(Order, order, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_cancel_and_new(self, client: Upbit) -> None:
        order = client.orders.cancel_and_new(
            new_ord_type="limit",
        )
        assert_matches_type(Order, order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_cancel_and_new_with_all_params(self, client: Upbit) -> None:
        order = client.orders.cancel_and_new(
            new_ord_type="limit",
            new_identifier="9ca023a5-851b-4fec-9f0a-48cd83c2eaae",
            new_price="100000000",
            new_smp_type="cancel_maker",
            new_time_in_force="fok",
            new_volume="remain_only",
            prev_order_identifier="9ca023a5-851b-4fec-9f0a-48cd83c2eaae",
            prev_order_uuid="ad217e24-ed02-469c-9b30-c08dbbda6908",
        )
        assert_matches_type(Order, order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_cancel_and_new(self, client: Upbit) -> None:
        response = client.orders.with_raw_response.cancel_and_new(
            new_ord_type="limit",
        )

        assert response.is_closed is True
        order = response.parse()
        assert_matches_type(Order, order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_cancel_and_new(self, client: Upbit) -> None:
        with client.orders.with_streaming_response.cancel_and_new(
            new_ord_type="limit",
        ) as response:
            assert not response.is_closed

            order = response.parse()
            assert_matches_type(Order, order, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_cancel_by_uuids(self, client: Upbit) -> None:
        order = client.orders.cancel_by_uuids()
        assert_matches_type(BatchCancelResult, order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_cancel_by_uuids_with_all_params(self, client: Upbit) -> None:
        order = client.orders.cancel_by_uuids(
            identifiers=["9ca023a5-851b-4fec-9f0a-48cd83c2eaae"],
            uuids=["9ca023a5-851b-4fec-9f0a-48cd83c2eaae"],
        )
        assert_matches_type(BatchCancelResult, order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_cancel_by_uuids(self, client: Upbit) -> None:
        response = client.orders.with_raw_response.cancel_by_uuids()

        assert response.is_closed is True
        order = response.parse()
        assert_matches_type(BatchCancelResult, order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_cancel_by_uuids(self, client: Upbit) -> None:
        with client.orders.with_streaming_response.cancel_by_uuids() as response:
            assert not response.is_closed

            order = response.parse()
            assert_matches_type(BatchCancelResult, order, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_cancel_open(self, client: Upbit) -> None:
        order = client.orders.cancel_open()
        assert_matches_type(BatchCancelResult, order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_cancel_open_with_all_params(self, client: Upbit) -> None:
        order = client.orders.cancel_open(
            cancel_side="bid",
            count=300,
            excluded_pairs="KRW-BTC,KRW-ETH",
            order_by="desc",
            pairs="KRW-BTC,KRW-ETH",
            quote_currencies="KRW",
        )
        assert_matches_type(BatchCancelResult, order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_cancel_open(self, client: Upbit) -> None:
        response = client.orders.with_raw_response.cancel_open()

        assert response.is_closed is True
        order = response.parse()
        assert_matches_type(BatchCancelResult, order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_cancel_open(self, client: Upbit) -> None:
        with client.orders.with_streaming_response.cancel_open() as response:
            assert not response.is_closed

            order = response.parse()
            assert_matches_type(BatchCancelResult, order, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_by_uuids(self, client: Upbit) -> None:
        order = client.orders.list_by_uuids()
        assert_matches_type(OrderListByUuidsResponse, order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_by_uuids_with_all_params(self, client: Upbit) -> None:
        order = client.orders.list_by_uuids(
            identifiers=["9ca023a5-851b-4fec-9f0a-48cd83c2eaae"],
            market="KRW-BTC",
            order_by="desc",
            uuids=["9ca023a5-851b-4fec-9f0a-48cd83c2eaae"],
        )
        assert_matches_type(OrderListByUuidsResponse, order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list_by_uuids(self, client: Upbit) -> None:
        response = client.orders.with_raw_response.list_by_uuids()

        assert response.is_closed is True
        order = response.parse()
        assert_matches_type(OrderListByUuidsResponse, order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list_by_uuids(self, client: Upbit) -> None:
        with client.orders.with_streaming_response.list_by_uuids() as response:
            assert not response.is_closed

            order = response.parse()
            assert_matches_type(OrderListByUuidsResponse, order, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_closed(self, client: Upbit) -> None:
        order = client.orders.list_closed()
        assert_matches_type(OrderListClosedResponse, order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_closed_with_all_params(self, client: Upbit) -> None:
        order = client.orders.list_closed(
            end_time="2024-12-09T13:56:53+09:00",
            limit=1000,
            market="KRW-BTC",
            order_by="desc",
            start_time="2024-12-09T13:56:53+09:00",
            state="done",
            states=["done"],
        )
        assert_matches_type(OrderListClosedResponse, order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list_closed(self, client: Upbit) -> None:
        response = client.orders.with_raw_response.list_closed()

        assert response.is_closed is True
        order = response.parse()
        assert_matches_type(OrderListClosedResponse, order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list_closed(self, client: Upbit) -> None:
        with client.orders.with_streaming_response.list_closed() as response:
            assert not response.is_closed

            order = response.parse()
            assert_matches_type(OrderListClosedResponse, order, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_open(self, client: Upbit) -> None:
        order = client.orders.list_open()
        assert_matches_type(SyncPageNumberPage[Order], order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_open_with_all_params(self, client: Upbit) -> None:
        order = client.orders.list_open(
            limit=100,
            market="KRW-BTC",
            order_by="desc",
            page=1,
            state="wait",
            states=["wait"],
        )
        assert_matches_type(SyncPageNumberPage[Order], order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list_open(self, client: Upbit) -> None:
        response = client.orders.with_raw_response.list_open()

        assert response.is_closed is True
        order = response.parse()
        assert_matches_type(SyncPageNumberPage[Order], order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list_open(self, client: Upbit) -> None:
        with client.orders.with_streaming_response.list_open() as response:
            assert not response.is_closed

            order = response.parse()
            assert_matches_type(SyncPageNumberPage[Order], order, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_chance(self, client: Upbit) -> None:
        order = client.orders.retrieve_chance(
            market="KRW-BTC",
        )
        assert_matches_type(OrderRetrieveChanceResponse, order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve_chance(self, client: Upbit) -> None:
        response = client.orders.with_raw_response.retrieve_chance(
            market="KRW-BTC",
        )

        assert response.is_closed is True
        order = response.parse()
        assert_matches_type(OrderRetrieveChanceResponse, order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve_chance(self, client: Upbit) -> None:
        with client.orders.with_streaming_response.retrieve_chance(
            market="KRW-BTC",
        ) as response:
            assert not response.is_closed

            order = response.parse()
            assert_matches_type(OrderRetrieveChanceResponse, order, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_test_create(self, client: Upbit) -> None:
        order = client.orders.test_create(
            market="KRW-BTC",
            side="bid",
        )
        assert_matches_type(Order, order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_test_create_with_all_params(self, client: Upbit) -> None:
        order = client.orders.test_create(
            market="KRW-BTC",
            side="bid",
            identifier="9ca023a5-851b-4fec-9f0a-48cd83c2eaae",
            ord_type="limit",
            price="14000000",
            smp_type="cancel_maker",
            time_in_force="fok",
            volume="1",
        )
        assert_matches_type(Order, order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_test_create(self, client: Upbit) -> None:
        response = client.orders.with_raw_response.test_create(
            market="KRW-BTC",
            side="bid",
        )

        assert response.is_closed is True
        order = response.parse()
        assert_matches_type(Order, order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_test_create(self, client: Upbit) -> None:
        with client.orders.with_streaming_response.test_create(
            market="KRW-BTC",
            side="bid",
        ) as response:
            assert not response.is_closed

            order = response.parse()
            assert_matches_type(Order, order, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncOrders:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create(self, async_client: AsyncUpbit) -> None:
        order = await async_client.orders.create(
            market="KRW-BTC",
            ord_type="limit",
            side="bid",
        )
        assert_matches_type(Order, order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncUpbit) -> None:
        order = await async_client.orders.create(
            market="KRW-BTC",
            ord_type="limit",
            side="bid",
            identifier="9ca023a5-851b-4fec-9f0a-48cd83c2eaae",
            price="14000000",
            smp_type="cancel_maker",
            time_in_force="fok",
            volume="1",
        )
        assert_matches_type(Order, order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create(self, async_client: AsyncUpbit) -> None:
        response = await async_client.orders.with_raw_response.create(
            market="KRW-BTC",
            ord_type="limit",
            side="bid",
        )

        assert response.is_closed is True
        order = await response.parse()
        assert_matches_type(Order, order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncUpbit) -> None:
        async with async_client.orders.with_streaming_response.create(
            market="KRW-BTC",
            ord_type="limit",
            side="bid",
        ) as response:
            assert not response.is_closed

            order = await response.parse()
            assert_matches_type(Order, order, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve(self, async_client: AsyncUpbit) -> None:
        order = await async_client.orders.retrieve()
        assert_matches_type(Order, order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_with_all_params(self, async_client: AsyncUpbit) -> None:
        order = await async_client.orders.retrieve(
            identifier="9ca023a5-851b-4fec-9f0a-48cd83c2eaae",
            uuid="9ca023a5-851b-4fec-9f0a-48cd83c2eaae",
        )
        assert_matches_type(Order, order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncUpbit) -> None:
        response = await async_client.orders.with_raw_response.retrieve()

        assert response.is_closed is True
        order = await response.parse()
        assert_matches_type(Order, order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncUpbit) -> None:
        async with async_client.orders.with_streaming_response.retrieve() as response:
            assert not response.is_closed

            order = await response.parse()
            assert_matches_type(Order, order, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_cancel(self, async_client: AsyncUpbit) -> None:
        order = await async_client.orders.cancel()
        assert_matches_type(Order, order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_cancel_with_all_params(self, async_client: AsyncUpbit) -> None:
        order = await async_client.orders.cancel(
            identifier="9ca023a5-851b-4fec-9f0a-48cd83c2eaae",
            uuid="9ca023a5-851b-4fec-9f0a-48cd83c2eaae",
        )
        assert_matches_type(Order, order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_cancel(self, async_client: AsyncUpbit) -> None:
        response = await async_client.orders.with_raw_response.cancel()

        assert response.is_closed is True
        order = await response.parse()
        assert_matches_type(Order, order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_cancel(self, async_client: AsyncUpbit) -> None:
        async with async_client.orders.with_streaming_response.cancel() as response:
            assert not response.is_closed

            order = await response.parse()
            assert_matches_type(Order, order, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_cancel_and_new(self, async_client: AsyncUpbit) -> None:
        order = await async_client.orders.cancel_and_new(
            new_ord_type="limit",
        )
        assert_matches_type(Order, order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_cancel_and_new_with_all_params(self, async_client: AsyncUpbit) -> None:
        order = await async_client.orders.cancel_and_new(
            new_ord_type="limit",
            new_identifier="9ca023a5-851b-4fec-9f0a-48cd83c2eaae",
            new_price="100000000",
            new_smp_type="cancel_maker",
            new_time_in_force="fok",
            new_volume="remain_only",
            prev_order_identifier="9ca023a5-851b-4fec-9f0a-48cd83c2eaae",
            prev_order_uuid="ad217e24-ed02-469c-9b30-c08dbbda6908",
        )
        assert_matches_type(Order, order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_cancel_and_new(self, async_client: AsyncUpbit) -> None:
        response = await async_client.orders.with_raw_response.cancel_and_new(
            new_ord_type="limit",
        )

        assert response.is_closed is True
        order = await response.parse()
        assert_matches_type(Order, order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_cancel_and_new(self, async_client: AsyncUpbit) -> None:
        async with async_client.orders.with_streaming_response.cancel_and_new(
            new_ord_type="limit",
        ) as response:
            assert not response.is_closed

            order = await response.parse()
            assert_matches_type(Order, order, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_cancel_by_uuids(self, async_client: AsyncUpbit) -> None:
        order = await async_client.orders.cancel_by_uuids()
        assert_matches_type(BatchCancelResult, order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_cancel_by_uuids_with_all_params(self, async_client: AsyncUpbit) -> None:
        order = await async_client.orders.cancel_by_uuids(
            identifiers=["9ca023a5-851b-4fec-9f0a-48cd83c2eaae"],
            uuids=["9ca023a5-851b-4fec-9f0a-48cd83c2eaae"],
        )
        assert_matches_type(BatchCancelResult, order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_cancel_by_uuids(self, async_client: AsyncUpbit) -> None:
        response = await async_client.orders.with_raw_response.cancel_by_uuids()

        assert response.is_closed is True
        order = await response.parse()
        assert_matches_type(BatchCancelResult, order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_cancel_by_uuids(self, async_client: AsyncUpbit) -> None:
        async with async_client.orders.with_streaming_response.cancel_by_uuids() as response:
            assert not response.is_closed

            order = await response.parse()
            assert_matches_type(BatchCancelResult, order, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_cancel_open(self, async_client: AsyncUpbit) -> None:
        order = await async_client.orders.cancel_open()
        assert_matches_type(BatchCancelResult, order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_cancel_open_with_all_params(self, async_client: AsyncUpbit) -> None:
        order = await async_client.orders.cancel_open(
            cancel_side="bid",
            count=300,
            excluded_pairs="KRW-BTC,KRW-ETH",
            order_by="desc",
            pairs="KRW-BTC,KRW-ETH",
            quote_currencies="KRW",
        )
        assert_matches_type(BatchCancelResult, order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_cancel_open(self, async_client: AsyncUpbit) -> None:
        response = await async_client.orders.with_raw_response.cancel_open()

        assert response.is_closed is True
        order = await response.parse()
        assert_matches_type(BatchCancelResult, order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_cancel_open(self, async_client: AsyncUpbit) -> None:
        async with async_client.orders.with_streaming_response.cancel_open() as response:
            assert not response.is_closed

            order = await response.parse()
            assert_matches_type(BatchCancelResult, order, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_by_uuids(self, async_client: AsyncUpbit) -> None:
        order = await async_client.orders.list_by_uuids()
        assert_matches_type(OrderListByUuidsResponse, order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_by_uuids_with_all_params(self, async_client: AsyncUpbit) -> None:
        order = await async_client.orders.list_by_uuids(
            identifiers=["9ca023a5-851b-4fec-9f0a-48cd83c2eaae"],
            market="KRW-BTC",
            order_by="desc",
            uuids=["9ca023a5-851b-4fec-9f0a-48cd83c2eaae"],
        )
        assert_matches_type(OrderListByUuidsResponse, order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list_by_uuids(self, async_client: AsyncUpbit) -> None:
        response = await async_client.orders.with_raw_response.list_by_uuids()

        assert response.is_closed is True
        order = await response.parse()
        assert_matches_type(OrderListByUuidsResponse, order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list_by_uuids(self, async_client: AsyncUpbit) -> None:
        async with async_client.orders.with_streaming_response.list_by_uuids() as response:
            assert not response.is_closed

            order = await response.parse()
            assert_matches_type(OrderListByUuidsResponse, order, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_closed(self, async_client: AsyncUpbit) -> None:
        order = await async_client.orders.list_closed()
        assert_matches_type(OrderListClosedResponse, order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_closed_with_all_params(self, async_client: AsyncUpbit) -> None:
        order = await async_client.orders.list_closed(
            end_time="2024-12-09T13:56:53+09:00",
            limit=1000,
            market="KRW-BTC",
            order_by="desc",
            start_time="2024-12-09T13:56:53+09:00",
            state="done",
            states=["done"],
        )
        assert_matches_type(OrderListClosedResponse, order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list_closed(self, async_client: AsyncUpbit) -> None:
        response = await async_client.orders.with_raw_response.list_closed()

        assert response.is_closed is True
        order = await response.parse()
        assert_matches_type(OrderListClosedResponse, order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list_closed(self, async_client: AsyncUpbit) -> None:
        async with async_client.orders.with_streaming_response.list_closed() as response:
            assert not response.is_closed

            order = await response.parse()
            assert_matches_type(OrderListClosedResponse, order, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_open(self, async_client: AsyncUpbit) -> None:
        order = await async_client.orders.list_open()
        assert_matches_type(AsyncPageNumberPage[Order], order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_open_with_all_params(self, async_client: AsyncUpbit) -> None:
        order = await async_client.orders.list_open(
            limit=100,
            market="KRW-BTC",
            order_by="desc",
            page=1,
            state="wait",
            states=["wait"],
        )
        assert_matches_type(AsyncPageNumberPage[Order], order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list_open(self, async_client: AsyncUpbit) -> None:
        response = await async_client.orders.with_raw_response.list_open()

        assert response.is_closed is True
        order = await response.parse()
        assert_matches_type(AsyncPageNumberPage[Order], order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list_open(self, async_client: AsyncUpbit) -> None:
        async with async_client.orders.with_streaming_response.list_open() as response:
            assert not response.is_closed

            order = await response.parse()
            assert_matches_type(AsyncPageNumberPage[Order], order, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_chance(self, async_client: AsyncUpbit) -> None:
        order = await async_client.orders.retrieve_chance(
            market="KRW-BTC",
        )
        assert_matches_type(OrderRetrieveChanceResponse, order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve_chance(self, async_client: AsyncUpbit) -> None:
        response = await async_client.orders.with_raw_response.retrieve_chance(
            market="KRW-BTC",
        )

        assert response.is_closed is True
        order = await response.parse()
        assert_matches_type(OrderRetrieveChanceResponse, order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve_chance(self, async_client: AsyncUpbit) -> None:
        async with async_client.orders.with_streaming_response.retrieve_chance(
            market="KRW-BTC",
        ) as response:
            assert not response.is_closed

            order = await response.parse()
            assert_matches_type(OrderRetrieveChanceResponse, order, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_test_create(self, async_client: AsyncUpbit) -> None:
        order = await async_client.orders.test_create(
            market="KRW-BTC",
            side="bid",
        )
        assert_matches_type(Order, order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_test_create_with_all_params(self, async_client: AsyncUpbit) -> None:
        order = await async_client.orders.test_create(
            market="KRW-BTC",
            side="bid",
            identifier="9ca023a5-851b-4fec-9f0a-48cd83c2eaae",
            ord_type="limit",
            price="14000000",
            smp_type="cancel_maker",
            time_in_force="fok",
            volume="1",
        )
        assert_matches_type(Order, order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_test_create(self, async_client: AsyncUpbit) -> None:
        response = await async_client.orders.with_raw_response.test_create(
            market="KRW-BTC",
            side="bid",
        )

        assert response.is_closed is True
        order = await response.parse()
        assert_matches_type(Order, order, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_test_create(self, async_client: AsyncUpbit) -> None:
        async with async_client.orders.with_streaming_response.test_create(
            market="KRW-BTC",
            side="bid",
        ) as response:
            assert not response.is_closed

            order = await response.parse()
            assert_matches_type(Order, order, path=["response"])

        assert cast(Any, response.is_closed) is True
