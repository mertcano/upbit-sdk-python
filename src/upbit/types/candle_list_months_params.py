
from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["CandleListMonthsParams"]


class CandleListMonthsParams(TypedDict, total=False):
    market: Required[str]
    """Trading pair code to query."""

    count: int
    """Number of candles to retrieve. Up to 200, default: 1."""

    to: str
    """End time of the query range.

    If not specified, the most recent candles are returned.

    Accepts ISO 8601 datetime format.
    """
