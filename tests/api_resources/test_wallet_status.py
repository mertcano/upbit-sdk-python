
from __future__ import annotations

import os
from typing import Any, cast

import pytest

from upbit import Upbit, AsyncUpbit
from tests.utils import assert_matches_type
from upbit.types import WalletStatusListResponse

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestWalletStatus:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list(self, client: Upbit) -> None:
        wallet_status = client.wallet_status.list()
        assert_matches_type(WalletStatusListResponse, wallet_status, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list(self, client: Upbit) -> None:
        response = client.wallet_status.with_raw_response.list()

        assert response.is_closed is True
        wallet_status = response.parse()
        assert_matches_type(WalletStatusListResponse, wallet_status, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list(self, client: Upbit) -> None:
        with client.wallet_status.with_streaming_response.list() as response:
            assert not response.is_closed

            wallet_status = response.parse()
            assert_matches_type(WalletStatusListResponse, wallet_status, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncWalletStatus:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list(self, async_client: AsyncUpbit) -> None:
        wallet_status = await async_client.wallet_status.list()
        assert_matches_type(WalletStatusListResponse, wallet_status, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list(self, async_client: AsyncUpbit) -> None:
        response = await async_client.wallet_status.with_raw_response.list()

        assert response.is_closed is True
        wallet_status = await response.parse()
        assert_matches_type(WalletStatusListResponse, wallet_status, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncUpbit) -> None:
        async with async_client.wallet_status.with_streaming_response.list() as response:
            assert not response.is_closed

            wallet_status = await response.parse()
            assert_matches_type(WalletStatusListResponse, wallet_status, path=["response"])

        assert cast(Any, response.is_closed) is True
