from __future__ import annotations

import json
import time
import logging
from types import TracebackType
from typing import TYPE_CHECKING, Any, Dict, List, Union, Callable, Iterator, Optional, cast

if TYPE_CHECKING:
    from ..._client import Upbit

from ._common import (
    _build_public_types,
    _build_subscription,
    _build_private_types,
    _build_list_subscriptions_request,
)

log = logging.getLogger(__name__)


class WsStream:
    def __init__(self, client: Upbit) -> None:
        self._client = client

    def ticker(self, codes: List[str], **opts: Any) -> WsStreamManager:
        return self._public({"ticker": codes}, **opts)

    def trade(self, codes: List[str], **opts: Any) -> WsStreamManager:
        return self._public({"trade": codes}, **opts)

    def orderbook(self, codes: List[str], **opts: Any) -> WsStreamManager:
        return self._public({"orderbook": codes}, **opts)

    def candle(self, codes: List[str], *, interval: str = "1s", **opts: Any) -> WsStreamManager:
        return self._public({f"candle.{interval}": codes}, **opts)

    def my_order(self, codes: List[str], **opts: Any) -> WsStreamManager:
        return self._private({"myOrder": codes}, **opts)

    def my_asset(self, **opts: Any) -> WsStreamManager:
        return self._private({"myAsset": True}, **opts)

    def subscribe(
        self,
        *,
        ticker: Optional[List[str]] = None,
        trade: Optional[List[str]] = None,
        orderbook: Optional[List[str]] = None,
        candle: Optional[Dict[str, List[str]]] = None,
        **opts: Any,
    ) -> WsStreamManager:
        return self._public(_build_public_types(ticker, trade, orderbook, candle), **opts)

    def subscribe_private(
        self,
        *,
        my_order: Optional[List[str]] = None,
        my_asset: Optional[bool] = None,
        **opts: Any,
    ) -> WsStreamManager:
        return self._private(_build_private_types(my_order, my_asset), **opts)

    def _public(self, types: Dict[str, Union[List[str], bool]], **opts: Any) -> WsStreamManager:
        if not types:
            raise ValueError("At least one subscription type must be specified")
        return WsStreamManager(client=self._client, types=types, private=False, **opts)

    def _private(self, types: Dict[str, Union[List[str], bool]], **opts: Any) -> WsStreamManager:
        if not types:
            raise ValueError("At least one subscription type must be specified")
        return WsStreamManager(client=self._client, types=types, private=True, **opts)


class WsStreamManager:
    def __init__(
        self,
        client: Upbit,
        types: Dict[str, Union[List[str], bool]],
        private: bool,
        max_retries: int = 5,
        retry_delay: float = 1.0,
        on_disconnect: Optional[Callable[[], None]] = None,
        on_reconnect: Optional[Callable[[], None]] = None,
    ) -> None:
        self._client = client
        self._types = types
        self._private = private
        self._max_retries = max_retries
        self._retry_delay = retry_delay
        self._on_disconnect = on_disconnect
        self._on_reconnect = on_reconnect
        self._subscription_msg = _build_subscription(types)
        self._conn_manager: Any = None
        self._connection: Any = None

    def _connect(self) -> None:
        if self._private:
            self._conn_manager = self._client.ws_private.connect_private()
        else:
            self._conn_manager = self._client.ws_public.connect_public()
        self._connection = self._conn_manager.__enter__()
        self._connection.send_raw(json.dumps(self._subscription_msg))

    def _disconnect(self) -> None:
        if self._conn_manager is not None:
            try:
                self._conn_manager.__exit__(None, None, None)
            except Exception:
                log.debug("Exception during disconnect", exc_info=True)
            self._conn_manager = None
            self._connection = None

    def __enter__(self) -> WsStreamConnection:
        self._connect()
        return WsStreamConnection(self)

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        exc_tb: TracebackType | None,
    ) -> None:
        self._disconnect()


class WsStreamConnection:
    def __init__(self, manager: WsStreamManager) -> None:
        self._manager = manager
        self._closed = False

    def __iter__(self) -> Iterator[Any]:
        retries = 0
        while not self._closed:
            try:
                event = self._manager._connection.recv()
                retries = 0
                yield event
            except Exception as e:
                if not self._closed:
                    from websockets.exceptions import ConnectionClosed, ConnectionClosedOK

                    if isinstance(e, ConnectionClosedOK):
                        return
                    if not isinstance(e, (ConnectionClosed, OSError)):
                        raise
                    retries += 1
                    if retries > self._manager._max_retries:
                        raise
                    log.info("Connection lost, reconnecting (%d/%d)...", retries, self._manager._max_retries)
                    if self._manager._on_disconnect:
                        self._manager._on_disconnect()
                    time.sleep(self._manager._retry_delay)
                    self._manager._disconnect()
                    self._manager._connect()
                    if self._manager._on_reconnect:
                        self._manager._on_reconnect()

    def recv(self) -> Any:
        return self._manager._connection.recv()

    def list_subscriptions(self, *, timeout: float = 5.0) -> Dict[str, Any]:
        """Query the list of currently subscribed streams.

        Receives messages until a LIST_SUBSCRIPTIONS response arrives.
        Any regular stream events received in between are discarded.

        Warning: This method should NOT be called while iterating over the
        stream (``for event in stream``), as intervening events will be lost.
        Call it before entering the iteration loop or after exiting it.

        Args:
            timeout: Maximum seconds to wait for the response. Defaults to 5.0.

        Raises:
            TimeoutError: If the response is not received within the timeout.
        """
        self._manager._connection.send_raw(_build_list_subscriptions_request())
        deadline = time.monotonic() + timeout
        while True:
            remaining = deadline - time.monotonic()
            if remaining <= 0:
                raise TimeoutError("LIST_SUBSCRIPTIONS response not received within timeout")
            try:
                raw = self._manager._connection.recv_bytes(timeout=remaining)
            except TimeoutError as err:
                raise TimeoutError("LIST_SUBSCRIPTIONS response not received within timeout") from err
            data: Any = json.loads(raw)
            if isinstance(data, dict) and cast(Dict[str, Any], data).get("method") == "LIST_SUBSCRIPTIONS":
                return cast(Dict[str, Any], data)

    def close(self) -> None:
        self._closed = True
        self._manager._disconnect()
