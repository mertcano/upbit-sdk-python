
from typing import List, Union, Optional
from typing_extensions import Literal, TypeAlias

from .._models import BaseModel

__all__ = [
    "ConnectPrivateClientEvent",
    "WsMyOrderSubscriptionRequest",
    "WsMyOrderSubscriptionRequestWsTicketField",
    "WsMyOrderSubscriptionRequestWsMyOrderTypeField",
    "WsMyOrderSubscriptionRequestWsFormatField",
    "WsMyAssetSubscriptionRequest",
    "WsMyAssetSubscriptionRequestWsTicketField",
    "WsMyAssetSubscriptionRequestWsMyAssetTypeField",
    "WsMyAssetSubscriptionRequestWsFormatField",
]


class WsMyOrderSubscriptionRequestWsTicketField(BaseModel):
    """Ticket field that identifies the requester"""

    ticket: str
    """A value that uniquely identifies the requester (UUID recommended)"""


class WsMyOrderSubscriptionRequestWsMyOrderTypeField(BaseModel):
    """MyOrder subscription type field"""

    type: Literal["myOrder"]

    codes: Optional[List[str]] = None
    """List of market codes. Omit or pass empty array for all markets."""


class WsMyOrderSubscriptionRequestWsFormatField(BaseModel):
    """Response format specifier field"""

    format: Optional[Literal["DEFAULT", "SIMPLE", "JSON_LIST", "SIMPLE_LIST"]] = None
    """Response format selector"""


WsMyOrderSubscriptionRequest: TypeAlias = Union[
    WsMyOrderSubscriptionRequestWsTicketField,
    WsMyOrderSubscriptionRequestWsMyOrderTypeField,
    WsMyOrderSubscriptionRequestWsFormatField,
]


class WsMyAssetSubscriptionRequestWsTicketField(BaseModel):
    """Ticket field that identifies the requester"""

    ticket: str
    """A value that uniquely identifies the requester (UUID recommended)"""


class WsMyAssetSubscriptionRequestWsMyAssetTypeField(BaseModel):
    """MyAsset subscription type field (codes field is not allowed)"""

    type: Literal["myAsset"]


class WsMyAssetSubscriptionRequestWsFormatField(BaseModel):
    """Response format specifier field"""

    format: Optional[Literal["DEFAULT", "SIMPLE", "JSON_LIST", "SIMPLE_LIST"]] = None
    """Response format selector"""


WsMyAssetSubscriptionRequest: TypeAlias = Union[
    WsMyAssetSubscriptionRequestWsTicketField,
    WsMyAssetSubscriptionRequestWsMyAssetTypeField,
    WsMyAssetSubscriptionRequestWsFormatField,
]

ConnectPrivateClientEvent: TypeAlias = Union[List[WsMyOrderSubscriptionRequest], List[WsMyAssetSubscriptionRequest]]
