
from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["OrderRetrieveChanceParams"]


class OrderRetrieveChanceParams(TypedDict, total=False):
    market: Required[str]
    """Trading pair to query."""
