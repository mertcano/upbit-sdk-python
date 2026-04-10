
from __future__ import annotations

from typing import Union, Iterable
from typing_extensions import Literal, Required, TypeAlias, TypedDict

from .._types import SequenceNotStr

__all__ = [
    "ConnectPrivateClientEventParam",
    "WsMyOrderSubscriptionRequest",
    "WsMyOrderSubscriptionRequestWsTicketField",
    "WsMyOrderSubscriptionRequestWsMyOrderTypeField",
    "WsMyOrderSubscriptionRequestWsFormatField",
    "WsMyAssetSubscriptionRequest",
    "WsMyAssetSubscriptionRequestWsTicketField",
    "WsMyAssetSubscriptionRequestWsMyAssetTypeField",
    "WsMyAssetSubscriptionRequestWsFormatField",
]


class WsMyOrderSubscriptionRequestWsTicketField(TypedDict, total=False):
    """Ticket field that identifies the requester"""

    ticket: Required[str]
    """A value that uniquely identifies the requester (UUID recommended)"""


class WsMyOrderSubscriptionRequestWsMyOrderTypeField(TypedDict, total=False):
    """MyOrder subscription type field"""

    type: Required[Literal["myOrder"]]

    codes: SequenceNotStr[str]
    """List of market codes. Omit or pass empty array for all markets."""


class WsMyOrderSubscriptionRequestWsFormatField(TypedDict, total=False):
    """Response format specifier field"""

    format: Literal["DEFAULT", "SIMPLE", "JSON_LIST", "SIMPLE_LIST"]
    """Response format selector"""


WsMyOrderSubscriptionRequest: TypeAlias = Union[
    WsMyOrderSubscriptionRequestWsTicketField,
    WsMyOrderSubscriptionRequestWsMyOrderTypeField,
    WsMyOrderSubscriptionRequestWsFormatField,
]


class WsMyAssetSubscriptionRequestWsTicketField(TypedDict, total=False):
    """Ticket field that identifies the requester"""

    ticket: Required[str]
    """A value that uniquely identifies the requester (UUID recommended)"""


class WsMyAssetSubscriptionRequestWsMyAssetTypeField(TypedDict, total=False):
    """MyAsset subscription type field (codes field is not allowed)"""

    type: Required[Literal["myAsset"]]


class WsMyAssetSubscriptionRequestWsFormatField(TypedDict, total=False):
    """Response format specifier field"""

    format: Literal["DEFAULT", "SIMPLE", "JSON_LIST", "SIMPLE_LIST"]
    """Response format selector"""


WsMyAssetSubscriptionRequest: TypeAlias = Union[
    WsMyAssetSubscriptionRequestWsTicketField,
    WsMyAssetSubscriptionRequestWsMyAssetTypeField,
    WsMyAssetSubscriptionRequestWsFormatField,
]

ConnectPrivateClientEventParam: TypeAlias = Union[
    Iterable[WsMyOrderSubscriptionRequest], Iterable[WsMyAssetSubscriptionRequest]
]
