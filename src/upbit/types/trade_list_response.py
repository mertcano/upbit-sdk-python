
from typing import List
from typing_extensions import Literal, TypeAlias

from .._models import BaseModel

__all__ = ["TradeListResponse", "TradeListResponseItem"]


class TradeListResponseItem(BaseModel):
    ask_bid: Literal["ASK", "BID"]
    """Trade direction — ASK (sell) or BID (buy)."""

    change_price: str
    """
    Price change from previous day's closing price. Calculated as "trade_price" -
    "prev_closing_price".

    - Positive(+): current price rose from previous closing
    - Negative(-): current price fell from previous closing
    - 0: no change from previous closing
    """

    market: str
    """Trading pair code."""

    prev_closing_price: str
    """Previous day's closing price (UTC-based)."""

    sequential_id: int
    """Unique identifier for the trade.

    This field does not guarantee the sequence of trades.
    """

    timestamp: int
    """Milliseconds timestamp when the trade was executed."""

    trade_date_utc: str
    """Trade date (UTC-based).

    [Format] yyyy-MM-dd
    """

    trade_price: str
    """Most recent trade price."""

    trade_time_utc: str
    """Trade time (UTC-based).

    [Format] HH:mm:ss
    """

    trade_volume: str
    """Most recent trade volume."""


TradeListResponse: TypeAlias = List[TradeListResponseItem]
