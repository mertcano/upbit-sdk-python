
from __future__ import annotations

from typing import Union, Iterable
from typing_extensions import Literal, Required, TypeAlias, TypedDict

from .._types import SequenceNotStr

__all__ = [
    "ConnectPublicClientEventParam",
    "WsTickerSubscriptionRequest",
    "WsTickerSubscriptionRequestWsTicketField",
    "WsTickerSubscriptionRequestWsTickerTypeField",
    "WsTickerSubscriptionRequestWsFormatField",
    "WsTradeSubscriptionRequest",
    "WsTradeSubscriptionRequestWsTicketField",
    "WsTradeSubscriptionRequestWsTradeTypeField",
    "WsTradeSubscriptionRequestWsFormatField",
    "WsOrderbookSubscriptionRequest",
    "WsOrderbookSubscriptionRequestWsTicketField",
    "WsOrderbookSubscriptionRequestWsOrderbookTypeField",
    "WsOrderbookSubscriptionRequestWsFormatField",
    "WsCandleSubscriptionRequest",
    "WsCandleSubscriptionRequestWsTicketField",
    "WsCandleSubscriptionRequestWsCandleTypeField",
    "WsCandleSubscriptionRequestWsFormatField",
]


class WsTickerSubscriptionRequestWsTicketField(TypedDict, total=False):
    """Ticket field that identifies the requester"""

    ticket: Required[str]
    """A value that uniquely identifies the requester (UUID recommended)"""


class WsTickerSubscriptionRequestWsTickerTypeField(TypedDict, total=False):
    """Ticker subscription type field"""

    codes: Required[SequenceNotStr[str]]
    """List of market codes to receive (uppercase)"""

    type: Required[Literal["ticker"]]
    """Stream type"""

    is_only_realtime: bool
    """Receive realtime data only"""

    is_only_snapshot: bool
    """Receive snapshot data only"""


class WsTickerSubscriptionRequestWsFormatField(TypedDict, total=False):
    """Response format specifier field"""

    format: Literal["DEFAULT", "SIMPLE", "JSON_LIST", "SIMPLE_LIST"]
    """Response format selector"""


WsTickerSubscriptionRequest: TypeAlias = Union[
    WsTickerSubscriptionRequestWsTicketField,
    WsTickerSubscriptionRequestWsTickerTypeField,
    WsTickerSubscriptionRequestWsFormatField,
]


class WsTradeSubscriptionRequestWsTicketField(TypedDict, total=False):
    """Ticket field that identifies the requester"""

    ticket: Required[str]
    """A value that uniquely identifies the requester (UUID recommended)"""


class WsTradeSubscriptionRequestWsTradeTypeField(TypedDict, total=False):
    """Trade subscription type field"""

    codes: Required[SequenceNotStr[str]]

    type: Required[Literal["trade"]]

    is_only_realtime: bool

    is_only_snapshot: bool


class WsTradeSubscriptionRequestWsFormatField(TypedDict, total=False):
    """Response format specifier field"""

    format: Literal["DEFAULT", "SIMPLE", "JSON_LIST", "SIMPLE_LIST"]
    """Response format selector"""


WsTradeSubscriptionRequest: TypeAlias = Union[
    WsTradeSubscriptionRequestWsTicketField,
    WsTradeSubscriptionRequestWsTradeTypeField,
    WsTradeSubscriptionRequestWsFormatField,
]


class WsOrderbookSubscriptionRequestWsTicketField(TypedDict, total=False):
    """Ticket field that identifies the requester"""

    ticket: Required[str]
    """A value that uniquely identifies the requester (UUID recommended)"""


class WsOrderbookSubscriptionRequestWsOrderbookTypeField(TypedDict, total=False):
    """Orderbook subscription type field"""

    codes: Required[SequenceNotStr[str]]
    """
    List of market codes. Unit count can be specified as `{code}.{count}`
    (1/5/15/30).
    """

    type: Required[Literal["orderbook"]]

    is_only_realtime: bool

    is_only_snapshot: bool

    level: str
    """
    Orderbook grouping unit (KRW markets only). Defaults to 0 (no grouping) when not
    specified.
    """


class WsOrderbookSubscriptionRequestWsFormatField(TypedDict, total=False):
    """Response format specifier field"""

    format: Literal["DEFAULT", "SIMPLE", "JSON_LIST", "SIMPLE_LIST"]
    """Response format selector"""


WsOrderbookSubscriptionRequest: TypeAlias = Union[
    WsOrderbookSubscriptionRequestWsTicketField,
    WsOrderbookSubscriptionRequestWsOrderbookTypeField,
    WsOrderbookSubscriptionRequestWsFormatField,
]


class WsCandleSubscriptionRequestWsTicketField(TypedDict, total=False):
    """Ticket field that identifies the requester"""

    ticket: Required[str]
    """A value that uniquely identifies the requester (UUID recommended)"""


class WsCandleSubscriptionRequestWsCandleTypeField(TypedDict, total=False):
    """
    Candle subscription type field.
    The `type` value follows the `candle.{interval}` format, determined by the path parameter `interval`.
    """

    codes: Required[SequenceNotStr[str]]

    type: Required[str]
    """candle.{interval} format. Examples: candle.1s, candle.1m, candle.240m"""

    is_only_realtime: bool

    is_only_snapshot: bool


class WsCandleSubscriptionRequestWsFormatField(TypedDict, total=False):
    """Response format specifier field"""

    format: Literal["DEFAULT", "SIMPLE", "JSON_LIST", "SIMPLE_LIST"]
    """Response format selector"""


WsCandleSubscriptionRequest: TypeAlias = Union[
    WsCandleSubscriptionRequestWsTicketField,
    WsCandleSubscriptionRequestWsCandleTypeField,
    WsCandleSubscriptionRequestWsFormatField,
]

ConnectPublicClientEventParam: TypeAlias = Union[
    Iterable[WsTickerSubscriptionRequest],
    Iterable[WsTradeSubscriptionRequest],
    Iterable[WsOrderbookSubscriptionRequest],
    Iterable[WsCandleSubscriptionRequest],
]
