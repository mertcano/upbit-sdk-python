
from __future__ import annotations

from typing_extensions import TypedDict

__all__ = ["OrderCancelParams"]


class OrderCancelParams(TypedDict, total=False):
    identifier: str
    """Client-assigned identifier of the order to cancel.

    Used when cancelling by the identifier assigned at order creation.
    """

    uuid: str
    """UUID of the order to cancel."""
