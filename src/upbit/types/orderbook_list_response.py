
from typing import List
from typing_extensions import TypeAlias

from .._models import BaseModel

__all__ = ["OrderbookListResponse", "OrderbookListResponseItem", "OrderbookListResponseItemOrderbookUnit"]


class OrderbookListResponseItemOrderbookUnit(BaseModel):
    """Individual orderbook entry."""

    ask_price: str
    """Lowest sell (ask) price."""

    ask_size: str
    """Sell quantity at ask price."""

    bid_price: str
    """Highest buy (bid) price."""

    bid_size: str
    """Buy quantity at bid price."""


class OrderbookListResponseItem(BaseModel):
    level: str
    """Price unit applied for this orderbook level."""

    market: str
    """Trading pair code."""

    orderbook_units: List[OrderbookListResponseItemOrderbookUnit]
    """List of orderbook entries ordered from level 1 to level 30."""

    timestamp: int
    """Timestamp of the query request (ms)."""

    total_ask_size: str
    """Total ask volume in the current orderbook."""

    total_bid_size: str
    """Total bid volume in the current orderbook."""


OrderbookListResponse: TypeAlias = List[OrderbookListResponseItem]
