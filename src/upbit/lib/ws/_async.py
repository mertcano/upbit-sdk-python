from __future__ import annotations

import json
import asyncio
import inspect
import logging
from types import TracebackType
from typing import TYPE_CHECKING, Any, Dict, List, Union, Callable, Optional, Awaitable, cast
from typing_extensions import AsyncIterator

if TYPE_CHECKING:
    from ..._client import AsyncUpbit

from ._common import (
    _build_public_types,
    _build_subscription,
    _build_private_types,
    _build_list_subscriptions_request,
)

log = logging.getLogger(__name__)


class AsyncWsStream:
    def __init__(self, client: AsyncUpbit) -> None:
        self._client = client

    def ticker(self, codes: List[str], **opts: Any) -> AsyncWsStreamManager:
        return self._public({"ticker": codes}, **opts)

    def trade(self, codes: List[str], **opts: Any) -> AsyncWsStreamManager:
        return self._public({"trade": codes}, **opts)

    def orderbook(self, codes: List[str], **opts: Any) -> AsyncWsStreamManager:
        return self._public({"orderbook": codes}, **opts)

    def candle(self, codes: List[str], *, interval: str = "1s", **opts: Any) -> AsyncWsStreamManager:
        return self._public({f"candle.{interval}": codes}, **opts)

    def my_order(self, codes: List[str], **opts: Any) -> AsyncWsStreamManager:
        return self._private({"myOrder": codes}, **opts)

    def my_asset(self, **opts: Any) -> AsyncWsStreamManager:
        return self._private({"myAsset": True}, **opts)

    def subscribe(
        self,
        *,
        ticker: Optional[List[str]] = None,
        trade: Optional[List[str]] = None,
        orderbook: Optional[List[str]] = None,
        candle: Optional[Dict[str, List[str]]] = None,
        **opts: Any,
    ) -> AsyncWsStreamManager:
        return self._public(_build_public_types(ticker, trade, orderbook, candle), **opts)

    def subscribe_private(
        self,
        *,
        my_order: Optional[List[str]] = None,
        my_asset: Optional[bool] = None,
        **opts: Any,
    ) -> AsyncWsStreamManager:
        return self._private(_build_private_types(my_order, my_asset), **opts)

    def _public(self, types: Dict[str, Union[List[str], bool]], **opts: Any) -> AsyncWsStreamManager:
        if not types:
            raise ValueError("At least one subscription type must be specified")
        return AsyncWsStreamManager(client=self._client, types=types, private=False, **opts)

    def _private(self, types: Dict[str, Union[List[str], bool]], **opts: Any) -> AsyncWsStreamManager:
        if not types:
            raise ValueError("At least one subscription type must be specified")
        return AsyncWsStreamManager(client=self._client, types=types, private=True, **opts)


class AsyncWsStreamManager:
    def __init__(
        self,
        client: AsyncUpbit,
        types: Dict[str, Union[List[str], bool]],
        private: bool,
        max_retries: int = 5,
        retry_delay: float = 1.0,
        on_disconnect: Optional[Callable[[], Union[None, Awaitable[None]]]] = None,
        on_reconnect: Optional[Callable[[], Union[None, Awaitable[None]]]] = None,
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

    async def _connect(self) -> None:
        if self._private:
            self._conn_manager = self._client.ws_private.connect_private()
        else:
            self._conn_manager = self._client.ws_public.connect_public()
        self._connection = await self._conn_manager.__aenter__()
        await self._connection.send_raw(json.dumps(self._subscription_msg))

    async def _disconnect(self) -> None:
        if self._conn_manager is not None:
            try:
                await self._conn_manager.__aexit__(None, None, None)
            except Exception:
                log.debug("Exception during disconnect", exc_info=True)
            self._conn_manager = None
            self._connection = None

    async def __aenter__(self) -> AsyncWsStreamConnection:
        await self._connect()
        return AsyncWsStreamConnection(self)

    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        exc_tb: TracebackType | None,
    ) -> None:
        await self._disconnect()


class AsyncWsStreamConnection:
    def __init__(self, manager: AsyncWsStreamManager) -> None:
        self._manager = manager
        self._closed = False

    async def __aiter__(self) -> AsyncIterator[Any]:
        retries = 0
        while not self._closed:
            try:
                event = await self._manager._connection.recv()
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
                        result = self._manager._on_disconnect()
                        if inspect.isawaitable(result):
                            await result
                    await asyncio.sleep(self._manager._retry_delay)
                    await self._manager._disconnect()
                    await self._manager._connect()
                    if self._manager._on_reconnect:
                        result = self._manager._on_reconnect()
                        if inspect.isawaitable(result):
                            await result

    async def recv(self) -> Any:
        return await self._manager._connection.recv()

    async def list_subscriptions(self, *, timeout: float = 5.0) -> Dict[str, Any]:
        """Query the list of currently subscribed streams.

        Receives messages until a LIST_SUBSCRIPTIONS response arrives.
        Any regular stream events received in between are discarded.

        Warning: This method should NOT be called while iterating over the
        stream (``async for event in stream``), as intervening events will be lost.
        Call it before entering the iteration loop or after exiting it.

        Args:
            timeout: Maximum seconds to wait for the response. Defaults to 5.0.

        Raises:
            TimeoutError: If the response is not received within the timeout.
        """
        await self._manager._connection.send_raw(_build_list_subscriptions_request())

        async def _wait_for_response() -> Dict[str, Any]:
            while True:
                raw = await self._manager._connection.recv_bytes()
                data: Any = json.loads(raw)
                if isinstance(data, dict) and cast(Dict[str, Any], data).get("method") == "LIST_SUBSCRIPTIONS":
                    return cast(Dict[str, Any], data)

        try:
            return await asyncio.wait_for(_wait_for_response(), timeout=timeout)
        except asyncio.TimeoutError as err:
            raise TimeoutError("LIST_SUBSCRIPTIONS response not received within timeout") from err

    async def close(self) -> None:
        self._closed = True
        await self._manager._disconnect()
