
from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["CandleListDaysParams"]


class CandleListDaysParams(TypedDict, total=False):
    market: Required[str]
    """Trading pair code to query."""

    converting_price_unit: str
    """
    Currency to convert the closing price into. When specified, the response
    includes a "converted_trade_price" field with the closing price converted to the
    given currency.

    [Example] Specifying "KRW" returns the closing price converted to KRW.
    """

    count: int
    """Number of candles to retrieve.

    Up to 200 candles are supported. Default: 1.
    """

    to: str
    """End time of the query range. Retrieves candles before the specified time.

    If not specified, the most recent candles are returned.

    Accepts ISO 8601 datetime format.
    """
