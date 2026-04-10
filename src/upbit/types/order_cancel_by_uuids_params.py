
from __future__ import annotations

from typing_extensions import TypedDict

from .._types import SequenceNotStr

__all__ = ["OrderCancelByUuidsParams"]


class OrderCancelByUuidsParams(TypedDict, total=False):
    identifiers: SequenceNotStr[str]
    """List of client-assigned identifiers of orders to cancel. Maximum 20 orders.

    [Example] identifiers[]=id1&identifiers[]=id2…
    """

    uuids: SequenceNotStr[str]
    """List of UUIDs of orders to cancel. Maximum 20 orders.

    [Example] uuids[]=uuid1&uuids[]=uuid2…
    """
