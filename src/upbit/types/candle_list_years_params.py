
from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["CandleListYearsParams"]


class CandleListYearsParams(TypedDict, total=False):
    market: Required[str]
    """Trading pair code to query."""

    count: int
    """Number of candles to retrieve. Up to 200, default: 1."""

    to: str
    """End time of the query range. ISO 8601 format."""
