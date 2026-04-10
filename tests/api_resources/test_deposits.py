
from __future__ import annotations

import os
from typing import Any, cast

import pytest

from upbit import Upbit, AsyncUpbit
from tests.utils import assert_matches_type
from upbit.types import (
    Deposit,
    DepositAddress,
    DepositRetrieveChanceResponse,
    DepositCreateCoinAddressResponse,
    DepositListCoinAddressesResponse,
)
from upbit.pagination import SyncUuidCursorIDPage, AsyncUuidCursorIDPage

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestDeposits:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve(self, client: Upbit) -> None:
        deposit = client.deposits.retrieve()
        assert_matches_type(Deposit, deposit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_with_all_params(self, client: Upbit) -> None:
        deposit = client.deposits.retrieve(
            currency="BTC",
            txid="98c15999f0bdc4ae0e8a-ed35868bb0c204fe6ec29e4058a3451e-88636d1040f4baddf943274ce37cf9cc",
            uuid="9ca023a5-851b-4fec-9f0a-48cd83c2eaae",
        )
        assert_matches_type(Deposit, deposit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve(self, client: Upbit) -> None:
        response = client.deposits.with_raw_response.retrieve()

        assert response.is_closed is True
        deposit = response.parse()
        assert_matches_type(Deposit, deposit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve(self, client: Upbit) -> None:
        with client.deposits.with_streaming_response.retrieve() as response:
            assert not response.is_closed

            deposit = response.parse()
            assert_matches_type(Deposit, deposit, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Upbit) -> None:
        deposit = client.deposits.list()
        assert_matches_type(SyncUuidCursorIDPage[Deposit], deposit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_with_all_params(self, client: Upbit) -> None:
        deposit = client.deposits.list(
            currency="KRW",
            from_="from",
            limit=100,
            order_by="desc",
            page=1,
            state="PROCESSING",
            to="to",
            txids=["98c15999f0bdc4ae0e8a-ed35868bb0c204fe6ec29e4058a3451e-88636d1040f4baddf943274ce37cf9cc"],
            uuids=["9ca023a5-851b-4fec-9f0a-48cd83c2eaae"],
        )
        assert_matches_type(SyncUuidCursorIDPage[Deposit], deposit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Upbit) -> None:
        response = client.deposits.with_raw_response.list()

        assert response.is_closed is True
        deposit = response.parse()
        assert_matches_type(SyncUuidCursorIDPage[Deposit], deposit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Upbit) -> None:
        with client.deposits.with_streaming_response.list() as response:
            assert not response.is_closed

            deposit = response.parse()
            assert_matches_type(SyncUuidCursorIDPage[Deposit], deposit, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_create_coin_address(self, client: Upbit) -> None:
        deposit = client.deposits.create_coin_address(
            currency="BTC",
            net_type="BTC",
        )
        assert_matches_type(DepositCreateCoinAddressResponse, deposit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_create_coin_address(self, client: Upbit) -> None:
        response = client.deposits.with_raw_response.create_coin_address(
            currency="BTC",
            net_type="BTC",
        )

        assert response.is_closed is True
        deposit = response.parse()
        assert_matches_type(DepositCreateCoinAddressResponse, deposit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_create_coin_address(self, client: Upbit) -> None:
        with client.deposits.with_streaming_response.create_coin_address(
            currency="BTC",
            net_type="BTC",
        ) as response:
            assert not response.is_closed

            deposit = response.parse()
            assert_matches_type(DepositCreateCoinAddressResponse, deposit, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_deposit_krw(self, client: Upbit) -> None:
        deposit = client.deposits.deposit_krw(
            amount="10000",
            two_factor_type="naver",
        )
        assert_matches_type(Deposit, deposit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_deposit_krw(self, client: Upbit) -> None:
        response = client.deposits.with_raw_response.deposit_krw(
            amount="10000",
            two_factor_type="naver",
        )

        assert response.is_closed is True
        deposit = response.parse()
        assert_matches_type(Deposit, deposit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_deposit_krw(self, client: Upbit) -> None:
        with client.deposits.with_streaming_response.deposit_krw(
            amount="10000",
            two_factor_type="naver",
        ) as response:
            assert not response.is_closed

            deposit = response.parse()
            assert_matches_type(Deposit, deposit, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_coin_addresses(self, client: Upbit) -> None:
        deposit = client.deposits.list_coin_addresses()
        assert_matches_type(DepositListCoinAddressesResponse, deposit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list_coin_addresses(self, client: Upbit) -> None:
        response = client.deposits.with_raw_response.list_coin_addresses()

        assert response.is_closed is True
        deposit = response.parse()
        assert_matches_type(DepositListCoinAddressesResponse, deposit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list_coin_addresses(self, client: Upbit) -> None:
        with client.deposits.with_streaming_response.list_coin_addresses() as response:
            assert not response.is_closed

            deposit = response.parse()
            assert_matches_type(DepositListCoinAddressesResponse, deposit, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_chance(self, client: Upbit) -> None:
        deposit = client.deposits.retrieve_chance(
            currency="BTC",
            net_type="BTC",
        )
        assert_matches_type(DepositRetrieveChanceResponse, deposit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve_chance(self, client: Upbit) -> None:
        response = client.deposits.with_raw_response.retrieve_chance(
            currency="BTC",
            net_type="BTC",
        )

        assert response.is_closed is True
        deposit = response.parse()
        assert_matches_type(DepositRetrieveChanceResponse, deposit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve_chance(self, client: Upbit) -> None:
        with client.deposits.with_streaming_response.retrieve_chance(
            currency="BTC",
            net_type="BTC",
        ) as response:
            assert not response.is_closed

            deposit = response.parse()
            assert_matches_type(DepositRetrieveChanceResponse, deposit, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_retrieve_coin_address(self, client: Upbit) -> None:
        deposit = client.deposits.retrieve_coin_address(
            currency="BTC",
            net_type="BTC",
        )
        assert_matches_type(DepositAddress, deposit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_retrieve_coin_address(self, client: Upbit) -> None:
        response = client.deposits.with_raw_response.retrieve_coin_address(
            currency="BTC",
            net_type="BTC",
        )

        assert response.is_closed is True
        deposit = response.parse()
        assert_matches_type(DepositAddress, deposit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_retrieve_coin_address(self, client: Upbit) -> None:
        with client.deposits.with_streaming_response.retrieve_coin_address(
            currency="BTC",
            net_type="BTC",
        ) as response:
            assert not response.is_closed

            deposit = response.parse()
            assert_matches_type(DepositAddress, deposit, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncDeposits:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve(self, async_client: AsyncUpbit) -> None:
        deposit = await async_client.deposits.retrieve()
        assert_matches_type(Deposit, deposit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_with_all_params(self, async_client: AsyncUpbit) -> None:
        deposit = await async_client.deposits.retrieve(
            currency="BTC",
            txid="98c15999f0bdc4ae0e8a-ed35868bb0c204fe6ec29e4058a3451e-88636d1040f4baddf943274ce37cf9cc",
            uuid="9ca023a5-851b-4fec-9f0a-48cd83c2eaae",
        )
        assert_matches_type(Deposit, deposit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncUpbit) -> None:
        response = await async_client.deposits.with_raw_response.retrieve()

        assert response.is_closed is True
        deposit = await response.parse()
        assert_matches_type(Deposit, deposit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncUpbit) -> None:
        async with async_client.deposits.with_streaming_response.retrieve() as response:
            assert not response.is_closed

            deposit = await response.parse()
            assert_matches_type(Deposit, deposit, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncUpbit) -> None:
        deposit = await async_client.deposits.list()
        assert_matches_type(AsyncUuidCursorIDPage[Deposit], deposit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncUpbit) -> None:
        deposit = await async_client.deposits.list(
            currency="KRW",
            from_="from",
            limit=100,
            order_by="desc",
            page=1,
            state="PROCESSING",
            to="to",
            txids=["98c15999f0bdc4ae0e8a-ed35868bb0c204fe6ec29e4058a3451e-88636d1040f4baddf943274ce37cf9cc"],
            uuids=["9ca023a5-851b-4fec-9f0a-48cd83c2eaae"],
        )
        assert_matches_type(AsyncUuidCursorIDPage[Deposit], deposit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncUpbit) -> None:
        response = await async_client.deposits.with_raw_response.list()

        assert response.is_closed is True
        deposit = await response.parse()
        assert_matches_type(AsyncUuidCursorIDPage[Deposit], deposit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncUpbit) -> None:
        async with async_client.deposits.with_streaming_response.list() as response:
            assert not response.is_closed

            deposit = await response.parse()
            assert_matches_type(AsyncUuidCursorIDPage[Deposit], deposit, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_create_coin_address(self, async_client: AsyncUpbit) -> None:
        deposit = await async_client.deposits.create_coin_address(
            currency="BTC",
            net_type="BTC",
        )
        assert_matches_type(DepositCreateCoinAddressResponse, deposit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_create_coin_address(self, async_client: AsyncUpbit) -> None:
        response = await async_client.deposits.with_raw_response.create_coin_address(
            currency="BTC",
            net_type="BTC",
        )

        assert response.is_closed is True
        deposit = await response.parse()
        assert_matches_type(DepositCreateCoinAddressResponse, deposit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_create_coin_address(self, async_client: AsyncUpbit) -> None:
        async with async_client.deposits.with_streaming_response.create_coin_address(
            currency="BTC",
            net_type="BTC",
        ) as response:
            assert not response.is_closed

            deposit = await response.parse()
            assert_matches_type(DepositCreateCoinAddressResponse, deposit, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_deposit_krw(self, async_client: AsyncUpbit) -> None:
        deposit = await async_client.deposits.deposit_krw(
            amount="10000",
            two_factor_type="naver",
        )
        assert_matches_type(Deposit, deposit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_deposit_krw(self, async_client: AsyncUpbit) -> None:
        response = await async_client.deposits.with_raw_response.deposit_krw(
            amount="10000",
            two_factor_type="naver",
        )

        assert response.is_closed is True
        deposit = await response.parse()
        assert_matches_type(Deposit, deposit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_deposit_krw(self, async_client: AsyncUpbit) -> None:
        async with async_client.deposits.with_streaming_response.deposit_krw(
            amount="10000",
            two_factor_type="naver",
        ) as response:
            assert not response.is_closed

            deposit = await response.parse()
            assert_matches_type(Deposit, deposit, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_coin_addresses(self, async_client: AsyncUpbit) -> None:
        deposit = await async_client.deposits.list_coin_addresses()
        assert_matches_type(DepositListCoinAddressesResponse, deposit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list_coin_addresses(self, async_client: AsyncUpbit) -> None:
        response = await async_client.deposits.with_raw_response.list_coin_addresses()

        assert response.is_closed is True
        deposit = await response.parse()
        assert_matches_type(DepositListCoinAddressesResponse, deposit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list_coin_addresses(self, async_client: AsyncUpbit) -> None:
        async with async_client.deposits.with_streaming_response.list_coin_addresses() as response:
            assert not response.is_closed

            deposit = await response.parse()
            assert_matches_type(DepositListCoinAddressesResponse, deposit, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_chance(self, async_client: AsyncUpbit) -> None:
        deposit = await async_client.deposits.retrieve_chance(
            currency="BTC",
            net_type="BTC",
        )
        assert_matches_type(DepositRetrieveChanceResponse, deposit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve_chance(self, async_client: AsyncUpbit) -> None:
        response = await async_client.deposits.with_raw_response.retrieve_chance(
            currency="BTC",
            net_type="BTC",
        )

        assert response.is_closed is True
        deposit = await response.parse()
        assert_matches_type(DepositRetrieveChanceResponse, deposit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve_chance(self, async_client: AsyncUpbit) -> None:
        async with async_client.deposits.with_streaming_response.retrieve_chance(
            currency="BTC",
            net_type="BTC",
        ) as response:
            assert not response.is_closed

            deposit = await response.parse()
            assert_matches_type(DepositRetrieveChanceResponse, deposit, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_retrieve_coin_address(self, async_client: AsyncUpbit) -> None:
        deposit = await async_client.deposits.retrieve_coin_address(
            currency="BTC",
            net_type="BTC",
        )
        assert_matches_type(DepositAddress, deposit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_retrieve_coin_address(self, async_client: AsyncUpbit) -> None:
        response = await async_client.deposits.with_raw_response.retrieve_coin_address(
            currency="BTC",
            net_type="BTC",
        )

        assert response.is_closed is True
        deposit = await response.parse()
        assert_matches_type(DepositAddress, deposit, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_retrieve_coin_address(self, async_client: AsyncUpbit) -> None:
        async with async_client.deposits.with_streaming_response.retrieve_coin_address(
            currency="BTC",
            net_type="BTC",
        ) as response:
            assert not response.is_closed

            deposit = await response.parse()
            assert_matches_type(DepositAddress, deposit, path=["response"])

        assert cast(Any, response.is_closed) is True
