
from __future__ import annotations

from typing_extensions import Literal, TypedDict

from .._types import SequenceNotStr

__all__ = ["OrderListByUuidsParams"]


class OrderListByUuidsParams(TypedDict, total=False):
    identifiers: SequenceNotStr[str]
    """List of client-assigned identifiers of orders to query. Maximum 100 orders.

    [Example] identifiers[]=id1&identifiers[]=id2…
    """

    market: str
    """Trading pair to filter by."""

    order_by: Literal["asc", "desc"]
    """Sort order. "desc" (newest first) or "asc" (oldest first). Default is "desc"."""

    uuids: SequenceNotStr[str]
    """List of UUIDs of orders to query. Maximum 100 orders.

    [Example] uuids[]=uuid1&uuids[]=uuid2…
    """
