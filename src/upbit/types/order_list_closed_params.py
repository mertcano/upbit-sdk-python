
from __future__ import annotations

from typing import List
from typing_extensions import Literal, TypedDict

from .closed_order_state import ClosedOrderState

__all__ = ["OrderListClosedParams"]


class OrderListClosedParams(TypedDict, total=False):
    end_time: str
    """End time of the query range. Max range is 7 days.

    - If only "end_time" is given, the range is 7 days before it.

    Format: ISO 8601 (2025-06-24T13:56:53+09:00) or millisecond timestamp
    (1750741013000)
    """

    limit: int
    """Number of results per request (default: 100, max: 1,000)."""

    market: str
    """Trading pair to filter by."""

    order_by: Literal["asc", "desc"]
    """Sort order. "desc" (newest first) or "asc" (oldest first). Default is "desc"."""

    start_time: str
    """Start time of the query range. Max range is 7 days.

    - If only "start_time" is given, the range is 7 days after it.
    - If neither is given, the default is the past 7 days.

    Format: ISO 8601 (2025-06-24T13:56:53+09:00) or millisecond timestamp
    (1750741013000)
    """

    state: ClosedOrderState
    """Closed order state"""

    states: List[ClosedOrderState]
    """Order state filter (array form). "done" or "cancel". Default returns all states.

    [Example] states[]=done&states[]=cancel
    """
