
from __future__ import annotations

from typing_extensions import Required, TypedDict

from .side_enum import SideEnum
from .ord_type_enum import OrdTypeEnum
from .smp_type_enum import SmpTypeEnum
from .time_in_force_enum import TimeInForceEnum

__all__ = ["OrderTestCreateParams"]


class OrderTestCreateParams(TypedDict, total=False):
    market: Required[str]
    """Target trading pair for the order."""

    side: Required[SideEnum]
    """Order direction (ask=sell, bid=buy)"""

    identifier: str
    """Client-assigned order identifier."""

    ord_type: OrdTypeEnum
    """Order type"""

    price: str
    """Order price or total amount."""

    smp_type: SmpTypeEnum
    """Self-Match Prevention (SMP) mode"""

    time_in_force: TimeInForceEnum
    """Time in force condition"""

    volume: str
    """Order volume."""
