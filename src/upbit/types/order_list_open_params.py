
from __future__ import annotations

from typing import List
from typing_extensions import Literal, TypedDict

from .open_order_state import OpenOrderState

__all__ = ["OrderListOpenParams"]


class OrderListOpenParams(TypedDict, total=False):
    limit: int
    """Number of results per request (default: 100, max: 100)."""

    market: str
    """Trading pair to filter by."""

    order_by: Literal["asc", "desc"]
    """Sort order. "desc" (newest first) or "asc" (oldest first). Default is "desc"."""

    page: int
    """Page number for pagination. Default is 1."""

    state: OpenOrderState
    """Open order state"""

    states: List[OpenOrderState]
    """Order state filter (array form). "wait" or "watch". Default is ["wait"].

    [Example] states[]=wait&states[]=watch
    """
