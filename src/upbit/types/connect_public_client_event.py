
from typing import List, Union, Optional
from typing_extensions import Literal, TypeAlias

from .._models import BaseModel

__all__ = [
    "ConnectPublicClientEvent",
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


class WsTickerSubscriptionRequestWsTicketField(BaseModel):
    """Ticket field that identifies the requester"""

    ticket: str
    """A value that uniquely identifies the requester (UUID recommended)"""


class WsTickerSubscriptionRequestWsTickerTypeField(BaseModel):
    """Ticker subscription type field"""

    codes: List[str]
    """List of market codes to receive (uppercase)"""

    type: Literal["ticker"]
    """Stream type"""

    is_only_realtime: Optional[bool] = None
    """Receive realtime data only"""

    is_only_snapshot: Optional[bool] = None
    """Receive snapshot data only"""


class WsTickerSubscriptionRequestWsFormatField(BaseModel):
    """Response format specifier field"""

    format: Optional[Literal["DEFAULT", "SIMPLE", "JSON_LIST", "SIMPLE_LIST"]] = None
    """Response format selector"""


WsTickerSubscriptionRequest: TypeAlias = Union[
    WsTickerSubscriptionRequestWsTicketField,
    WsTickerSubscriptionRequestWsTickerTypeField,
    WsTickerSubscriptionRequestWsFormatField,
]


class WsTradeSubscriptionRequestWsTicketField(BaseModel):
    """Ticket field that identifies the requester"""

    ticket: str
    """A value that uniquely identifies the requester (UUID recommended)"""


class WsTradeSubscriptionRequestWsTradeTypeField(BaseModel):
    """Trade subscription type field"""

    codes: List[str]

    type: Literal["trade"]

    is_only_realtime: Optional[bool] = None

    is_only_snapshot: Optional[bool] = None


class WsTradeSubscriptionRequestWsFormatField(BaseModel):
    """Response format specifier field"""

    format: Optional[Literal["DEFAULT", "SIMPLE", "JSON_LIST", "SIMPLE_LIST"]] = None
    """Response format selector"""


WsTradeSubscriptionRequest: TypeAlias = Union[
    WsTradeSubscriptionRequestWsTicketField,
    WsTradeSubscriptionRequestWsTradeTypeField,
    WsTradeSubscriptionRequestWsFormatField,
]


class WsOrderbookSubscriptionRequestWsTicketField(BaseModel):
    """Ticket field that identifies the requester"""

    ticket: str
    """A value that uniquely identifies the requester (UUID recommended)"""


class WsOrderbookSubscriptionRequestWsOrderbookTypeField(BaseModel):
    """Orderbook subscription type field"""

    codes: List[str]
    """
    List of market codes. Unit count can be specified as `{code}.{count}`
    (1/5/15/30).
    """

    type: Literal["orderbook"]

    is_only_realtime: Optional[bool] = None

    is_only_snapshot: Optional[bool] = None

    level: Optional[str] = None
    """
    Orderbook grouping unit (KRW markets only). Defaults to 0 (no grouping) when not
    specified.
    """


class WsOrderbookSubscriptionRequestWsFormatField(BaseModel):
    """Response format specifier field"""

    format: Optional[Literal["DEFAULT", "SIMPLE", "JSON_LIST", "SIMPLE_LIST"]] = None
    """Response format selector"""


WsOrderbookSubscriptionRequest: TypeAlias = Union[
    WsOrderbookSubscriptionRequestWsTicketField,
    WsOrderbookSubscriptionRequestWsOrderbookTypeField,
    WsOrderbookSubscriptionRequestWsFormatField,
]


class WsCandleSubscriptionRequestWsTicketField(BaseModel):
    """Ticket field that identifies the requester"""

    ticket: str
    """A value that uniquely identifies the requester (UUID recommended)"""


class WsCandleSubscriptionRequestWsCandleTypeField(BaseModel):
    """
    Candle subscription type field.
    The `type` value follows the `candle.{interval}` format, determined by the path parameter `interval`.
    """

    codes: List[str]

    type: str
    """candle.{interval} format. Examples: candle.1s, candle.1m, candle.240m"""

    is_only_realtime: Optional[bool] = None

    is_only_snapshot: Optional[bool] = None


class WsCandleSubscriptionRequestWsFormatField(BaseModel):
    """Response format specifier field"""

    format: Optional[Literal["DEFAULT", "SIMPLE", "JSON_LIST", "SIMPLE_LIST"]] = None
    """Response format selector"""


WsCandleSubscriptionRequest: TypeAlias = Union[
    WsCandleSubscriptionRequestWsTicketField,
    WsCandleSubscriptionRequestWsCandleTypeField,
    WsCandleSubscriptionRequestWsFormatField,
]

ConnectPublicClientEvent: TypeAlias = Union[
    List[WsTickerSubscriptionRequest],
    List[WsTradeSubscriptionRequest],
    List[WsOrderbookSubscriptionRequest],
    List[WsCandleSubscriptionRequest],
]
