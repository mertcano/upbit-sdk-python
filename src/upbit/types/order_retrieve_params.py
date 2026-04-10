
from __future__ import annotations

from typing_extensions import TypedDict

__all__ = ["OrderRetrieveParams"]


class OrderRetrieveParams(TypedDict, total=False):
    identifier: str
    """Client-assigned identifier of the order to query.

    Used when querying by the identifier assigned at order creation.
    """

    uuid: str
    """UUID of the order to query."""
