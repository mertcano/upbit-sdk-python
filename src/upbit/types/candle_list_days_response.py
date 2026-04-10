
from typing import List, Optional
from typing_extensions import TypeAlias

from .candle import Candle

__all__ = ["CandleListDaysResponse", "CandleListDaysResponseItem"]


class CandleListDaysResponseItem(Candle):
    change_price: str
    """Price change = trade_price - prev_closing_price."""

    change_rate: str
    """Change rate = (trade_price - prev_closing_price) / prev_closing_price."""

    prev_closing_price: str
    """Previous day's closing price (UTC-based)."""

    converted_trade_price: Optional[str] = None
    """Closing price converted per converting_price_unit.

    Null for non-digital asset markets.
    """


CandleListDaysResponse: TypeAlias = List[CandleListDaysResponseItem]
