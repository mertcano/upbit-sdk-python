
from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["TradeListParams"]


class TradeListParams(TypedDict, total=False):
    market: Required[str]
    """Trading pair code to query."""

    count: int
    """Number of trade records to retrieve.

    Up to 500 supported. Default: 1.
    """

    cursor: str
    """
    Cursor for pagination. Enter the "sequential_id" from the response to retrieve
    the previous "count" trade records prior to that trade.
    """

    days_ago: int
    """
    Day offset between the query date and the request date. Must specify the target
    date; up to 7 days of history is supported (UTC-based).

    Integer between 1 and 7. If omitted, returns trades for the current date. If 7,
    returns trades from 7 days ago in reverse chronological order.
    """

    to: str
    """
    End time within the query date range (UTC). Optional parameter to retrieve
    trades within a specific time of the query date.

    Accepts HHmmss or HH:mm:ss format. Trade list is returned in reverse
    chronological order from the specified time.
    """
