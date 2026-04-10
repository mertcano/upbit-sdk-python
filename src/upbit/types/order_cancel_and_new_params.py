
from __future__ import annotations

from typing_extensions import Required, TypedDict

from .ord_type_enum import OrdTypeEnum
from .smp_type_enum import SmpTypeEnum
from .time_in_force_enum import TimeInForceEnum

__all__ = ["OrderCancelAndNewParams"]


class OrderCancelAndNewParams(TypedDict, total=False):
    new_ord_type: Required[OrdTypeEnum]
    """Order type"""

    new_identifier: str
    """Client-assigned identifier for the new order."""

    new_price: str
    """Price or total amount for the new order."""

    new_smp_type: SmpTypeEnum
    """Self-Match Prevention (SMP) mode"""

    new_time_in_force: TimeInForceEnum
    """Time in force condition"""

    new_volume: str
    """Volume for the new order."""

    prev_order_identifier: str
    """Client-assigned identifier of the order to cancel."""

    prev_order_uuid: str
    """UUID of the order to cancel."""
