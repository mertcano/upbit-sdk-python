
from __future__ import annotations

import os
from typing import Any, cast

import pytest

from upbit import Upbit, AsyncUpbit
from tests.utils import assert_matches_type
from upbit.types import (
    VerificationResult,
    TravelRuleListVaspsResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestTravelRule:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_list_vasps(self, client: Upbit) -> None:
        travel_rule = client.travel_rule.list_vasps()
        assert_matches_type(TravelRuleListVaspsResponse, travel_rule, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_list_vasps(self, client: Upbit) -> None:
        response = client.travel_rule.with_raw_response.list_vasps()

        assert response.is_closed is True
        travel_rule = response.parse()
        assert_matches_type(TravelRuleListVaspsResponse, travel_rule, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_list_vasps(self, client: Upbit) -> None:
        with client.travel_rule.with_streaming_response.list_vasps() as response:
            assert not response.is_closed

            travel_rule = response.parse()
            assert_matches_type(TravelRuleListVaspsResponse, travel_rule, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_verify_deposit_by_txid(self, client: Upbit) -> None:
        travel_rule = client.travel_rule.verify_deposit_by_txid(
            currency="ETH",
            net_type="ETH",
            txid="5b871d34-fe38-4025-8f5c-9b22028f85d3",
            vasp_uuid="8d4fe968-82b2-42e5-822f-3840a245f802",
        )
        assert_matches_type(VerificationResult, travel_rule, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_verify_deposit_by_txid(self, client: Upbit) -> None:
        response = client.travel_rule.with_raw_response.verify_deposit_by_txid(
            currency="ETH",
            net_type="ETH",
            txid="5b871d34-fe38-4025-8f5c-9b22028f85d3",
            vasp_uuid="8d4fe968-82b2-42e5-822f-3840a245f802",
        )

        assert response.is_closed is True
        travel_rule = response.parse()
        assert_matches_type(VerificationResult, travel_rule, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_verify_deposit_by_txid(self, client: Upbit) -> None:
        with client.travel_rule.with_streaming_response.verify_deposit_by_txid(
            currency="ETH",
            net_type="ETH",
            txid="5b871d34-fe38-4025-8f5c-9b22028f85d3",
            vasp_uuid="8d4fe968-82b2-42e5-822f-3840a245f802",
        ) as response:
            assert not response.is_closed

            travel_rule = response.parse()
            assert_matches_type(VerificationResult, travel_rule, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_method_verify_deposit_by_uuid(self, client: Upbit) -> None:
        travel_rule = client.travel_rule.verify_deposit_by_uuid(
            deposit_uuid="5b871d34-fe38-4025-8f5c-9b22028f85d3",
            vasp_uuid="8d4fe968-82b2-42e5-822f-3840a245f802",
        )
        assert_matches_type(VerificationResult, travel_rule, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_raw_response_verify_deposit_by_uuid(self, client: Upbit) -> None:
        response = client.travel_rule.with_raw_response.verify_deposit_by_uuid(
            deposit_uuid="5b871d34-fe38-4025-8f5c-9b22028f85d3",
            vasp_uuid="8d4fe968-82b2-42e5-822f-3840a245f802",
        )

        assert response.is_closed is True
        travel_rule = response.parse()
        assert_matches_type(VerificationResult, travel_rule, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    def test_streaming_response_verify_deposit_by_uuid(self, client: Upbit) -> None:
        with client.travel_rule.with_streaming_response.verify_deposit_by_uuid(
            deposit_uuid="5b871d34-fe38-4025-8f5c-9b22028f85d3",
            vasp_uuid="8d4fe968-82b2-42e5-822f-3840a245f802",
        ) as response:
            assert not response.is_closed

            travel_rule = response.parse()
            assert_matches_type(VerificationResult, travel_rule, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncTravelRule:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_list_vasps(self, async_client: AsyncUpbit) -> None:
        travel_rule = await async_client.travel_rule.list_vasps()
        assert_matches_type(TravelRuleListVaspsResponse, travel_rule, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_list_vasps(self, async_client: AsyncUpbit) -> None:
        response = await async_client.travel_rule.with_raw_response.list_vasps()

        assert response.is_closed is True
        travel_rule = await response.parse()
        assert_matches_type(TravelRuleListVaspsResponse, travel_rule, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_list_vasps(self, async_client: AsyncUpbit) -> None:
        async with async_client.travel_rule.with_streaming_response.list_vasps() as response:
            assert not response.is_closed

            travel_rule = await response.parse()
            assert_matches_type(TravelRuleListVaspsResponse, travel_rule, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_verify_deposit_by_txid(self, async_client: AsyncUpbit) -> None:
        travel_rule = await async_client.travel_rule.verify_deposit_by_txid(
            currency="ETH",
            net_type="ETH",
            txid="5b871d34-fe38-4025-8f5c-9b22028f85d3",
            vasp_uuid="8d4fe968-82b2-42e5-822f-3840a245f802",
        )
        assert_matches_type(VerificationResult, travel_rule, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_verify_deposit_by_txid(self, async_client: AsyncUpbit) -> None:
        response = await async_client.travel_rule.with_raw_response.verify_deposit_by_txid(
            currency="ETH",
            net_type="ETH",
            txid="5b871d34-fe38-4025-8f5c-9b22028f85d3",
            vasp_uuid="8d4fe968-82b2-42e5-822f-3840a245f802",
        )

        assert response.is_closed is True
        travel_rule = await response.parse()
        assert_matches_type(VerificationResult, travel_rule, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_verify_deposit_by_txid(self, async_client: AsyncUpbit) -> None:
        async with async_client.travel_rule.with_streaming_response.verify_deposit_by_txid(
            currency="ETH",
            net_type="ETH",
            txid="5b871d34-fe38-4025-8f5c-9b22028f85d3",
            vasp_uuid="8d4fe968-82b2-42e5-822f-3840a245f802",
        ) as response:
            assert not response.is_closed

            travel_rule = await response.parse()
            assert_matches_type(VerificationResult, travel_rule, path=["response"])

        assert cast(Any, response.is_closed) is True

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_method_verify_deposit_by_uuid(self, async_client: AsyncUpbit) -> None:
        travel_rule = await async_client.travel_rule.verify_deposit_by_uuid(
            deposit_uuid="5b871d34-fe38-4025-8f5c-9b22028f85d3",
            vasp_uuid="8d4fe968-82b2-42e5-822f-3840a245f802",
        )
        assert_matches_type(VerificationResult, travel_rule, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_raw_response_verify_deposit_by_uuid(self, async_client: AsyncUpbit) -> None:
        response = await async_client.travel_rule.with_raw_response.verify_deposit_by_uuid(
            deposit_uuid="5b871d34-fe38-4025-8f5c-9b22028f85d3",
            vasp_uuid="8d4fe968-82b2-42e5-822f-3840a245f802",
        )

        assert response.is_closed is True
        travel_rule = await response.parse()
        assert_matches_type(VerificationResult, travel_rule, path=["response"])

    @pytest.mark.skip(reason="Mock server tests are disabled")
    @parametrize
    async def test_streaming_response_verify_deposit_by_uuid(self, async_client: AsyncUpbit) -> None:
        async with async_client.travel_rule.with_streaming_response.verify_deposit_by_uuid(
            deposit_uuid="5b871d34-fe38-4025-8f5c-9b22028f85d3",
            vasp_uuid="8d4fe968-82b2-42e5-822f-3840a245f802",
        ) as response:
            assert not response.is_closed

            travel_rule = await response.parse()
            assert_matches_type(VerificationResult, travel_rule, path=["response"])

        assert cast(Any, response.is_closed) is True
