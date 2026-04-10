from __future__ import annotations

import json
import uuid
from typing import Any, cast

import pytest

from upbit import Upbit, AsyncUpbit
from upbit.lib.ws import (
    WsStreamManager,
    AsyncWsStreamManager,
)
from upbit.lib.ws._common import (
    _build_public_types,
    _build_subscription,
    _build_private_types,
    _build_list_subscriptions_request,
)


class TestBuildSubscription:
    def test_single_type(self) -> None:
        msgs = _build_subscription({"ticker": ["KRW-BTC"]})
        assert len(msgs) == 2
        assert "ticket" in msgs[0]
        assert msgs[1] == {"type": "ticker", "codes": ["KRW-BTC"]}

    def test_multiple_types(self) -> None:
        msgs = _build_subscription({"ticker": ["KRW-BTC"], "trade": ["KRW-ETH"]})
        assert len(msgs) == 3
        types = [m["type"] for m in msgs[1:]]
        assert "ticker" in types
        assert "trade" in types

    def test_bool_type_no_codes(self) -> None:
        msgs = _build_subscription({"myAsset": True})
        assert len(msgs) == 2
        assert msgs[1] == {"type": "myAsset"}
        assert "codes" not in msgs[1]

    def test_ticket_is_uuid(self) -> None:
        msgs = _build_subscription({"ticker": ["KRW-BTC"]})
        uuid.UUID(msgs[0]["ticket"])  # Should not raise

    def test_ticket_unique_per_call(self) -> None:
        msgs1 = _build_subscription({"ticker": ["KRW-BTC"]})
        msgs2 = _build_subscription({"ticker": ["KRW-BTC"]})
        assert msgs1[0]["ticket"] != msgs2[0]["ticket"]


class TestWsStreamFactory:
    def test_ticker_returns_public_manager(self) -> None:
        client = Upbit(base_url="https://api.upbit.com")
        manager = client.ws_stream.ticker(["KRW-BTC"])
        assert isinstance(manager, WsStreamManager)
        assert manager._private is False

    def test_trade_returns_public_manager(self) -> None:
        client = Upbit(base_url="https://api.upbit.com")
        manager = client.ws_stream.trade(["KRW-BTC"])
        assert isinstance(manager, WsStreamManager)
        assert manager._private is False

    def test_orderbook_returns_public_manager(self) -> None:
        client = Upbit(base_url="https://api.upbit.com")
        manager = client.ws_stream.orderbook(["KRW-BTC"])
        assert isinstance(manager, WsStreamManager)
        assert manager._private is False

    def test_my_order_returns_private_manager(self) -> None:
        client = Upbit(base_url="https://api.upbit.com")
        manager = client.ws_stream.my_order(["KRW-BTC"])
        assert isinstance(manager, WsStreamManager)
        assert manager._private is True

    def test_my_asset_returns_private_manager(self) -> None:
        client = Upbit(base_url="https://api.upbit.com")
        manager = client.ws_stream.my_asset()
        assert isinstance(manager, WsStreamManager)
        assert manager._private is True

    def test_subscribe_multi_type(self) -> None:
        client = Upbit(base_url="https://api.upbit.com")
        manager = client.ws_stream.subscribe(ticker=["KRW-BTC"], trade=["KRW-ETH"])
        assert isinstance(manager, WsStreamManager)
        assert "ticker" in manager._types
        assert "trade" in manager._types
        assert manager._private is False

    def test_subscribe_private_multi_type(self) -> None:
        client = Upbit(base_url="https://api.upbit.com")
        manager = client.ws_stream.subscribe_private(my_order=["KRW-BTC"], my_asset=True)
        assert isinstance(manager, WsStreamManager)
        assert "myOrder" in manager._types
        assert "myAsset" in manager._types
        assert manager._private is True

    def test_custom_options(self) -> None:
        client = Upbit(base_url="https://api.upbit.com")
        manager = client.ws_stream.ticker(["KRW-BTC"], max_retries=10, retry_delay=2.0)
        assert manager._max_retries == 10
        assert manager._retry_delay == 2.0


class TestAsyncWsStreamFactory:
    def test_ticker_returns_async_manager(self) -> None:
        client = AsyncUpbit(base_url="https://api.upbit.com")
        manager = client.ws_stream.ticker(["KRW-BTC"])
        assert isinstance(manager, AsyncWsStreamManager)
        assert manager._private is False

    def test_my_order_returns_async_private_manager(self) -> None:
        client = AsyncUpbit(base_url="https://api.upbit.com")
        manager = client.ws_stream.my_order(["KRW-BTC"])
        assert isinstance(manager, AsyncWsStreamManager)
        assert manager._private is True

    def test_subscribe_returns_async_manager(self) -> None:
        client = AsyncUpbit(base_url="https://api.upbit.com")
        manager = client.ws_stream.subscribe(ticker=["KRW-BTC"], orderbook=["KRW-ETH"])
        assert isinstance(manager, AsyncWsStreamManager)
        assert "ticker" in manager._types
        assert "orderbook" in manager._types


class TestSubscriptionMessage:
    def test_ticker_subscription_msg(self) -> None:
        client = Upbit(base_url="https://api.upbit.com")
        manager = client.ws_stream.ticker(["KRW-BTC", "KRW-ETH"])
        msg = manager._subscription_msg
        assert len(msg) == 2
        assert msg[1]["type"] == "ticker"
        assert msg[1]["codes"] == ["KRW-BTC", "KRW-ETH"]

    def test_my_asset_subscription_msg(self) -> None:
        client = Upbit(base_url="https://api.upbit.com")
        manager = client.ws_stream.my_asset()
        msg = manager._subscription_msg
        assert len(msg) == 2
        assert msg[1]["type"] == "myAsset"
        assert "codes" not in msg[1]

    def test_multi_subscribe_msg(self) -> None:
        client = Upbit(base_url="https://api.upbit.com")
        manager = client.ws_stream.subscribe(ticker=["KRW-BTC"], trade=["KRW-ETH"], orderbook=["KRW-XRP"])
        msg = manager._subscription_msg
        assert len(msg) == 4  # ticket + 3 types
        types = {m["type"] for m in msg[1:]}
        assert types == {"ticker", "trade", "orderbook"}


class TestEmptyTypesValidation:
    """Verify that ValueError is raised when empty types are passed to subscribe() / subscribe_private()"""

    def test_subscribe_no_args_raises(self) -> None:
        client = Upbit(base_url="https://api.upbit.com")
        with pytest.raises(ValueError, match="At least one subscription type must be specified"):
            client.ws_stream.subscribe()

    def test_subscribe_private_no_args_raises(self) -> None:
        client = Upbit(base_url="https://api.upbit.com")
        with pytest.raises(ValueError, match="At least one subscription type must be specified"):
            client.ws_stream.subscribe_private()

    def test_async_subscribe_no_args_raises(self) -> None:
        client = AsyncUpbit(base_url="https://api.upbit.com")
        with pytest.raises(ValueError, match="At least one subscription type must be specified"):
            client.ws_stream.subscribe()

    def test_async_subscribe_private_no_args_raises(self) -> None:
        client = AsyncUpbit(base_url="https://api.upbit.com")
        with pytest.raises(ValueError, match="At least one subscription type must be specified"):
            client.ws_stream.subscribe_private()


class TestBuildPrivateTypes:
    """Verify consistent None handling in _build_private_types"""

    def test_my_asset_none_excluded(self) -> None:
        types = _build_private_types(my_asset=None)
        assert "myAsset" not in types

    def test_my_asset_true_included(self) -> None:
        types = _build_private_types(my_asset=True)
        assert types["myAsset"] is True

    def test_my_asset_false_excluded(self) -> None:
        """my_asset=False means 'do not subscribe', same as None."""
        types = _build_private_types(my_asset=False)
        assert "myAsset" not in types

    def test_my_order_none_excluded(self) -> None:
        types = _build_private_types(my_order=None)
        assert "myOrder" not in types

    def test_my_order_empty_list_included(self) -> None:
        types = _build_private_types(my_order=[])
        assert "myOrder" in types
        assert types["myOrder"] == []


class TestBuildPublicTypes:
    def test_all_none_returns_empty(self) -> None:
        types = _build_public_types()
        assert types == {}

    def test_only_specified_included(self) -> None:
        types = _build_public_types(ticker=["KRW-BTC"])
        assert types == {"ticker": ["KRW-BTC"]}
        assert "trade" not in types
        assert "orderbook" not in types


class TestBuildListSubscriptionsRequest:
    def test_returns_valid_json(self) -> None:
        req = _build_list_subscriptions_request()
        data = json.loads(req)
        assert isinstance(data, list)
        assert len(cast(list[Any], data)) == 2

    def test_contains_ticket_and_method(self) -> None:
        req = _build_list_subscriptions_request()
        data = json.loads(req)
        assert "ticket" in data[0]
        uuid.UUID(data[0]["ticket"])  # valid UUID
        assert data[1] == {"method": "LIST_SUBSCRIPTIONS"}

    def test_unique_ticket_per_call(self) -> None:
        req1 = json.loads(_build_list_subscriptions_request())
        req2 = json.loads(_build_list_subscriptions_request())
        assert req1[0]["ticket"] != req2[0]["ticket"]
