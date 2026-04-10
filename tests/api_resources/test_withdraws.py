
from __future__ import annotations

import os
from typing import Any, cast

import pytest

from upbit import Upbit, AsyncUpbit
from tests.utils import assert_matches_type
from upbit.types import (
    Withdraw,
    WithdrawRetrieveChanceResponse,
    WithdrawListCoinAddressesResponse,
    WithdrawCreateKrwWithdrawalResponse,
)
from upbit.pagination import SyncUuidCursorIDPage, AsyncUuidCursorIDPage

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestWithdraws:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve(self, client: Upbit) -> None:
        withdraw = client.withdraws.retrieve()
        assert_matches_type(Withdraw, withdraw, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_with_all_params(self, client: Upbit) -> None:
        withdraw = client.withdraws.retrieve(
            currency="KRW",
            txid="98c15999f0bdc4ae0e8a-ed35868bb0c204fe6ec29e4058a3451e-88636d1040f4baddf943274ce37cf9cc",
            uuid="9ca023a5-851b-4fec-9f0a-48cd83c2eaae",
        )
        assert_matches_type(Withdraw, withdraw, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve(self, client: Upbit) -> None:
        response = client.withdraws.with_raw_response.retrieve()

        assert response.is_closed is True
        withdraw = response.parse()
        assert_matches_type(Withdraw, withdraw, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve(self, client: Upbit) -> None:
        with client.withdraws.with_streaming_response.retrieve() as response:
            assert not response.is_closed

            withdraw = response.parse()
            assert_matches_type(Withdraw, withdraw, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Upbit) -> None:
        withdraw = client.withdraws.list()
        assert_matches_type(SyncUuidCursorIDPage[Withdraw], withdraw, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: Upbit) -> None:
        withdraw = client.withdraws.list(
            currency="KRW",
            from_="from",
            limit=100,
            order_by="desc",
            page=1,
            state="WAITING",
            to="to",
            txids=["98c15999f0bdc4ae0e8a-ed35868bb0c204fe6ec29e4058a3451e-88636d1040f4baddf943274ce37cf9cc"],
            uuids=["9ca023a5-851b-4fec-9f0a-48cd83c2eaae"],
        )
        assert_matches_type(SyncUuidCursorIDPage[Withdraw], withdraw, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Upbit) -> None:
        response = client.withdraws.with_raw_response.list()

        assert response.is_closed is True
        withdraw = response.parse()
        assert_matches_type(SyncUuidCursorIDPage[Withdraw], withdraw, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Upbit) -> None:
        with client.withdraws.with_streaming_response.list() as response:
            assert not response.is_closed

            withdraw = response.parse()
            assert_matches_type(SyncUuidCursorIDPage[Withdraw], withdraw, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_cancel_withdrawal(self, client: Upbit) -> None:
        withdraw = client.withdraws.cancel_withdrawal(
            uuid="9ca023a5-851b-4fec-9f0a-48cd83c2eaae",
        )
        assert_matches_type(Withdraw, withdraw, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_cancel_withdrawal(self, client: Upbit) -> None:
        response = client.withdraws.with_raw_response.cancel_withdrawal(
            uuid="9ca023a5-851b-4fec-9f0a-48cd83c2eaae",
        )

        assert response.is_closed is True
        withdraw = response.parse()
        assert_matches_type(Withdraw, withdraw, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_cancel_withdrawal(self, client: Upbit) -> None:
        with client.withdraws.with_streaming_response.cancel_withdrawal(
            uuid="9ca023a5-851b-4fec-9f0a-48cd83c2eaae",
        ) as response:
            assert not response.is_closed

            withdraw = response.parse()
            assert_matches_type(Withdraw, withdraw, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_krw_withdrawal(self, client: Upbit) -> None:
        withdraw = client.withdraws.create_krw_withdrawal(
            amount="10000",
            two_factor_type="naver",
        )
        assert_matches_type(WithdrawCreateKrwWithdrawalResponse, withdraw, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create_krw_withdrawal(self, client: Upbit) -> None:
        response = client.withdraws.with_raw_response.create_krw_withdrawal(
            amount="10000",
            two_factor_type="naver",
        )

        assert response.is_closed is True
        withdraw = response.parse()
        assert_matches_type(WithdrawCreateKrwWithdrawalResponse, withdraw, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create_krw_withdrawal(self, client: Upbit) -> None:
        with client.withdraws.with_streaming_response.create_krw_withdrawal(
            amount="10000",
            two_factor_type="naver",
        ) as response:
            assert not response.is_closed

            withdraw = response.parse()
            assert_matches_type(WithdrawCreateKrwWithdrawalResponse, withdraw, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_withdrawal(self, client: Upbit) -> None:
        withdraw = client.withdraws.create_withdrawal(
            address="1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa",
            amount="0.01",
            currency="BTC",
            net_type="BTC",
        )
        assert_matches_type(Withdraw, withdraw, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_withdrawal_with_all_params(self, client: Upbit) -> None:
        withdraw = client.withdraws.create_withdrawal(
            address="1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa",
            amount="0.01",
            currency="BTC",
            net_type="BTC",
            secondary_address="secondary_address",
            transaction_type="default",
        )
        assert_matches_type(Withdraw, withdraw, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create_withdrawal(self, client: Upbit) -> None:
        response = client.withdraws.with_raw_response.create_withdrawal(
            address="1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa",
            amount="0.01",
            currency="BTC",
            net_type="BTC",
        )

        assert response.is_closed is True
        withdraw = response.parse()
        assert_matches_type(Withdraw, withdraw, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create_withdrawal(self, client: Upbit) -> None:
        with client.withdraws.with_streaming_response.create_withdrawal(
            address="1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa",
            amount="0.01",
            currency="BTC",
            net_type="BTC",
        ) as response:
            assert not response.is_closed

            withdraw = response.parse()
            assert_matches_type(Withdraw, withdraw, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_coin_addresses(self, client: Upbit) -> None:
        withdraw = client.withdraws.list_coin_addresses()
        assert_matches_type(WithdrawListCoinAddressesResponse, withdraw, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list_coin_addresses(self, client: Upbit) -> None:
        response = client.withdraws.with_raw_response.list_coin_addresses()

        assert response.is_closed is True
        withdraw = response.parse()
        assert_matches_type(WithdrawListCoinAddressesResponse, withdraw, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list_coin_addresses(self, client: Upbit) -> None:
        with client.withdraws.with_streaming_response.list_coin_addresses() as response:
            assert not response.is_closed

            withdraw = response.parse()
            assert_matches_type(WithdrawListCoinAddressesResponse, withdraw, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_chance(self, client: Upbit) -> None:
        withdraw = client.withdraws.retrieve_chance(
            currency="BTC",
            net_type="BTC",
        )
        assert_matches_type(WithdrawRetrieveChanceResponse, withdraw, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve_chance(self, client: Upbit) -> None:
        response = client.withdraws.with_raw_response.retrieve_chance(
            currency="BTC",
            net_type="BTC",
        )

        assert response.is_closed is True
        withdraw = response.parse()
        assert_matches_type(WithdrawRetrieveChanceResponse, withdraw, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve_chance(self, client: Upbit) -> None:
        with client.withdraws.with_streaming_response.retrieve_chance(
            currency="BTC",
            net_type="BTC",
        ) as response:
            assert not response.is_closed

            withdraw = response.parse()
            assert_matches_type(WithdrawRetrieveChanceResponse, withdraw, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncWithdraws:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve(self, async_client: AsyncUpbit) -> None:
        withdraw = await async_client.withdraws.retrieve()
        assert_matches_type(Withdraw, withdraw, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_with_all_params(self, async_client: AsyncUpbit) -> None:
        withdraw = await async_client.withdraws.retrieve(
            currency="KRW",
            txid="98c15999f0bdc4ae0e8a-ed35868bb0c204fe6ec29e4058a3451e-88636d1040f4baddf943274ce37cf9cc",
            uuid="9ca023a5-851b-4fec-9f0a-48cd83c2eaae",
        )
        assert_matches_type(Withdraw, withdraw, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncUpbit) -> None:
        response = await async_client.withdraws.with_raw_response.retrieve()

        assert response.is_closed is True
        withdraw = await response.parse()
        assert_matches_type(Withdraw, withdraw, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncUpbit) -> None:
        async with async_client.withdraws.with_streaming_response.retrieve() as response:
            assert not response.is_closed

            withdraw = await response.parse()
            assert_matches_type(Withdraw, withdraw, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncUpbit) -> None:
        withdraw = await async_client.withdraws.list()
        assert_matches_type(AsyncUuidCursorIDPage[Withdraw], withdraw, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncUpbit) -> None:
        withdraw = await async_client.withdraws.list(
            currency="KRW",
            from_="from",
            limit=100,
            order_by="desc",
            page=1,
            state="WAITING",
            to="to",
            txids=["98c15999f0bdc4ae0e8a-ed35868bb0c204fe6ec29e4058a3451e-88636d1040f4baddf943274ce37cf9cc"],
            uuids=["9ca023a5-851b-4fec-9f0a-48cd83c2eaae"],
        )
        assert_matches_type(AsyncUuidCursorIDPage[Withdraw], withdraw, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncUpbit) -> None:
        response = await async_client.withdraws.with_raw_response.list()

        assert response.is_closed is True
        withdraw = await response.parse()
        assert_matches_type(AsyncUuidCursorIDPage[Withdraw], withdraw, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncUpbit) -> None:
        async with async_client.withdraws.with_streaming_response.list() as response:
            assert not response.is_closed

            withdraw = await response.parse()
            assert_matches_type(AsyncUuidCursorIDPage[Withdraw], withdraw, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_cancel_withdrawal(self, async_client: AsyncUpbit) -> None:
        withdraw = await async_client.withdraws.cancel_withdrawal(
            uuid="9ca023a5-851b-4fec-9f0a-48cd83c2eaae",
        )
        assert_matches_type(Withdraw, withdraw, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_cancel_withdrawal(self, async_client: AsyncUpbit) -> None:
        response = await async_client.withdraws.with_raw_response.cancel_withdrawal(
            uuid="9ca023a5-851b-4fec-9f0a-48cd83c2eaae",
        )

        assert response.is_closed is True
        withdraw = await response.parse()
        assert_matches_type(Withdraw, withdraw, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_cancel_withdrawal(self, async_client: AsyncUpbit) -> None:
        async with async_client.withdraws.with_streaming_response.cancel_withdrawal(
            uuid="9ca023a5-851b-4fec-9f0a-48cd83c2eaae",
        ) as response:
            assert not response.is_closed

            withdraw = await response.parse()
            assert_matches_type(Withdraw, withdraw, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_krw_withdrawal(self, async_client: AsyncUpbit) -> None:
        withdraw = await async_client.withdraws.create_krw_withdrawal(
            amount="10000",
            two_factor_type="naver",
        )
        assert_matches_type(WithdrawCreateKrwWithdrawalResponse, withdraw, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create_krw_withdrawal(self, async_client: AsyncUpbit) -> None:
        response = await async_client.withdraws.with_raw_response.create_krw_withdrawal(
            amount="10000",
            two_factor_type="naver",
        )

        assert response.is_closed is True
        withdraw = await response.parse()
        assert_matches_type(WithdrawCreateKrwWithdrawalResponse, withdraw, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create_krw_withdrawal(self, async_client: AsyncUpbit) -> None:
        async with async_client.withdraws.with_streaming_response.create_krw_withdrawal(
            amount="10000",
            two_factor_type="naver",
        ) as response:
            assert not response.is_closed

            withdraw = await response.parse()
            assert_matches_type(WithdrawCreateKrwWithdrawalResponse, withdraw, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_withdrawal(self, async_client: AsyncUpbit) -> None:
        withdraw = await async_client.withdraws.create_withdrawal(
            address="1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa",
            amount="0.01",
            currency="BTC",
            net_type="BTC",
        )
        assert_matches_type(Withdraw, withdraw, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_withdrawal_with_all_params(self, async_client: AsyncUpbit) -> None:
        withdraw = await async_client.withdraws.create_withdrawal(
            address="1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa",
            amount="0.01",
            currency="BTC",
            net_type="BTC",
            secondary_address="secondary_address",
            transaction_type="default",
        )
        assert_matches_type(Withdraw, withdraw, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create_withdrawal(self, async_client: AsyncUpbit) -> None:
        response = await async_client.withdraws.with_raw_response.create_withdrawal(
            address="1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa",
            amount="0.01",
            currency="BTC",
            net_type="BTC",
        )

        assert response.is_closed is True
        withdraw = await response.parse()
        assert_matches_type(Withdraw, withdraw, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create_withdrawal(self, async_client: AsyncUpbit) -> None:
        async with async_client.withdraws.with_streaming_response.create_withdrawal(
            address="1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa",
            amount="0.01",
            currency="BTC",
            net_type="BTC",
        ) as response:
            assert not response.is_closed

            withdraw = await response.parse()
            assert_matches_type(Withdraw, withdraw, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_coin_addresses(self, async_client: AsyncUpbit) -> None:
        withdraw = await async_client.withdraws.list_coin_addresses()
        assert_matches_type(WithdrawListCoinAddressesResponse, withdraw, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list_coin_addresses(self, async_client: AsyncUpbit) -> None:
        response = await async_client.withdraws.with_raw_response.list_coin_addresses()

        assert response.is_closed is True
        withdraw = await response.parse()
        assert_matches_type(WithdrawListCoinAddressesResponse, withdraw, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list_coin_addresses(self, async_client: AsyncUpbit) -> None:
        async with async_client.withdraws.with_streaming_response.list_coin_addresses() as response:
            assert not response.is_closed

            withdraw = await response.parse()
            assert_matches_type(WithdrawListCoinAddressesResponse, withdraw, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_chance(self, async_client: AsyncUpbit) -> None:
        withdraw = await async_client.withdraws.retrieve_chance(
            currency="BTC",
            net_type="BTC",
        )
        assert_matches_type(WithdrawRetrieveChanceResponse, withdraw, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve_chance(self, async_client: AsyncUpbit) -> None:
        response = await async_client.withdraws.with_raw_response.retrieve_chance(
            currency="BTC",
            net_type="BTC",
        )

        assert response.is_closed is True
        withdraw = await response.parse()
        assert_matches_type(WithdrawRetrieveChanceResponse, withdraw, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve_chance(self, async_client: AsyncUpbit) -> None:
        async with async_client.withdraws.with_streaming_response.retrieve_chance(
            currency="BTC",
            net_type="BTC",
        ) as response:
            assert not response.is_closed

            withdraw = await response.parse()
            assert_matches_type(WithdrawRetrieveChanceResponse, withdraw, path=["response"])

        assert cast(Any, response.is_closed) is True
