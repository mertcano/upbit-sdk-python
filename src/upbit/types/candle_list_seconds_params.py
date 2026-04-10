
from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["CandleListSecondsParams"]


class CandleListSecondsParams(TypedDict, total=False):
    market: Required[str]
    """Trading pair code to query."""

    count: int
    """Number of candles to retrieve.

    Up to 200 candles are supported. Default: 1.
    """

    to: str
    """End time of the query range. Retrieves candles before the specified time.

    If not specified, the most recent candles are returned.

    Accepts ISO 8601 datetime format. URL encoding is required for spaces and
    special characters.

    [Example] 2025-06-24T04:56:53Z 2025-06-24 04:56:53 2025-06-24T13:56:53+08:00

    Second candles only support data up to 3 months prior. An empty array is
    returned for older times.
    """
