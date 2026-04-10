
from typing import List
from typing_extensions import TypeAlias

from .._models import BaseModel

__all__ = ["OrderbookListInstrumentsResponse", "OrderbookListInstrumentsResponseItem"]


class OrderbookListInstrumentsResponseItem(BaseModel):
    market: str
    """Trading pair code."""

    quote_currency: str
    """Quote currency code for the trading pair (e.g., SGD, BTC, USDT)."""

    supported_levels: List[str]
    """Supported orderbook aggregation levels for this trading pair.

    - 0: Default unit
    - Aggregation is only supported for KRW markets. (BTC, USDT markets only have 0)
    """

    tick_size: str
    """Price unit applied to the orderbook level."""


OrderbookListInstrumentsResponse: TypeAlias = List[OrderbookListInstrumentsResponseItem]
